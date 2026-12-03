"""Reviewer criterion proposals: collected per RUN, decided only by the user, and gating publish."""
import json
from pathlib import Path

import pytest
from _util import SCRIPTS  # noqa: F401  (puts scripts on sys.path)
import pack_flow as flow


def proposal(**changes):
    item = dict(kind='new-criterion', rule='CIRCUIT-02', metric='label-symbol-own',
                observed='R1 sits 0.2em from its resistor', proposed='0.3em', targets=['s1-mean'],
                evidence='1280-light screenshot')
    item.update(changes)
    return item


def review_task(tid, attempt='a1'):
    return dict(id=tid, role=tid, attempt=attempt)


def test_review_proposals_merge_by_kind_rule_metric():
    from pack_criteria import proposal_id, record_proposals
    state = {}
    record_proposals(state, review_task('style-audit'), dict(attempt='a1', proposals=[proposal()]))
    record_proposals(state, review_task('content-review', 'a2'),
                     dict(attempt='a2', proposals=[proposal(targets=['s2-gain'], proposed='0.35em')]))
    pid = proposal_id('new-criterion', 'CIRCUIT-02', 'label-symbol-own')
    assert list(state['criterion_proposals']) == [pid] and pid.startswith('prop-') and len(pid) == 17
    row = state['criterion_proposals'][pid]
    assert row['targets'] == ['s1-mean', 's2-gain'] and row['decision'] is None
    assert [(o['review_id'], o['attempt'], o['proposed']) for o in row['observations']] == [
        ('style-audit', 'a1', '0.3em'), ('content-review', 'a2', '0.35em')]


def test_non_review_role_proposal_rejected():
    from pack_criteria import check_proposals
    with pytest.raises(flow.FlowError, match='proposals only from review roles'):
        check_proposals({'id': 'author-s1', 'role': 'author'}, [proposal()])
    assert check_proposals({'id': 'author-s1', 'role': 'author'}, []) == []
    assert check_proposals(review_task('browser-qa'), [proposal()]) == [proposal()]


@pytest.mark.parametrize('bad', [
    {k: v for k, v in proposal().items() if k != 'evidence'},
    proposal(kind='opinion'),
    proposal(targets=[]),
    proposal(metric=' '),
    dict(proposal(), extra='x'),
])
def test_malformed_proposal_rejected(bad):
    from pack_criteria import check_proposals
    with pytest.raises(flow.FlowError, match='invalid criterion proposal'):
        check_proposals(review_task('content-review'), [bad])


def test_submission_fields_accepts_proposals(tmp_path):
    from pack_receipts import submission_fields
    report = tmp_path/'report.md'
    report.write_text('report', encoding='utf-8')
    base = dict(status='done', report=str(report), outputs=[], reviews=[str(report)], counts={}, unresolved=[])
    path = tmp_path/'worker.json'
    path.write_text(json.dumps(dict(base, proposals=[proposal()])), encoding='utf-8')
    assert submission_fields(tmp_path, path)['proposals'] == [proposal()]
    path.write_text(json.dumps(dict(base, opinions=[])), encoding='utf-8')
    with pytest.raises(flow.FlowError):
        submission_fields(tmp_path, path)


def test_undecided_proposal_blocks_publish(monkeypatch):
    import pack_findings
    from pack_criteria import proposal_id, record_proposals
    monkeypatch.setattr(pack_findings, 'current_audit', lambda state: True)
    state = {'findings': {}}
    record_proposals(state, review_task('style-audit'), dict(attempt='a1', proposals=[proposal()]))
    pid = proposal_id('new-criterion', 'CIRCUIT-02', 'label-symbol-own')
    assert pack_findings.blocked_reason(state, 'publish-pack') == 'undecided criterion proposals: ' + pid
    assert pack_findings.blocked_reason(state, 'precheck') is None
    state['criterion_proposals'][pid]['decision'] = 'dec-1'
    assert pack_findings.blocked_reason(state, 'publish-pack') is None


def test_accepted_review_records_its_proposals(tmp_path):
    from test_pack_findings import note_run as make_note_run, submit_review
    from pack_criteria import proposal_id, undecided
    ctx = make_note_run.__wrapped__(tmp_path)
    state = submit_review(ctx, 'style-audit', proposals=[proposal()])
    pid = proposal_id('new-criterion', 'CIRCUIT-02', 'label-symbol-own')
    assert undecided(state) == [pid]
    assert state['criterion_proposals'][pid]['observations'][0]['review_id'] == 'style-audit'


# --- user decisions --------------------------------------------------------------------------
def proposed_run(tmp_path, **changes):
    """A parallel RUN whose style-audit proposed one criterion; returns (run, proposal id)."""
    from test_pack_findings import note_run as make_note_run, submit_review
    from pack_criteria import proposal_id
    ctx = make_note_run.__wrapped__(tmp_path)
    item = proposal(**changes)
    submit_review(ctx, 'style-audit', proposals=[item])
    return ctx[0], proposal_id(item['kind'], item['rule'], item['metric'])


def decision_file(run, pid, path=None, **changes):
    data = dict(schema_version=1, id='dec-1', run_id=flow.load_state(run)['run_id'], proposal_id=pid,
                decision='adopt', scope='run', value=0.25, approved_by='user',
                human_request='자기 소자 간격은 0.25em으로 해 주세요.', request_ref='chat 2026-12-03',
                reason='user chose the measured own-symbol gap')
    data.update(changes)
    path = path or run/'decision-input.json'
    path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    return path


def test_decision_requires_exact_user_fields(tmp_path):
    from pack_criteria import decide_criterion
    run, pid = proposed_run(tmp_path, metric='own_em')
    good = json.loads(decision_file(run, pid).read_text(encoding='utf-8'))
    bad = [{k: v for k, v in good.items() if k != 'reason'}, dict(good, note='x'),
           dict(good, approved_by='main'), dict(good, run_id='another-run'), dict(good, human_request=' ')]
    for data in bad:
        path = run/'bad.json'
        path.write_text(json.dumps(data), encoding='utf-8')
        with pytest.raises(flow.FlowError):
            decide_criterion(run, path)
    with pytest.raises(flow.FlowError, match='absolute'):
        decide_criterion(run, Path('relative.json'))
    assert flow.load_state(run)['criterion_proposals'][pid]['decision'] is None


def test_adopt_run_updates_policy_and_stales_precheck(tmp_path):
    from pack_criteria import decide_criterion
    run, pid = proposed_run(tmp_path, metric='own_em')
    state = decide_criterion(run, decision_file(run, pid))
    assert state['layout_policy']['own_em'] == 0.25
    assert state['actions']['structural-precheck']['status'] == 'stale'
    record = state['criterion_decisions']['dec-1']
    assert record['path'] == str(run/'criteria/dec-1.json') and record['sha256'] == flow._sha(run/'criteria/dec-1.json')
    assert (record['proposal_id'], record['decision'], record['scope'], record['value']) == (pid, 'adopt', 'run', 0.25)
    assert state['criterion_proposals'][pid]['decision'] == 'dec-1'


def test_adopt_run_rejects_unmeasured_metric_and_bad_value(tmp_path):
    from pack_criteria import decide_criterion
    run, pid = proposed_run(tmp_path, metric='label-symbol-own-max')
    with pytest.raises(flow.FlowError):
        decide_criterion(run, decision_file(run, pid))
    state = decide_criterion(run, decision_file(run, pid, scope='skill', value=None))
    assert state['layout_policy']['own_em'] == 0.3 and 'label-symbol-own-max' not in state['layout_policy']
    run2, pid2 = proposed_run(tmp_path/'b', metric='own_em')
    for value in (3, 0, True, '0.2', None):
        with pytest.raises(flow.FlowError):
            decide_criterion(run2, decision_file(run2, pid2, value=value))
    with pytest.raises(flow.FlowError):
        decide_criterion(run2, decision_file(run2, pid2, decision='reject', value=0.2))


def test_defer_can_be_followed_once_and_final_decisions_cannot(tmp_path):
    from pack_criteria import decide_criterion, undecided
    run, pid = proposed_run(tmp_path, metric='own_em')
    state = decide_criterion(run, decision_file(run, pid, decision='defer', value=None))
    assert undecided(state) == []
    state = decide_criterion(run, decision_file(run, pid, id='dec-2'))
    assert state['criterion_proposals'][pid]['decision'] == 'dec-2'
    with pytest.raises(flow.FlowError, match='already decided'):
        decide_criterion(run, decision_file(run, pid, id='dec-3', decision='reject', value=None))


def test_same_decision_id_is_idempotent_only_for_identical_bytes(tmp_path):
    from pack_criteria import decide_criterion
    run, pid = proposed_run(tmp_path, metric='own_em')
    first = decide_criterion(run, decision_file(run, pid))
    again = decide_criterion(run, decision_file(run, pid))
    assert again['criterion_decisions'] == first['criterion_decisions']
    with pytest.raises(flow.FlowError):
        decide_criterion(run, decision_file(run, pid, reason='changed after the fact'))


def test_cli_criterion_list_and_decide(tmp_path):
    from cli_runner import run_pack_cli
    run, pid = proposed_run(tmp_path, metric='own_em')
    listed = run_pack_cli('criterion', 'list', '--run', run)
    data = json.loads(listed.stdout)
    assert listed.returncode == 0 and len(listed.stdout) <= 2000
    assert data['counts']['undecided'] == 1 and data['proposals'][0]['id'] == pid
    assert run_pack_cli('criterion', 'decide', '--run', run, '--decision', decision_file(run, pid)).returncode == 0
    changed = decision_file(run, pid, reason='a different reason')
    assert run_pack_cli('criterion', 'decide', '--run', run, '--decision', changed).returncode == 1
    data = json.loads(run_pack_cli('criterion', 'list', '--run', run).stdout)
    assert data['counts']['undecided'] == 0 and data['layout_policy']['own_em'] == 0.25
