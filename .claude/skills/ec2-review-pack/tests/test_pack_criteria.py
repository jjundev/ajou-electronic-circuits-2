"""Reviewer criterion proposals: collected per RUN, decided only by the user, and gating publish."""
import json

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
