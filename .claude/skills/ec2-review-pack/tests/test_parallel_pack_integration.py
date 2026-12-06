"""Isolated end-to-end trials. All worker judgments in this file are synthetic."""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pymupdf
import pytest

from _util import REPO, prepare_mini_run
from cli_runner import run_pack_cli
from pack_support import add_target_judgments, genuine_child_run
from pack_flow import _COMMON_SECTIONS as COMMON_SECTIONS
from pack_graph import problem_key, role_of
from problem_index import record_selection


def read(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False))


def clean_layout(html, out):
    """The browser half of `task probe` without Chromium: a clean layout report."""
    return 0, {'checks': []}


def child_fixture(code, *args):
    """The child and parent suites both provide a module named _util."""
    helper = REPO / '.claude/skills/ec2-problem-explain/tests'
    subprocess.run([sys.executable, '-c', 'import sys; from pathlib import Path; '
                    'sys.path.insert(0,sys.argv[1]); ' + code, helper, *args], check=True)


class Trial:
    def __init__(self, root, *, problem=False, existing=False, lab=False, ids=('P10.01',), real_probe=False):
        self.root, self.repo, self.run = root, root/'repo', root/'run'
        self.real_probe = real_probe
        self.public = self.repo/'복습노트/0909'
        self.problem = problem
        self.ids = list(ids) if problem else []
        self.lab = lab
        for name in ('교과서/마이크로전자회로/_tools', 'from_the_past/md/_tools',
                     'workbook/templates', '.claude/skills/ec2-problem-explain',
                     '.claude/skills/ec2-review-pack/scripts', '복습노트/.assets/vendor'):
            shutil.copytree(REPO/name, self.repo/name)
        for module in (REPO/'workbook').glob('*.py'):
            shutil.copyfile(module, self.repo/'workbook'/module.name)
        profile = Path('.claude/skills/ec2-review-pack/references/solution-style.md')
        (self.repo/profile).parent.mkdir()
        shutil.copyfile(REPO/profile, self.repo/profile)
        # The card registry compiles solution-style.md; its lint checks history_refs exist.
        for cards in ('.claude/skills/ec2-review-pack/references/solution-style',
                      'docs/learning/solution-style-updates'):
            shutil.copytree(REPO/cards, self.repo/cards)
        self.stt = self.repo/'STT/0909 전회2.md'
        self.stt.parent.mkdir()
        self.stt.write_text('합성 테스트 강의')
        self.pdf = self.repo/'강의노트/2026F_Lec1_Synthetic.pdf'
        self.pdf.parent.mkdir()
        with pymupdf.open() as doc:
            doc.new_page()
            doc.save(self.pdf)
        for pid in self.ids:
            child_fixture('from _util import _copy_problem; _copy_problem(sys.argv[3], Path(sys.argv[2]))',
                          self.repo, pid)
        if existing:
            self.public.mkdir(parents=True)
            (self.public/'정리노트_0909_Previous.html').write_text('Previous published note')
            (self.public/'personal.txt').write_text('Personal file')
        self.fixture = prepare_mini_run(root/'fixture', self.repo)
        self.manifest = read(self.fixture/'manifest.json')
        self.manifest.update(range='0909', selection_policy='exam-first-v3', problems=[], links=[],
                             link_sections=['s2'])
        self.manifest['sessions'][0].update(date='0909', stt='STT/0909 전회2.md')
        if problem:
            self.manifest['problems'] = [dict(id=pid, kind='장말문제', anchor='s1-mean',
                date='0909', why='합성 테스트', priority='core', estimated_minutes=5, learning_goals=['이득'])
                for pid in self.ids]
            self.manifest['links'] = [dict(topic='s2-links', href=f'복습문제_0909_Mini_Test-{kind}.pdf')
                                      for kind in ('문제','답안')]
        self.cli('init', '--repo', self.repo, '--range', '0909',
                 '--browser-owner', 'workers', '--pdf-owner', 'workers', '--allow-tmp')

    def cli(self, *args, error=False):
        stub = args[:2] == ('task', 'probe') and not self.real_probe
        proc = run_pack_cli(*args, '--run', self.run, layout=clean_layout if stub else None)
        result = json.loads(proc.stdout)
        assert proc.returncode == int(error), (args, result, proc.stderr)
        return result

    def action(self, name):
        self.cli('run', '--action', name)

    def next(self):
        return self.cli('next', '--slots', '20')['next']

    def report(self):
        return read(self.cli('report')['details_path'])

    def prepare_note(self):
        self.action('candidate-index')
        self.action('source-prep')
        for tid in ('stt-0909', 'scope-draft', 'author-why', 'author-s1',
                    'selection', 'scope-final', 'author-s2'):
            self.worker(tid)
        self.action('assemble-note')
        self.action('structural-precheck')
        self.worker('content-review')
        self.worker('style-audit')

    def convert(self):
        self.action('precheck')
        self.action('convert-md')

    def worker(self, tid, *, edit=None, claimed=None):
        brief = claimed or read(self.cli('task', 'claim', '--task', tid)['next']['brief'])
        task = ('--task', tid, '--attempt', brief['attempt'])
        self.cli('task', 'bind', *task, '--agent-id', 'synthetic-' + tid)
        outputs = list(map(Path, brief['required_outputs']))
        for path in outputs:
            path.parent.mkdir(parents=True, exist_ok=True)
        self.produce(tid, brief, outputs)
        report = Path(brief['report'])
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text('Synthetic integration fixture judgment.')
        submission = dict(status='done', report=str(report), outputs=[str(p) for p in outputs if p.is_file()],
                          reviews=[str(report), *[str(p) for p in outputs if p.name == 'report.json']],
                          counts=dict(targets=brief['targets']), unresolved=[])
        if edit:
            edit(brief, submission)
        if 'approval_plan' in brief:
            add_target_judgments(brief, submission)
        submission_path = Path(brief['run'])/'submission.json'
        write(submission_path, submission)
        if tid.startswith('author-') and read(self.run/'run-status.json').get('probe_contract'):
            # Only real_probe trials launch Chromium; the rest get a clean layout report.
            self.cli('task', 'probe', *task)
        self.cli('task', 'build-receipt', *task, '--submission', submission_path)
        self.cli('task', 'check', *task, '--receipt', brief['receipt'])
        self.cli('task', 'accept', *task, '--receipt', brief['receipt'])
        return brief

    def produce(self, tid, brief, outputs):
        if tid == 'child-coordinator':
            genuine_child_run(self.root, existing=(self.repo, self.run), lab=self.lab)
            return
        if role_of(tid) in ('explain-author', 'explain-blind'):
            question, = read(brief['questions'])['problems']
            if role_of(tid) == 'explain-author':
                child_fixture('from _util import concise_fragment; from types import SimpleNamespace; import json; '
                              'Path(sys.argv[3]).write_text(concise_fragment(SimpleNamespace(subparts=json.loads(sys.argv[2]))))',
                              json.dumps(question['subparts']), outputs[0])
                if brief.get('repair_findings'):
                    # A synthetic correction: new bytes for the reopened fragment.
                    outputs[0].write_text(outputs[0].read_text() + '\n' * (1 + len(brief['repair_findings'][0]['repairs'])))
            else:
                write(outputs[0], dict(items={f'{problem_key(tid)}:{key}':dict(reviewer='synthetic-' + tid,
                    method='exact', conclusion='1=1', evidence='synthetic independent fixture')
                    for key in question['subparts']}))
            return
        for path in outputs:
            if path.name == 'manifest.json':
                write(path, self.manifest)
            elif path.name in ('selection.json', 'selection-review.json'):
                catalog = read(brief['candidates'])
                review = dict(policy='exam-first-v3', catalog_sha256=catalog['catalog_sha256'],
                              candidates=[], coverage=[])
                if self.problem:
                    review['candidates'] = [dict(id=pid, disposition='selected', scope='in_scope', reason='합성 테스트',
                        exam_fit=dict(archetype='circuit_analysis', exam_anchors=[], difficulty_note='합성 테스트 2단계'))
                                            for pid in self.ids]
                    review['coverage'] = [dict(goal='이득', problem_ids=self.ids)]
                write(path, review if path.name == 'selection-review.json' else record_selection(self.manifest, catalog, review))
            elif path.name == 'display-titles.json':
                write(path, {pid: 'Fixture gain' + (f' {i}' if i > 1 else '')
                             for i, pid in enumerate(self.ids, 1)})
            elif path.name == 'learning-style-audit-note.json':
                audit = read(self.fixture/'learning-style-audit.json')
                for item in audit['items'].values():
                    item['reviewer'] = 'synthetic-' + tid
                write(path, audit)
            elif path.suffix == '.html':
                raw = (self.fixture/'sections'/path.name).read_text().replace('0101 수업', '0909 수업')
                # No generated SVG in this fixture. The ordinary note UI and topic quizzes still run.
                raw = re.sub(r'<div class="widget" .*?(?=<div class="quiz after">)', '', raw, flags=re.S)
                raw = re.sub(r'<script id="widget-mean-ui">.*?</script>', '', raw, flags=re.S)
                if not self.problem:
                    raw = re.sub(r'<ul><li><a href="{{PROBLEM_PDF}}">.*?</ul>',
                                 '<p>이번 범위에는 복습문제가 없어요.</p>', raw, flags=re.S)
                path.write_text(raw)
            else:
                write(path, {})


def public_files(root):
    return {p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob('*') if p.is_file()}


def test_parallel_full_pack_accepts_only_current_evidence(tmp_path):
    # The one trial whose author probes run the real browser layout through the CLI.
    trial = Trial(tmp_path, problem=True, lab=True, real_probe=True)
    trial.prepare_note()
    trial.action('stage-problem-index')
    trial.worker('explain-author-p1')
    trial.worker('explain-blind-p1')
    trial.worker('child-coordinator')
    trial.action('explain-verify')
    trial.action('render-preflight')
    trial.action('build-problems')
    trial.action('build-answers')
    brief = trial.worker('pdf-qa')
    trial.convert()
    trial.worker('browser-qa')
    state = read(trial.run/'run-status.json')
    independent = state['tasks']['explain-blind-p1']['receipt']['fresh_approvals']
    lost = 'pdf-page:1'
    previous = next(entry for entry in state['approval_ledger']
                    if entry['attempt'] == brief['attempt'] and entry['target'] == lost)
    Path(previous['screen']).chmod(0o644)  # Windows cannot unlink a read-only file
    Path(previous['screen']).unlink()
    assert 'publish-pack' not in trial.next()['actions']
    renewed = trial.worker('pdf-qa')
    assert set(renewed['approval_plan']['pending']) == {lost}
    trial.action('publish-pack')
    final_report = trial.report()
    assert final_report['status'] == 'complete'
    for name in ('정리노트_0909_Mini_Test.html', '.assets/정리노트_0909_Mini_Test.md',
                 '복습문제_0909_Mini_Test-문제.pdf', '복습문제_0909_Mini_Test-답안.pdf',
                 '문제설명_0909_Mini_Test.html'):
        assert (trial.public/name).is_file()
    lab = trial.public / '.assets/자료_문제설명_0909_Mini_Test/labs/P10.01/index.html'
    assert lab.is_file()
    assert 'data-ec2-problem-lab' in (trial.public/'문제설명_0909_Mini_Test.html').read_text()
    tasks = read(trial.run/'run-status.json')['tasks']
    assert tasks['explain-blind-p1']['receipt']['fresh_approvals'] == independent
    accepted = tasks['pdf-qa']['receipt']
    assert lost not in accepted['reused_approvals']
    assert accepted['fresh_approvals'][lost]['attempt'] == renewed['attempt']


def test_zero_problem_pack_still_offers_quiz(tmp_path):
    trial = Trial(tmp_path)
    trial.prepare_note()
    trial.convert()
    trial.action('concept-draft')
    assert 'concept-review' in trial.next()['dispatch']
    brief = read(trial.cli('task', 'claim', '--task', 'concept-review')['next']['brief'])
    assert (Path(brief['quiz_run'])/'source.json').is_file()
    assert 'pdf-qa' not in read(trial.run/'run-status.json')['tasks']


def test_zero_svgs_never_skips_required_html_review(tmp_path):
    trial = Trial(tmp_path)
    trial.prepare_note()
    trial.convert()
    state = read(trial.run/'run-status.json')
    assert state['converted_assets']['svgs'] == []
    ready = trial.next()
    assert 'browser-qa' in ready['dispatch'] and 'standalone-svg-qa' not in state['tasks']
    assert 'publish-pack' not in ready['actions']
    trial.worker('browser-qa')
    assert 'publish-pack' in trial.next()['actions']


def test_regeneration_keeps_public_pack_until_verified_publish(tmp_path):
    trial = Trial(tmp_path, existing=True)
    original = public_files(trial.public)
    trial.prepare_note()
    trial.convert()
    trial.worker('browser-qa')
    assert public_files(trial.public) == original
    state = read(trial.run/'run-status.json')
    md = Path(state['converted_assets']['md']['path'])
    # Moving the physical producer output invalidates the adopted path even with identical bytes.
    moved = md.rename(md.with_suffix('.moved'))
    rejected = trial.cli('run', '--action', 'publish-pack', error=True)
    assert public_files(trial.public) == original
    assert rejected['error_code'] == 'stale_inputs'
    moved.rename(md)
    trial.action('publish-pack')
    assert (trial.public/'정리노트_0909_Mini_Test.html').is_file()
    assert not (trial.public/'정리노트_0909_Previous.html').exists()
    assert (trial.public/'personal.txt').read_bytes() == original['personal.txt']


# Coordinator → explain-author repair route. Every judgment below is synthetic.
COORDINATOR_DEFECT = dict(rule='content/retry', target='P10.01', defect='retry step repeats the solve step',
                          severity='Important', owner_task='explain-author',
                          evidence='synthetic: fragment retry block compared with solve block')


def coordinator_judgment(trial, *, unresolved=(), fix_results=()):
    """Submit a coordinator judgment through the real CLI receipt path."""
    def edit(brief, submission):
        if unresolved:
            Path(submission['report']).write_text('## Important\n' + ''.join(
                f"- [{x['target']}] [{x['rule']}] {x['defect']}\n" for x in unresolved))
            submission.update(status='needs-fix', outputs=[], unresolved=list(unresolved))
        if fix_results:
            pending = brief['recheck_findings']
            submission['fix_results'] = [dict(finding_id=row['id'], request_id=row['pending_request'],
                                              attempt=row['repair_attempt'], outcome=outcome,
                                              evidence='synthetic: corrected fragment re-read')
                                         for row, outcome in zip(pending, fix_results)]
    if unresolved:
        # A negative judgment needs no ready child bucket.
        trial.produce = lambda tid, brief, outputs, original=trial.produce: (
            None if tid == 'child-coordinator' else original(tid, brief, outputs))
    try:
        return trial.worker('child-coordinator', edit=edit)
    finally:
        trial.__dict__.pop('produce', None)


def fix_coordinator_findings(trial, rid):
    rows = [r for r in read(trial.run/'run-status.json')['findings'].values()
            if r['review_id'] == 'child-coordinator' and r['status'] == 'open']
    request = trial.run/(rid + '.json')
    write(request, dict(id=rid, items=[dict(finding_id=r['id'], review_attempt=r['review_attempt'],
                                            input_digest=r['input_digest']) for r in rows]))
    trial.cli('task', 'fix', '--request', request)
    return rows


def coordinator_trial(root, ids=('P10.01',)):
    trial = Trial(root, problem=True, ids=ids)
    trial.prepare_note()
    trial.action('stage-problem-index')
    for i in range(1, len(ids) + 1):
        trial.worker(f'explain-author-p{i}')
        trial.worker(f'explain-blind-p{i}')
    return trial


def two_problem_coordinator_trial(root):
    return coordinator_trial(root, ids=('P10.01', 'P10.02'))


def test_coordinator_finding_reopens_only_that_problem_author(tmp_path):
    trial = two_problem_coordinator_trial(tmp_path)   # P10.01, P10.02 / author·blind p1·p2 accepted
    coordinator_judgment(trial, unresolved=[dict(COORDINATOR_DEFECT, target='P10.02')])
    row, = read(trial.run/'run-status.json')['findings'].values()
    assert row['owner_task'] == 'explain-author-p2'
    fix_coordinator_findings(trial, 'fix-p2')
    tasks = read(trial.run/'run-status.json')['tasks']
    assert tasks['explain-author-p2']['status'] == 'stale'
    assert tasks['explain-author-p1']['status'] == 'done'
    assert {t for t in trial.next()['dispatch'] if t.startswith('explain-')} == {'explain-author-p2'}


def test_coordinator_finding_on_p2_repairs_and_resolves_without_touching_other_problems(tmp_path):
    trial = two_problem_coordinator_trial(tmp_path)
    before = read(trial.run/'run-status.json')['tasks']
    kept = {tid: before[tid]['attempt'] for tid in ('explain-author-p1', 'explain-blind-p1', 'explain-blind-p2')}
    first = coordinator_judgment(trial, unresolved=[dict(COORDINATOR_DEFECT, target='P10.02')])
    row, = read(trial.run/'run-status.json')['findings'].values()
    assert row['owner_task'] == 'explain-author-p2'
    fix_coordinator_findings(trial, 'fix-p2')
    assert {t for t in trial.next()['dispatch'] if t.startswith('explain-')} == {'explain-author-p2'}
    repaired = trial.worker('explain-author-p2')
    assert [r['id'] for r in repaired['repair_findings']] == [row['id']]
    assert set(repaired['previous_outputs']) == {'explanations/p2.html'}

    second = coordinator_judgment(trial, fix_results=['resolved'])
    pending, = second['recheck_findings']
    state = read(trial.run/'run-status.json')
    assert pending['repair_attempt'] == state['tasks']['explain-author-p2']['attempt']
    assert second['candidate_digest'] != first['candidate_digest']
    assert state['findings'][row['id']]['status'] == 'resolved'
    assert state['tasks']['child-coordinator']['status'] == 'done'
    assert {tid: state['tasks'][tid]['attempt'] for tid in kept} == kept
    assert all(state['tasks'][tid]['status'] == 'done' for tid in kept)


def test_coordinator_finding_owner_mismatch_names_the_problem_author(tmp_path):
    trial = two_problem_coordinator_trial(tmp_path)
    defect = dict(COORDINATOR_DEFECT, target='P10.02', owner_task='explain-author-p1')
    claim = trial.cli('task', 'claim', '--task', 'child-coordinator')['next']
    brief = read(claim['brief'])
    task = ('--task', 'child-coordinator', '--attempt', claim['attempt'])
    trial.cli('task', 'bind', *task, '--agent-id', 'synthetic-coordinator')
    report = Path(brief['report'])
    report.write_text(f"## Important\n- [{defect['target']}] [{defect['rule']}] {defect['defect']}\n")
    submission = Path(brief['run'])/'submission.json'
    write(submission, dict(status='needs-fix', report=str(report), outputs=[], reviews=[str(report)],
                           counts=dict(targets=brief['targets']), unresolved=[defect]))
    rejected = trial.cli('task', 'build-receipt', *task, '--submission', submission, error=True)
    assert 'child-coordinator findings are owned by explain-author-p2' in rejected['reason']


def test_coordinator_finding_cannot_be_owned_by_a_blind_solver(tmp_path):
    trial = coordinator_trial(tmp_path)
    defect = dict(COORDINATOR_DEFECT, owner_task='explain-blind-p1')
    claim = trial.cli('task', 'claim', '--task', 'child-coordinator')['next']
    brief = read(claim['brief'])
    task = ('--task', 'child-coordinator', '--attempt', claim['attempt'])
    trial.cli('task', 'bind', *task, '--agent-id', 'synthetic-coordinator')
    report = Path(brief['report'])
    report.write_text(f"## Important\n- [{defect['target']}] [{defect['rule']}] {defect['defect']}\n")
    submission = Path(brief['run'])/'submission.json'
    write(submission, dict(status='needs-fix', report=str(report), outputs=[], reviews=[str(report)],
                           counts=dict(targets=brief['targets']), unresolved=[defect]))
    rejected = trial.cli('task', 'build-receipt', *task, '--submission', submission, error=True)
    assert 'invalid or duplicate finding, owner or evidence' in rejected['reason']
    state = read(trial.run/'run-status.json')
    assert not state.get('findings') and state['tasks']['explain-blind-p1']['status'] == 'done'


def test_coordinator_findings_reopen_only_explain_author(tmp_path):
    trial = coordinator_trial(tmp_path)
    blind = read(trial.run/'run-status.json')['tasks']['explain-blind-p1']['attempt']
    first = coordinator_judgment(trial, unresolved=[COORDINATOR_DEFECT])
    state = read(trial.run/'run-status.json')
    row, = state['findings'].values()
    assert (row['review_id'], row['owner_task'], row['status']) == ('child-coordinator', 'explain-author-p1', 'open')
    assert row['input_digest'] == first['candidate_digest'] == state['tasks']['child-coordinator']['candidate_digest']
    assert state['tasks']['child-coordinator']['status'] == 'needs_fix'
    assert 'child-coordinator' not in trial.next()['dispatch']
    trial.cli('task', 'claim', '--task', 'child-coordinator', error=True)

    fix_coordinator_findings(trial, 'coordinator-fix-1')
    tasks = read(trial.run/'run-status.json')['tasks']
    assert tasks['explain-author-p1']['status'] == 'stale'
    assert tasks['child-coordinator']['status'] == 'stale'
    assert tasks['explain-blind-p1']['status'] == 'done' and tasks['explain-blind-p1']['attempt'] == blind
    assert trial.next()['dispatch'] == ['explain-author-p1']
    repaired = trial.worker('explain-author-p1')
    assert [r['id'] for r in repaired['repair_findings']] == [row['id']]
    assert set(repaired['previous_outputs']) == {'explanations/p1.html'}

    second = coordinator_judgment(trial, fix_results=['resolved'])
    pending, = second['recheck_findings']
    assert pending['repair_attempt'] == read(trial.run/'run-status.json')['tasks']['explain-author-p1']['attempt']
    assert second['candidate_digest'] != first['candidate_digest']
    state = read(trial.run/'run-status.json')
    assert state['findings'][row['id']]['status'] == 'resolved'
    assert state['tasks']['child-coordinator']['status'] == 'done'
    assert state['tasks']['explain-blind-p1']['attempt'] == blind
    assert 'explain-verify' in trial.next()['actions']


def test_coordinator_finding_unresolved_twice_is_withheld(tmp_path):
    trial = coordinator_trial(tmp_path)
    coordinator_judgment(trial, unresolved=[COORDINATOR_DEFECT])
    for attempt in (1, 2):
        row, = fix_coordinator_findings(trial, f'coordinator-fix-{attempt}')
        trial.worker('explain-author-p1')
        coordinator_judgment(trial, unresolved=[COORDINATOR_DEFECT], fix_results=['unresolved'])
        row = read(trial.run/'run-status.json')['findings'][row['id']]
        assert len(row['unsuccessful_attempts']) == attempt
    assert row['status'] == 'withheld'
    assert 'child-coordinator' not in trial.next()['dispatch']


def test_coordinator_must_not_be_the_explanation_author(tmp_path):
    trial = coordinator_trial(tmp_path)
    claim = trial.cli('task', 'claim', '--task', 'child-coordinator')['next']
    brief = read(claim['brief'])
    task = ('--task', 'child-coordinator', '--attempt', claim['attempt'])
    trial.cli('task', 'bind', *task, '--agent-id', 'synthetic-explain-author-p1')
    report = Path(brief['report'])
    report.write_text('## Important\n- [P10.01] [content/retry] retry step repeats the solve step\n')
    submission = Path(brief['run'])/'submission.json'
    write(submission, dict(status='needs-fix', report=str(report), outputs=[], reviews=[str(report)],
                           counts=dict(targets=brief['targets']), unresolved=[COORDINATOR_DEFECT]))
    rejected = trial.cli('task', 'build-receipt', *task, '--submission', submission, error=True)
    assert 'authored' in rejected['reason']
    assert 'findings' not in read(trial.run/'run-status.json') or not read(trial.run/'run-status.json')['findings']


def test_legacy_coordinator_needs_fix_without_findings_is_redispatched(tmp_path):
    trial = coordinator_trial(tmp_path)
    coordinator_judgment(trial, unresolved=[COORDINATOR_DEFECT])
    # Recreate the state adopted by the earlier runner: needs_fix, no ledger entry, no candidate.
    state = read(trial.run/'run-status.json')
    state['tasks']['child-coordinator'].pop('candidate_digest')
    state['findings'] = {}
    write(trial.run/'run-status.json', state)
    assert 'child-coordinator' in trial.next()['dispatch']
    brief = coordinator_judgment(trial, unresolved=[COORDINATOR_DEFECT])
    assert brief['recheck_findings'] == []
    state = read(trial.run/'run-status.json')
    assert [r['review_id'] for r in state['findings'].values()] == ['child-coordinator']
    # With a ledger finding it waits for task fix instead of looping.
    assert 'child-coordinator' not in trial.next()['dispatch']


def test_profile_exempt_roles_omit_profile(tmp_path):
    trial = Trial(tmp_path)
    trial.action('candidate-index')
    trial.action('source-prep')
    brief = trial.worker('stt-0909')
    assert 'profile' not in brief and 'profile_read' not in brief and 'snapshot' not in brief
    assert not any(p.endswith('solution-style.md') for p in brief['input_paths'])


def test_author_brief_lists_sections_to_read(tmp_path):
    trial = Trial(tmp_path)
    trial.action('candidate-index')
    trial.action('source-prep')
    for tid in ('stt-0909', 'scope-draft'):
        trial.worker(tid)
    brief = trial.worker('author-why')
    guide = next(p for p in brief['references'] if p.endswith('execution-guide.md'))
    assert brief['reference_sections'][guide] == ['3. 작성', *COMMON_SECTIONS]
    assert brief['profile_read'] == 'style_brief 필수'


def test_run_without_contract_keeps_profile_for_exempt_roles(tmp_path):
    import pack_flow
    trial = Trial(tmp_path)
    trial.action('candidate-index')
    trial.action('source-prep')
    state = pack_flow.load_state(trial.run)
    state.pop('approval_contract', None)
    pack_flow.update_state(trial.run, state['revision'], lambda _: state)
    brief = read(trial.cli('task', 'claim', '--task', 'stt-0909')['next']['brief'])
    assert brief['profile_read'] == '전체 필수' and 'profile' in brief and 'snapshot' in brief
    assert 'reference_sections' in brief


def test_parallel_brief_names_runner_python(tmp_path):
    trial = Trial(tmp_path)
    trial.action('candidate-index')
    trial.action('source-prep')
    assert trial.worker('stt-0909')['python'] == sys.executable


def test_style_brief_contract_slices_workers_without_polluting_blind_sealed_dir(tmp_path):
    # Review Focus #5: blind sealed dir stays untouched; scope-draft is exempt; explain-author gets p1 brief
    trial = Trial(tmp_path, problem=True, ids=('P10.01',))
    trial.action('candidate-index')
    trial.action('source-prep')
    trial.worker('stt-0909')
    scope_brief = read(trial.cli('task', 'claim', '--task', 'scope-draft')['next']['brief'])
    assert 'profile' not in scope_brief and 'style_brief' not in scope_brief
    assert not any(p.endswith('solution-style.md') for p in scope_brief['input_paths'])
    trial.worker('scope-draft', claimed=scope_brief)
    trial.worker('selection')
    trial.action('stage-problem-index')

    author_brief = read(trial.cli('task', 'claim', '--task', 'explain-author-p1')['next']['brief'])
    blind_brief = read(trial.cli('task', 'claim', '--task', 'explain-blind-p1')['next']['brief'])
    assert author_brief['profile_read'] == 'style_brief 필수'
    assert Path(author_brief['style_brief']).name == 'p1.md'
    assert Path(author_brief['profile']).name == 'solution-style.md'
    assert 'style_brief' not in blind_brief and 'profile' not in blind_brief
    sealed_files = {p.name for p in Path(blind_brief['questions']).parent.iterdir()}
    assert 'p1.md' not in sealed_files and 'style-brief.md' not in sealed_files
    # The per-problem brief is frozen for its author only, beside (never inside) sealed/.
    style_brief = Path(author_brief['style_brief'])
    assert author_brief['style_brief'] in author_brief['input_paths']
    assert style_brief.parent.name == 'style-briefs'
    assert style_brief.parent.parent == Path(blind_brief['questions']).parent.parent.parent
    assert set(blind_brief['input_paths']) == {str(p) for p in Path(blind_brief['questions']).parent.iterdir()}
    assert '활성 규칙' in style_brief.read_text(encoding='utf-8')


def _reach_stage_problem_index(trial):
    trial.action('candidate-index')
    trial.action('source-prep')
    for tid in ('stt-0909', 'scope-draft', 'selection'):
        trial.worker(tid)


def test_seal_rejects_reviewer_only_style_briefs(tmp_path, monkeypatch):
    # Review Focus #4: an extract that leaves only reviewer.md must stop the seal, not fall back to PROFILE.
    if os.environ.get('EC2_TEST_CLI') == 'subprocess':
        pytest.skip('the extract wrapper needs the in-process CLI')
    trial = Trial(tmp_path, problem=True, ids=('P10.01',))
    _reach_stage_problem_index(trial)
    real_run = subprocess.run

    def drop_problem_briefs(args, *rest, **kwargs):
        result = real_run(args, *rest, **kwargs)
        if isinstance(args, list) and len(args) > 2 and str(args[1]).endswith('epe_cli.py') and args[2] == 'extract':
            for brief in Path(args[args.index('--run') + 1]).glob('*/style-briefs/p*.md'):
                brief.unlink()
        return result

    monkeypatch.setattr(subprocess, 'run', drop_problem_briefs)
    result = trial.cli('run', '--action', 'stage-problem-index', error=True)
    assert 'extracted style briefs differ' in json.dumps(result, ensure_ascii=False)


def test_pack_style_briefs_hold_only_problem_briefs(tmp_path):
    trial = Trial(tmp_path, problem=True, ids=('P10.01',))
    _reach_stage_problem_index(trial)
    trial.action('stage-problem-index')
    found = read(trial.run/'run-status.json')['actions']['stage-problem-index']['style_briefs']
    assert set(found) == {'p1'}
    folder = Path(found['p1']).parent
    assert folder.name == 'style-briefs'
    assert sorted(p.name for p in folder.iterdir()) == ['p1.md']


def test_pack_init_fails_on_card_drift(tmp_path):
    trial = Trial(tmp_path)
    assert (trial.repo/'.claude/skills/ec2-review-pack/references/solution-style/registry.json').is_file()
    card = trial.repo/'.claude/skills/ec2-review-pack/references/solution-style/cards/unit-01.md'
    card.write_text(card.read_text(encoding='utf-8') + '\n- 드리프트 합성 조항\n', encoding='utf-8')
    proc = run_pack_cli('init', '--repo', trial.repo, '--range', '0909', '--browser-owner', 'workers',
                        '--pdf-owner', 'workers', '--allow-tmp', '--run', tmp_path/'run-drift')
    assert proc.returncode == 1
    assert '동기화 불일치' in proc.stdout + proc.stderr


def _assert_no_style_inputs(brief):
    assert 'profile' not in brief and 'style_brief' not in brief and 'profile_read' not in brief
    assert not any(p.endswith('solution-style.md') or Path(p).name.startswith('style-brief')
                   or Path(p).parent.name == 'style-briefs' for p in brief['input_paths'])


def test_contract_exempt_roles_get_no_style_inputs(tmp_path):
    import pack_flow
    # source-prep is a machine action under source_contract; drop only that contract to claim it.
    prep = Trial(tmp_path/'prep')
    state = pack_flow.load_state(prep.run)
    assert state['style_brief_contract']
    pack_flow.update_state(prep.run, state['revision'], lambda s: {k: v for k, v in s.items()
                                                                  if k != 'source_contract'} | {'tasks': {}, 'actions': {}})
    state = pack_flow.load_state(prep.run)
    pack_flow.update_state(prep.run, state['revision'], lambda s: pack_flow.refresh_tasks(s))
    source_brief = read(prep.cli('task', 'claim', '--task', 'source-prep')['next']['brief'])
    _assert_no_style_inputs(source_brief)
    assert not any(p.endswith('learning-style.json') for p in source_brief['input_paths'])

    quiz = Trial(tmp_path/'quiz')
    quiz.prepare_note()
    quiz.convert()
    quiz.action('concept-draft')
    concept_brief = read(quiz.cli('task', 'claim', '--task', 'concept-review')['next']['brief'])
    _assert_no_style_inputs(concept_brief)
    assert not any(p.endswith('learning-style.json') for p in concept_brief['input_paths'])

    coordinated = coordinator_trial(tmp_path/'child')
    child_brief = read(coordinated.cli('task', 'claim', '--task', 'child-coordinator')['next']['brief'])
    _assert_no_style_inputs(child_brief)
    # Only the child coordinator freezes the parent snapshot: its child receipt binds it.
    assert str(coordinated.run/'learning-style.json') in child_brief['input_paths']


def test_legacy_run_without_style_brief_contract_reads_full_profile(tmp_path):
    import pack_flow
    trial = Trial(tmp_path)
    trial.action('candidate-index')
    trial.action('source-prep')
    state = pack_flow.load_state(trial.run)
    state.pop('style_brief_contract')
    pack_flow.update_state(trial.run, state['revision'], lambda _: state)
    stt = trial.worker('stt-0909')
    assert 'profile' not in stt and 'profile_read' not in stt and 'style_brief' not in stt
    trial.worker('scope-draft')
    author = read(trial.cli('task', 'claim', '--task', 'author-why')['next']['brief'])
    assert author['profile_read'] == '전체 필수' and 'style_brief' not in author
    assert author['profile'] in author['input_paths']
    assert not any(Path(p).name.startswith('style-brief') for p in author['input_paths'])
