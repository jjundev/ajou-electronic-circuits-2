"""Real CLI lifecycle with explicitly synthetic approvals; actual QA is in the report."""
import json
from pathlib import Path
import subprocess
import sys

import pytest
from _util import REPO, SKILL, approved, concise_fragment, make_repo
from epe_cli import load_artifacts, load_fragments, load_run


class Pipeline:
    def __init__(self, root):
        self.root = root
        self.repo = make_repo(root / 'repo', ids=('P9.23',))  # real figure and a/b
        self.run = root / 'run'
        self.folder = self.repo / '복습노트/1007'
        self.build = root / 'answers'
        self.destination = self.build / 'personal-답안.pdf'
        self.build.mkdir()
        self.destination.write_bytes(b'previous answer PDF sentinel')
        self.previous_answer_bytes = self.destination.read_bytes()
        self.originals = {p: p.read_bytes() for p in self.repo.rglob('*') if p.is_file()}
        self.call('extract', '--repo', self.repo, '--target', '1007', '--run', self.run)
        self.item = load_run(self.run)[0]
        p = self.item['pack'].problems[0]
        (self.item['folder'] / 'explanations/p1.html').write_text(concise_fragment(p))
        self.call('build', '--run', self.run)
        self.call('check', '--run', self.run)
        self.artifacts = load_artifacts(self.item)
        self.overlay = self.folder / self.artifacts.manifest.relative_to(self.artifacts.html.parent).parent / 'answer-overlay.json'

    def call(self, *args, success=True):
        result = subprocess.run([sys.executable, str(SKILL / 'scripts/epe_cli.py'), *map(str, args)], capture_output=True, text=True)
        if success: assert result.returncode == 0, result.stdout + result.stderr
        return result

    def approve_publish(self):
        review = approved(self.item['pack'], load_fragments(self.item), self.artifacts)
        (self.item['folder'] / 'review.json').write_text(json.dumps(review))
        self.call('publish', '--run', self.run)

    def run_answers(self, overlay=None):
        # Only repo path configuration is injected; all CLI and overlay code is real.
        wrapper = """import sys
from pathlib import Path
import build_workbook, assemble
build_workbook.paths.ROOT = Path(sys.argv[1])
assemble.TEXTBOOK = Path(sys.argv[1]) / '교과서/마이크로전자회로'
raise SystemExit(build_workbook.main(['build_workbook.py', *sys.argv[2:]]))
"""
        return subprocess.run([sys.executable, '-c', wrapper, str(self.repo), '--ids', 'P9.23',
            '--name', 'personal', '--mode', 'answers', '--answer-overlay', str(overlay or self.overlay),
            '--json-only', '--layout', 'video-16x9', '--build-dir', str(self.build), '--pdf-dir', str(self.build)],
            cwd=REPO / 'workbook', capture_output=True, text=True)


@pytest.fixture
def pipeline(tmp_path):
    return Pipeline(tmp_path)


def test_published_core_drives_pdf_data(pipeline):
    p = pipeline
    p.approve_publish()
    result = p.run_answers()
    assert result.returncode == 0, result.stdout + result.stderr
    data = json.loads((p.build / 'personal-답안.json').read_text())
    solution = data['problems'][0]['solution']
    assert '(a)' in solution['answer'] and '(b)' in solution['answer']
    assert solution['answer'].count('최종 답은 $1$') == 2
    assert [s['label'] for s in solution['steps']] == ['(a) 회로 판단', '(b) 회로 판단']
    assert '첫 식에서 계산하고' not in json.dumps(solution, ensure_ascii=False)
    assert all(path.read_bytes() == before for path, before in p.originals.items())
    assert p.destination.read_bytes() == p.previous_answer_bytes


@pytest.mark.parametrize('mutation', ['unreviewed', 'profile', 'overlay', 'source', 'figure'])
def test_unreviewed_or_changed_bundle_never_replaces_answer(pipeline, mutation):
    p = pipeline
    if mutation == 'unreviewed':
        result = p.call('publish', '--run', p.run, success=False)
        assert result.returncode != 0
        overlay = p.artifacts.manifest.parent / 'answer-overlay.json'
    else:
        p.approve_publish()
        overlay = p.overlay
        if mutation == 'profile': target = p.repo / '.claude/skills/ec2-review-pack/references/solution-style.md'
        elif mutation == 'overlay': target = p.overlay
        elif mutation == 'source': target = next((p.repo / '교과서').rglob('P9.23.md'))
        else: target = next((p.repo / '교과서').rglob('*.png'))
        target.write_bytes(target.read_bytes() + b'\n')
    result = p.run_answers(overlay)
    assert result.returncode != 0, result.stdout
    assert p.destination.read_bytes() == p.previous_answer_bytes
    assert not (p.build / 'personal-답안.json').exists()


def test_parent_failure_restores_coherent_pack(pipeline):
    """Real parent file APIs restore a published bundle after actual child rejection."""
    p = pipeline
    p.approve_publish()
    old_answer = p.folder / '복습문제_1007_Diff_Amp-답안.pdf'
    old_answer.write_bytes(p.previous_answer_bytes)
    (p.folder / '.assets/정리노트_1007_Diff_Amp.md').write_text('old matching note')
    before = {f.relative_to(p.folder).as_posix(): f.read_bytes() for f in p.folder.rglob('*') if f.is_file()}
    restore_run = p.root / 'parent'; restore_run.mkdir()
    parent_scripts = REPO / '.claude/skills/ec2-review-pack/scripts'
    sys.path.insert(0, str(parent_scripts))
    try:
        from pack_files import prepare_pack, inventory_pack, recover_pack
    finally:
        sys.path.remove(str(parent_scripts))
    (p.repo / 'STT').mkdir()
    manifest = restore_run / 'manifest.json'
    manifest.write_text(json.dumps({'range': '1007', 'slug': 'Diff_Amp',
                                    'problems': [{'id': 'P9.23'}]}))
    prepared = prepare_pack(p.repo, restore_run, manifest)
    assert Path(prepared['basic']).is_file() and Path(prepared['explanations']).is_file()
    # A new parent assembly changes input, causing the real child source guard to fail.
    (p.folder / '.assets/problems.txt').write_text('P9.23 | changed selection\n')
    note = p.folder / '정리노트_1007_Diff_Amp.html'
    note.write_text('new unapproved note')
    # Save the owned post-write inventory now, never recapture it at recovery.
    expected_current = inventory_pack(p.repo, '1007')
    result = p.call('build', '--run', p.run, success=False)
    assert result.returncode != 0 and '추출' in result.stderr
    assert old_answer.read_bytes() == p.previous_answer_bytes
    restored = recover_pack(p.repo, restore_run, '1007', expected_current)
    assert restored['status'] == 'restored'
    after = {f.relative_to(p.folder).as_posix(): f.read_bytes() for f in p.folder.rglob('*') if f.is_file()}
    assert after == before
    withheld = Path(restored['withheld'])
    assert (withheld / '.assets/problems.txt').read_text() == 'P9.23 | changed selection\n'
    assert p.run_answers().returncode == 0  # restored bundle remains coherent to real consumer


def make_registry_repo(tmp_path, *, ids=('E9.05',)):
    import shutil
    from _util import make_repo, REPO
    repo = make_repo(tmp_path / 'repo', ids=ids)
    src_dir = REPO / '.claude/skills/ec2-review-pack/references/solution-style'
    dst_dir = repo / '.claude/skills/ec2-review-pack/references/solution-style'
    shutil.copytree(src_dir, dst_dir)
    # Cards' history_refs must resolve for `write_compiled_style` (card lint) in the temp repo.
    history = 'docs/learning/solution-style-updates'
    shutil.copytree(REPO / history, repo / history)
    return repo


def test_extract_with_registry_writes_sliced_briefs_and_prefills_only_auto_na(tmp_path):
    from epe_cli import extract, load_run, build, load_fragments
    from _util import concise_fragment
    repo = make_registry_repo(tmp_path, ids=('E9.05',))
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 0
    item = load_run(run)[0]
    folder = item['folder']
    routing = json.loads((folder / 'style-routing.json').read_text(encoding='utf-8'))
    assert set(routing['problems']['p1']['auto_not_applicable']) == {'FREQ-01', 'FREQ-02'}
    p1_brief = (folder / 'style-briefs/p1.md').read_text(encoding='utf-8')
    assert 'freq-01' not in p1_brief and 'unit-01' in p1_brief
    assert (folder / 'style-briefs/reviewer.md').is_file()

    p = item['pack'].problems[0]
    (folder / 'explanations/p1.html').write_text(concise_fragment(p), encoding='utf-8')
    build(item, load_fragments(item))
    review = json.loads((folder / 'review.json').read_text(encoding='utf-8'))
    audit_item = review['learning_style_audit']['items'][f'p1:{p.subparts[0]}']
    assert audit_item['status'] == 'not_run' and audit_item['reviewer'] == ''
    assert audit_item['rules']['FREQ-01']['disposition'] == 'not_applicable'
    assert audit_item['rules']['FREQ-01']['evidence'].startswith('[auto-router]')
    assert audit_item['rules']['UNIT-01']['evidence'] == ''


def test_prefilled_audit_still_blocks_publish_until_reviewer_completes_active_rules(tmp_path):
    # Review Focus #4
    from epe_cli import extract, load_run, build, load_fragments, load_artifacts
    from epe_publish import publish_explanation
    from epe_types import ExplainError
    from _util import concise_fragment
    repo = make_registry_repo(tmp_path, ids=('E9.05',))
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 0
    item = load_run(run)[0]
    p = item['pack'].problems[0]
    (item['folder'] / 'explanations/p1.html').write_text(concise_fragment(p), encoding='utf-8')
    fragments = load_fragments(item)
    build(item, fragments)
    artifacts = load_artifacts(item)
    review = json.loads((item['folder'] / 'review.json').read_text(encoding='utf-8'))
    for kind in ('source_visual', 'browser', 'content', 'independent'):
        review[kind]['status'] = 'pass'
        review[kind]['reviewer'] = 'qa'
        review[kind]['evidence'] = 'checked'
        for sub in review[kind].get('items', {}).values():
            sub.update(status='pass', reviewer='qa', evidence='checked', method='sympy', conclusion='match')
    with pytest.raises(ExplainError, match='개인화'):
        publish_explanation(item['pack'], artifacts, fragments, review, item['pack'].folder, tmp_path / 'bak', repo)


def test_completed_rule_audit_still_needs_item_pass_and_reviewer(tmp_path):
    # Review Focus #4, sharpened: every active rule is audited, yet the item itself is not signed off.
    from epe_cli import extract, load_run, build, load_fragments, load_artifacts
    from epe_publish import publish_explanation
    from epe_types import ExplainError
    from _util import concise_fragment
    repo = make_registry_repo(tmp_path, ids=('E9.05',))
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 0
    item = load_run(run)[0]
    p = item['pack'].problems[0]
    (item['folder'] / 'explanations/p1.html').write_text(concise_fragment(p), encoding='utf-8')
    fragments = load_fragments(item)
    build(item, fragments)
    artifacts = load_artifacts(item)
    review = json.loads((item['folder'] / 'review.json').read_text(encoding='utf-8'))
    for kind in ('source_visual', 'browser', 'content', 'independent'):
        review[kind]['status'] = 'pass'
        review[kind]['reviewer'] = 'qa'
        review[kind]['evidence'] = 'checked'
        for sub in review[kind].get('items', {}).values():
            sub.update(status='pass', reviewer='qa', evidence='checked', method='sympy', conclusion='match')
    prefilled = 0
    for audit_item in review['learning_style_audit']['items'].values():
        assert audit_item['status'] == 'not_run' and audit_item['reviewer'] == ''
        for rule in audit_item['rules'].values():
            if rule['evidence'].startswith('[auto-router]'):
                prefilled += 1
                continue
            rule.update(disposition='applied', evidence='checked')
    assert prefilled  # auto-router prefills are left as extract/build wrote them
    with pytest.raises(ExplainError) as caught:
        publish_explanation(item['pack'], artifacts, fragments, review, item['pack'].folder, tmp_path / 'bak', repo)
    message = str(caught.value)
    assert '실제 pass 검토 필요' in message and 'reviewer 누락' in message
    assert '규칙 감사 누락' not in message


def test_rerender_after_card_edit_resets_approval_without_crash(tmp_path):
    import shutil
    from epe_cli import extract, load_run, build, load_fragments, load_artifacts, rerender
    from _util import approved, concise_fragment
    from learning_style import write_compiled_style
    repo = make_registry_repo(tmp_path, ids=('P10.02',))
    run1 = tmp_path / 'run1'
    assert extract(repo, '1007', run1) == 0
    item = load_run(run1)[0]
    for p in item['pack'].problems:
        (item['folder'] / 'explanations' / f'{p.id}.html').write_text(concise_fragment(p), encoding='utf-8')
    fragments = load_fragments(item)
    build(item, fragments)
    artifacts = load_artifacts(item)
    reviews = approved(item['pack'], fragments, artifacts)
    shutil.copytree(artifacts.html.parent, item['pack'].folder, dirs_exist_ok=True)
    data = item['pack'].folder / artifacts.manifest.relative_to(artifacts.html.parent).parent
    (data / 'validation.json').write_text(json.dumps(reviews), encoding='utf-8')

    # Edit a rule card and rebuild solution-style.md, then rerender the older published pack
    card = repo / '.claude/skills/ec2-review-pack/references/solution-style/cards/unit-01.md'
    card.write_text(card.read_text(encoding='utf-8').replace('공학 단위', '공학 단위 개정'), encoding='utf-8', newline='\n')
    write_compiled_style(repo)
    run2 = tmp_path / 'run2'
    assert rerender(repo, '1007', run2) == 0
    rebuilt = json.loads((load_run(run2)[0]['folder'] / 'review.json').read_text(encoding='utf-8'))
    assert rebuilt['content']['status'] == 'not_run'


def test_extract_fails_closed_when_cards_and_compiled_style_drift(tmp_path, capsys):
    from epe_cli import extract
    repo = make_registry_repo(tmp_path, ids=('E9.05',))
    card = repo / '.claude/skills/ec2-review-pack/references/solution-style/cards/unit-01.md'
    card.write_text(card.read_text(encoding='utf-8').replace('공학 단위', '공학 단위 개정'), encoding='utf-8', newline='\n')
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 1
    assert '동기화 불일치' in capsys.readouterr().err
    assert not list(run.rglob('style-routing.json')) and not list(run.rglob('style-briefs'))
    assert json.loads((run / 'run.json').read_text(encoding='utf-8'))['targets'] == []
    assert list(run.glob('review-*')) == []


def test_extract_failure_leaves_no_half_bucket(tmp_path, capsys, monkeypatch):
    # Card/compiled drift is caught by load_source before the bucket exists; a failure while
    # writing the style bundle happens after mkdir and must not leave a half-made bucket behind.
    import epe_cli
    from epe_source import write_style_bundle
    from epe_types import ExplainError
    repo = make_registry_repo(tmp_path, ids=('E9.05',))

    def half_written(repo, pack, folder):
        write_style_bundle(repo, pack, folder)
        raise ExplainError('개인 명세 브리프 생성 실패: injected')

    monkeypatch.setattr(epe_cli, 'write_style_bundle', half_written)
    run = tmp_path / 'run'
    assert epe_cli.extract(repo, '1007', run) == 1
    assert 'injected' in capsys.readouterr().err
    assert list(run.glob('review-*')) == []
    assert json.loads((run / 'run.json').read_text(encoding='utf-8'))['targets'] == []


@pytest.mark.parametrize('stage', ['check', 'publish'])
def test_check_and_publish_fail_closed_on_style_drift(tmp_path, capsys, stage):
    from epe_cli import extract, load_run, build, load_fragments, load_artifacts, main
    from epe_publish import publish_explanation
    from epe_types import ExplainError
    from _util import approved, concise_fragment
    repo = make_registry_repo(tmp_path, ids=('E9.05',))
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 0
    item = load_run(run)[0]
    p = item['pack'].problems[0]
    (item['folder'] / 'explanations/p1.html').write_text(concise_fragment(p), encoding='utf-8')
    fragments = load_fragments(item)
    build(item, fragments)
    artifacts = load_artifacts(item)
    card = repo / '.claude/skills/ec2-review-pack/references/solution-style/cards/unit-01.md'
    card.write_text(card.read_text(encoding='utf-8').replace('공학 단위', '공학 단위 개정'), encoding='utf-8', newline='\n')
    capsys.readouterr()
    if stage == 'check':
        assert main(['check', '--run', str(run)]) == 1
        assert '동기화 불일치' in capsys.readouterr().err
        assert not (item['folder'] / 'machine.json').exists()
    else:
        review = approved(item['pack'], fragments, artifacts)
        with pytest.raises(ExplainError, match='동기화 불일치'):
            publish_explanation(item['pack'], artifacts, fragments, review, item['pack'].folder,
                                tmp_path / 'bak', repo)


def test_extract_without_registry_writes_no_style_bundle_and_prefills_nothing(tmp_path):
    from epe_cli import extract, load_run, build, load_fragments
    from epe_source import write_style_bundle
    repo = make_repo(tmp_path / 'repo', ids=('E9.05',))
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 0
    item = load_run(run)[0]
    folder = item['folder']
    assert not (folder / 'style-routing.json').exists() and not (folder / 'style-briefs').exists()
    assert write_style_bundle(repo, item['pack'], folder) is None
    assert not (folder / 'style-routing.json').exists()
    p = item['pack'].problems[0]
    (folder / 'explanations/p1.html').write_text(concise_fragment(p), encoding='utf-8')
    build(item, load_fragments(item))
    review = json.loads((folder / 'review.json').read_text(encoding='utf-8'))
    rules = review['learning_style_audit']['items'][f'p1:{p.subparts[0]}']['rules']
    assert all(rule == {'disposition': '', 'evidence': ''} for rule in rules.values())


def test_build_rejects_edited_style_routing(tmp_path):
    from epe_cli import extract, load_run, build, load_fragments
    from epe_types import ExplainError
    repo = make_registry_repo(tmp_path, ids=('E9.05',))
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 0
    item = load_run(run)[0]
    folder = item['folder']
    path = folder / 'style-routing.json'
    routing = json.loads(path.read_text(encoding='utf-8'))
    routing['problems']['p1']['auto_not_applicable']['UNIT-01'] = 'forged'
    path.write_text(json.dumps(routing), encoding='utf-8')
    p = item['pack'].problems[0]
    (folder / 'explanations/p1.html').write_text(concise_fragment(p), encoding='utf-8')
    with pytest.raises(ExplainError, match='style-routing'):
        build(item, load_fragments(item))


@pytest.mark.parametrize('tamper', ['append', 'delete_reviewer', 'extra_file', 'drop_routing'])
def test_build_rejects_tampered_style_brief(tmp_path, tamper):
    from epe_cli import extract, load_run, build, load_fragments
    from epe_types import ExplainError
    repo = make_registry_repo(tmp_path, ids=('E9.05',))
    run = tmp_path / 'run'
    assert extract(repo, '1007', run) == 0
    item = load_run(run)[0]
    folder = item['folder']
    briefs = folder / 'style-briefs'
    if tamper == 'append':
        with (briefs / 'p1.md').open('a', encoding='utf-8', newline='\n') as out:
            out.write('- forged rule\n')
    elif tamper == 'delete_reviewer':
        (briefs / 'reviewer.md').unlink()
    elif tamper == 'drop_routing':
        with (briefs / 'p1.md').open('a', encoding='utf-8', newline='\n') as out:
            out.write('- forged rule\n')
        (folder / 'style-routing.json').unlink()
    else:
        (briefs / 'p2.md').write_text('stray\n', encoding='utf-8', newline='\n')
    p = item['pack'].problems[0]
    (folder / 'explanations/p1.html').write_text(concise_fragment(p), encoding='utf-8')
    with pytest.raises(ExplainError, match='style-briefs|style-routing'):
        build(item, load_fragments(item))
    assert not (folder / 'review.json').exists()
