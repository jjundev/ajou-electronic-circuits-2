"""개인 명세 바이트와 검토 감사의 완전성을 실제 파일로 확인한다."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from learning_style import (
    REGISTRY_PATH,
    STYLE_PATH,
    LearningStyleError,
    build_style_markdown,
    check_style,
    compile_pack_reviewer_brief,
    compile_problem_brief,
    compile_surface_brief,
    extract_problem_signals,
    has_registry,
    lint_style,
    read_style,
    route_problem_style,
    validate_style_audit,
    write_compiled_style,
)


def write_profile(tmp_path, ids):
    profile = tmp_path / '.claude/skills/ec2-review-pack/references/solution-style.md'
    profile.parent.mkdir(parents=True)
    profile.write_text('# Profile\n\n' + '\n'.join(f'### {rule_id}\nRule.\n' for rule_id in ids), encoding='utf-8')
    return tmp_path


@pytest.fixture
def snapshot(tmp_path):
    return read_style(write_profile(tmp_path, ['UNIT-01', 'EXPLAIN-01']))


@pytest.fixture
def valid_audit(snapshot):
    return {
        'learning_style': copy.deepcopy(snapshot),
        'items': {'p1:main': {
            'status': 'pass', 'reviewer': 'content reviewer',
            'rules': {
                'UNIT-01': {'disposition': 'applied', 'evidence': 'Core step 1 converts μA to mA.'},
                'EXPLAIN-01': {'disposition': 'applied', 'evidence': 'Core precedes the detailed derivation.'},
            },
        }},
    }


def test_snapshot_detects_any_byte_change(tmp_path):
    repo = write_profile(tmp_path, ['UNIT-01', 'EXPLAIN-01'])
    snapshot = read_style(repo)
    assert snapshot['rule_ids'] == ['UNIT-01', 'EXPLAIN-01']
    assert snapshot['path'] == '.claude/skills/ec2-review-pack/references/solution-style.md'
    profile = repo / snapshot['path']
    assert snapshot['sha256'] == hashlib.sha256(profile.read_bytes()).hexdigest()
    check_style(repo, snapshot)
    profile.write_bytes(profile.read_bytes() + b'\n')
    with pytest.raises(LearningStyleError, match='명세 변경'):
        check_style(repo, snapshot)


def test_missing_profile_fails(tmp_path):
    with pytest.raises(LearningStyleError):
        read_style(tmp_path)


def test_duplicate_rule_id_fails(tmp_path):
    with pytest.raises(LearningStyleError):
        read_style(write_profile(tmp_path, ['UNIT-01', 'UNIT-01']))


def test_no_rule_headings_fails(tmp_path):
    with pytest.raises(LearningStyleError):
        read_style(write_profile(tmp_path, []))


def test_titled_headings_keep_document_order_and_ignore_code(tmp_path):
    repo = write_profile(tmp_path, [])
    (repo / '.claude/skills/ec2-review-pack/references/solution-style.md').write_text(
        '# Profile\n### EXPLAIN-01: 설명\n```md\n### FAKE-01\n```\n'
        '~~~md\n### FAKE-02\n~~~\n### UNIT-01: 단위\n', encoding='utf-8')
    assert read_style(repo)['rule_ids'] == ['EXPLAIN-01', 'UNIT-01']


def test_audit_rejects_missing_rule_or_item(valid_audit, snapshot):
    assert validate_style_audit(valid_audit, snapshot, ['p1:main']) == []
    del valid_audit['items']['p1:main']['rules']['UNIT-01']
    assert validate_style_audit(valid_audit, snapshot, ['p1:main'])
    assert validate_style_audit(valid_audit, snapshot, ['p1:main', 'p1:b'])


@pytest.mark.parametrize('evidence', ['', ' \n\t', None, 7])
def test_empty_reason_fails(valid_audit, snapshot, evidence):
    valid_audit['items']['p1:main']['rules']['UNIT-01']['evidence'] = evidence
    assert validate_style_audit(valid_audit, snapshot, ['p1:main'])


def test_not_applicable_with_reason_passes(valid_audit, snapshot):
    valid_audit['items']['p1:main']['rules']['UNIT-01'] = {
        'disposition': 'not_applicable', 'evidence': 'This qualitative item contains no numeric units.',
    }
    assert validate_style_audit(valid_audit, snapshot, ['p1:main']) == []


def test_extra_item_fails(valid_audit, snapshot):
    valid_audit['items']['p2:main'] = copy.deepcopy(valid_audit['items']['p1:main'])
    assert validate_style_audit(valid_audit, snapshot, ['p1:main'])


def test_extra_rule_fails(valid_audit, snapshot):
    valid_audit['items']['p1:main']['rules']['EXTRA-01'] = {
        'disposition': 'applied', 'evidence': 'Extra rule.',
    }
    assert validate_style_audit(valid_audit, snapshot, ['p1:main'])


@pytest.mark.parametrize('status', ['not_run', 'fail', None, 'PASS'])
def test_only_actual_pass_status_is_accepted(valid_audit, snapshot, status):
    valid_audit['items']['p1:main']['status'] = status
    assert validate_style_audit(valid_audit, snapshot, ['p1:main'])


def test_empty_reviewer_fails(valid_audit, snapshot):
    valid_audit['items']['p1:main']['reviewer'] = ' '
    assert validate_style_audit(valid_audit, snapshot, ['p1:main'])


def test_unknown_disposition_fails(valid_audit, snapshot):
    valid_audit['items']['p1:main']['rules']['UNIT-01']['disposition'] = 'skipped'
    assert validate_style_audit(valid_audit, snapshot, ['p1:main'])


@pytest.mark.parametrize('field,value', [
    ('sha256', '0' * 64), ('path', 'elsewhere.md'), ('rule_ids', ['EXPLAIN-01', 'UNIT-01']),
])
def test_stale_or_mismatched_audit_snapshot_fails(valid_audit, snapshot, field, value):
    valid_audit['learning_style'][field] = value
    assert validate_style_audit(valid_audit, snapshot, ['p1:main'])


@pytest.mark.parametrize('audit', [None, [], {}, {'items': []}, {'items': {'p1:main': None}}])
def test_malformed_audit_returns_errors(snapshot, audit):
    assert validate_style_audit(audit, snapshot, ['p1:main'])


def test_empty_item_set_and_duplicate_expected_items(valid_audit, snapshot):
    assert validate_style_audit({'learning_style': snapshot, 'items': {}}, snapshot, []) == []
    assert validate_style_audit(valid_audit, snapshot, ['p1:main', 'p1:main'])


def test_cli_snapshot_check_and_fail_closed(tmp_path):
    repo = write_profile(tmp_path, ['UNIT-01', 'EXPLAIN-01'])
    script = Path(__file__).resolve().parents[1] / 'learning_style.py'
    output = tmp_path / 'run/learning-style.json'
    command = [sys.executable, str(script)]
    result = subprocess.run(command + ['snapshot', '--repo', str(repo), '--out', str(output)], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    snapshot = json.loads(output.read_text())
    audit = {'learning_style': snapshot, 'items': {'p1:main': {
        'status': 'pass', 'reviewer': 'reviewer', 'rules': {
            rule_id: {'disposition': 'applied', 'evidence': 'Reviewed core.'}
            for rule_id in ['UNIT-01', 'EXPLAIN-01']
        },
    }}}
    audit_path = tmp_path / 'audit.json'
    audit_path.write_text(json.dumps(audit))
    check = command + ['check', '--repo', str(repo), '--snapshot', str(output), '--audit', str(audit_path), '--items', 'p1:main']
    result = subprocess.run(check, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert 'style PASS' in result.stdout
    audit['items']['p1:main']['status'] = 'not_run'
    audit_path.write_text(json.dumps(audit))
    result = subprocess.run(check, capture_output=True, text=True)
    assert result.returncode != 0
    assert 'style PASS' not in result.stdout
    audit_path.write_text('{bad json')
    result = subprocess.run(check, capture_output=True, text=True)
    assert result.returncode != 0
    assert 'Traceback' not in result.stderr


def write_registry_repo(tmp_path, *, card_body=None, max_lines=35, history_exists=True):
    base = tmp_path / '.claude/skills/ec2-review-pack/references/solution-style'
    cards = base / 'cards'
    cards.mkdir(parents=True)
    if history_exists:
        hist = tmp_path / 'docs/learning/solution-style-updates/2026-10-21-note.md'
        hist.parent.mkdir(parents=True)
        hist.write_text('# Archive\n', encoding='utf-8', newline='\n')
    (cards / '00-preamble.md').write_text('# 전자회로2 개인 풀이 방식\n\n공통 원칙.\n', encoding='utf-8', newline='\n')
    default_body = (
        '#### unit-01: 공학 단위\n'
        '- **조건:** 수치 계산이 있는 문항.\n'
        '- **규칙:** V·mA·kΩ·mS 단위를 유지한다.\n'
        '- **패턴:**\n'
        '  - ❌ `100e-6 * 5000`\n'
        '  - ✅ `0.1 mA * 5 kΩ = 0.5 V`\n'
        '- **검수:** 단위 환산 인자 $10^3$ 누락이 없는가?\n'
    )
    (cards / 'unit-01.md').write_text(card_body or default_body, encoding='utf-8', newline='\n')
    registry = {
        'schema_version': 2,
        'version_date': '2026-12-01',
        'max_card_lines': max_lines,
        'preamble': 'cards/00-preamble.md',
        'rules': [{
            'id': 'UNIT-01',
            'title': '공학 단위와 환산',
            'auto_na_signal': 'numeric',
            'cards': [{
                'card_id': 'unit-01',
                'file': 'cards/unit-01.md',
                'surfaces': ['explain', 'note', 'pdf'],
                'signals': ['numeric'],
                'history_refs': ['docs/learning/solution-style-updates/2026-10-21-note.md'],
            }],
        }],
    }
    (tmp_path / REGISTRY_PATH).write_text(json.dumps(registry, ensure_ascii=False, indent=2) + '\n',
                                          encoding='utf-8', newline='\n')
    return tmp_path


def test_build_is_deterministic_lf_and_read_style_detects_registry_drift(tmp_path):
    repo = write_registry_repo(tmp_path)
    assert has_registry(repo) is True
    out = write_compiled_style(repo)
    assert b'\r\n' not in out.read_bytes()
    assert lint_style(repo) == []
    snap = read_style(repo)
    assert snap['rule_ids'] == ['UNIT-01']
    # Mutating a source card without rebuilding must fail read_style/check_style
    card = repo / '.claude/skills/ec2-review-pack/references/solution-style/cards/unit-01.md'
    card.write_text(card.read_text(encoding='utf-8') + '<!-- drift -->\n', encoding='utf-8', newline='\n')
    with pytest.raises(LearningStyleError, match='동기화 불일치'):
        read_style(repo)


def test_lint_rejects_oversized_card_missing_slots_and_archaeology(tmp_path):
    repo = write_registry_repo(tmp_path, max_lines=5)
    errors = lint_style(repo, check_compiled=False)
    assert any('35' in e or '줄' in e for e in errors)

    bad_card = '#### unit-01: 제목\n- **관찰:** 과거 필기\n- **조건:** c\n'
    repo2 = write_registry_repo(tmp_path / 'r2', card_body=bad_card, history_exists=False)
    errors2 = lint_style(repo2, check_compiled=False)
    assert any('관찰' in e for e in errors2)
    assert any('패턴' in e for e in errors2)
    assert any('history_refs' in e for e in errors2)


def test_lint_rejects_unclosed_code_fence_and_ignores_fenced_headings(tmp_path):
    fenced_ok = (
        '#### unit-01: 공학 단위\n'
        '- **조건:** 수치 문항.\n'
        '- **규칙:** 단위를 유지한다.\n'
        '- **패턴:**\n'
        '  - ❌ 나쁜 예\n'
        '  - ✅ 좋은 예:\n'
        '```md\n'
        '### FAKE-99: 코드 펜스 안 가짜 규칙\n'
        '```\n'
        '- **검수:** 단위가 맞는가?\n'
    )
    repo = write_registry_repo(tmp_path / 'ok', card_body=fenced_ok)
    write_compiled_style(repo)
    assert lint_style(repo) == []
    assert read_style(repo)['rule_ids'] == ['UNIT-01']

    unclosed = fenced_ok.replace('```\n- **검수:**', '- **검수:**')
    repo_bad = write_registry_repo(tmp_path / 'bad', card_body=unclosed)
    assert any('코드 펜스' in e for e in lint_style(repo_bad, check_compiled=False))


def test_lint_pins_card_line_limit_at_35_with_valid_registry(tmp_path):
    def card_with_lines(total):
        head = (
            '#### unit-01: 공학 단위\n'
            '- **조건:** 수치 계산이 있는 문항.\n'
            '- **규칙:** 단위를 유지한다.\n'
            '- **패턴:**\n'
            '  - ❌ `100e-6 * 5000`\n'
            '  - ✅ `0.1 mA * 5 kΩ = 0.5 V`\n'
        )
        filler = ''.join(f'  - 보충 {n}\n' for n in range(total - 7))
        body = head + filler + '- **검수:** 단위가 맞는가?\n'
        assert len(body.splitlines()) == total
        return body

    over = write_registry_repo(tmp_path / 'over', card_body=card_with_lines(36))
    errors = lint_style(over, check_compiled=False)
    assert any('36줄' in e for e in errors)
    assert not any('max_card_lines' in e for e in errors)

    at_limit = write_registry_repo(tmp_path / 'limit', card_body=card_with_lines(35))
    assert lint_style(at_limit, check_compiled=False) == []


REPO_ROOT = Path(__file__).resolve().parents[2]
# 브리프 크기 예산(ec2-update-solution-style SKILL.md '브리프 크기 예산'). 초과하면 카드를 줄이거나 나누고,
# 예산 상향은 사용자 승인 없이 하지 않는다.
COMPILED_BUDGET = 52_000
MOS_AUTHOR_BRIEF_BUDGET = 24_000
SVG_BRIEF_BUDGET = 9_000
BUDGET_HINT = '카드를 줄이거나 나누고, 예산 상향은 사용자 승인 후에만'
EXPECTED_FOURTEEN_IDS = [
    'UNIT-01', 'CALC-01', 'CALC-02', 'CIRCUIT-01', 'CIRCUIT-02',
    'GAIN-01', 'DEGEN-01', 'SCALE-01', 'BIAS-01', 'NOTATION-01',
    'EXPLAIN-01', 'CORRECT-01', 'FREQ-01', 'FREQ-02',
]


def test_real_repo_registry_passes_lint_and_preserves_fourteen_rule_ids():
    assert has_registry(REPO_ROOT) is True
    assert lint_style(REPO_ROOT) == []
    snap = read_style(REPO_ROOT)
    # 원래 14개 규칙의 ID와 순서는 고정, 새 규칙은 끝에 덧붙일 수 있다(ec2-update-solution-style).
    assert snap['rule_ids'][:14] == EXPECTED_FOURTEEN_IDS
    assert len(snap['rule_ids']) == len(set(snap['rule_ids']))
    compiled_bytes = (REPO_ROOT / STYLE_PATH).read_bytes()
    assert len(compiled_bytes) < COMPILED_BUDGET, (
        f'컴파일 명세 예산 {COMPILED_BUDGET:,} B 초과: {len(compiled_bytes):,} B ({BUDGET_HINT})')
    assert '위치 표시 예외' in compiled_bytes.decode('utf-8')


def test_router_excludes_freq_on_dc_cascode_and_keeps_core_rules():
    meta = {'id': 'P9.14', 'kind': '장말문제', 'number': '9.14', 'section': '9.1.1 전류원으로서의 캐스코드'}
    sections = [
        ('조건', '- $I_D = 0.5\\ \\text{mA}$, $\\mu_n C_{ox} = 100\\ \\mu\\text{A/V}^2$'),
        ('구할 것', '- 출력 저항 $R_{out}$을 구하라.'),
        ('회로', '```spice\nM1 out g1 x 0 nmos\nM2 x g2 0 0 nmos\n```'),
    ]
    route = route_problem_style(REPO_ROOT, meta, sections)
    assert 'mos' in route['signals'] and 'numeric' in route['signals']
    assert 'freq' not in route['signals']
    assert set(route['auto_not_applicable']) == {'FREQ-01', 'FREQ-02'}
    brief = compile_problem_brief(REPO_ROOT, route, role='author', problem_label='p1 (P9.14)')
    assert 'freq-01' not in brief and 'freq-02' not in brief
    size = len(brief.encode('utf-8'))
    assert size < MOS_AUTHOR_BRIEF_BUDGET, (
        f'MOS 문항 author 브리프 예산 {MOS_AUTHOR_BRIEF_BUDGET:,} B 초과: {size:,} B ({BUDGET_HINT})')


def test_router_includes_freq_on_multichapter_exam_or_capacitor_symbol():
    # Review Focus #1: exam without `section`, mixing ch10 & ch11, Miller cap only in subpart (2)
    meta = {'id': '2023-1_중간-Q1', 'kind': '기출', 'textbook_chapters': [10, 11]}
    sections = [
        ('조건', '- 대칭 차동 증폭기 회로이다.'),
        ('구할 것', '- (1) 공통 모드 제거 원리를 설명하라.\n- (2) 입력 Miller 커패시턴스를 설명하라.'),
        ('회로 — 없음 (서술형)', ''),
    ]
    route = route_problem_style(REPO_ROOT, meta, sections)
    assert {'freq', 'diff_mirror', 'mos', 'bjt'} <= set(route['signals'])
    assert 'FREQ-01' not in route['auto_not_applicable']
    assert 'FREQ-02' not in route['auto_not_applicable']


def test_numeric_signal_ignores_subscript_digits_but_catches_real_values():
    # Review Focus #3: $M_1$, $Q_2$, $r_{o1}$ subscripts must NOT trigger numeric
    qual_meta = {'id': 'P9.01', 'kind': '장말문제', 'section': '9.1 Cascode'}
    qual_sections = [
        ('조건', '- 트랜지스터 $M_1$, $M_2$가 포화 영역에서 동작하고 $r_{o1}, r_{o2}$는 유한하다.'),
        ('구할 것', '- 소신호 출력 저항 $R_{out}$의 기호식을 유도하라.'),
        ('회로', '```spice\nM1 out g1 s1 0 nmos\n```'),
    ]
    qual_route = route_problem_style(REPO_ROOT, qual_meta, qual_sections)
    assert 'numeric' not in qual_route['signals']
    assert {'UNIT-01', 'CALC-02'} <= set(qual_route['auto_not_applicable'])

    num_sections = [('조건', '- $I_{D1} = 1\\ \\text{mA}$'), ('구할 것', '- $g_{m1}$을 구하라.')]
    num_route = route_problem_style(REPO_ROOT, qual_meta, num_sections)
    assert 'numeric' in num_route['signals']
    assert 'UNIT-01' not in num_route['auto_not_applicable']


def test_surface_brief_svg_contains_only_svg_cards():
    svg_brief = compile_surface_brief(REPO_ROOT, 'svg')
    assert 'notation-01-svg-font' in svg_brief
    assert 'circuit-02-svg-port' in svg_brief
    # FREQ-02 표 카드는 SVG 작도 규칙(점 옆 노드 라벨·(0) 표시·원회로 기생 C·밀러 전후 탭)을 담는다.
    assert '#### freq-02-cap-table:' in svg_brief
    assert 'freq-01' not in svg_brief
    assert 'unit-01' not in svg_brief
    svg_bytes = len(svg_brief.encode('utf-8'))
    assert svg_bytes < SVG_BRIEF_BUDGET, (
        f'svg 표면 브리프 예산 {SVG_BRIEF_BUDGET:,} B 초과: {svg_bytes:,} B ({BUDGET_HINT})')


def test_router_freq_from_spice_capacitor_and_signals_are_sorted():
    meta = {'id': 'P10.02', 'kind': '장말문제', 'section': '10.1 General Considerations'}
    sections = [
        ('원문', 'Repeat Problem 10.1 for the circuit of Fig. 10.2(a).'),
        ('조건', '- 회로: Fig 10.2(a)'),
        ('구할 것', '- 소신호 이득'),
        ('회로 — Fig 10.2(a)', '```spice\nQ1 X n2 0 npn\nCC n1 n2 ; 결합\n```'),
    ]
    route = route_problem_style(REPO_ROOT, meta, sections)
    assert route['signals'] == sorted(route['signals'])
    assert {'freq', 'bjt', 'diff_mirror'} <= set(route['signals'])
    assert 'mos' not in route['signals']
    assert 'freq-01-impedance' in route['card_ids']
    assert extract_problem_signals(meta, sections) == set(route['signals'])


def test_problem_route_falls_back_to_mos_and_bjt_and_lists_reasons():
    route = route_problem_style(REPO_ROOT, {'id': 'X', 'kind': '기출'}, [('구할 것', '- 이득을 설명하라.')])
    assert {'always', 'circuit', 'svg', 'mos', 'bjt'} <= set(route['signals'])
    assert route['auto_not_applicable'] == {
        'UNIT-01': '수치·단위 대입이나 반올림이 없는 순수 정성·기호 문항',
        'CALC-02': '수치·단위 대입이나 반올림이 없는 순수 정성·기호 문항',
        'FREQ-01': '커패시터·주파수 응답 성분이 없는 저주파·DC 문항',
        'FREQ-02': '커패시터·주파수 응답 성분이 없는 저주파·DC 문항',
    }
    assert not set(route['active_rule_ids']) & set(route['auto_not_applicable'])
    reviewer = compile_problem_brief(REPO_ROOT, route, role='reviewer', problem_label='p3 (X)')
    assert 'reviewer' in reviewer and 'p3 (X)' in reviewer
    assert '수치·단위 대입이나 반올림이 없는 순수 정성·기호 문항' in reviewer
    assert '#### unit-01:' not in reviewer and '#### circuit-01-bjt-rp-block:' in reviewer


def test_pack_reviewer_brief_unions_cards_once_with_per_problem_table():
    dc = route_problem_style(REPO_ROOT, {'id': 'P9.14', 'kind': '장말문제', 'section': '9.1.1'},
                             [('조건', '- $I_D = 0.5\\ \\text{mA}$'), ('회로', '```spice\nM1 a b 0 0 nmos\n```')])
    ac = route_problem_style(REPO_ROOT, {'id': 'E11.01', 'kind': '예제', 'section': '11.2 Miller'},
                             [('구할 것', '- 극점을 구하라.')])
    brief = compile_pack_reviewer_brief(REPO_ROOT, {'p1': dc, 'p2': ac})
    assert brief.count('# 전자회로2 개인 풀이 방식') == 1
    assert brief.count('#### freq-01-impedance:') == 1
    assert brief.count('#### circuit-02-svg-port:') == 1
    assert '| p1 |' in brief and '| p2 |' in brief
    assert '커패시터·주파수 응답 성분이 없는 저주파·DC 문항' in brief
    rule_lines = [line for line in brief.splitlines() if line.startswith('### ')]
    assert len(rule_lines) == len(set(rule_lines))


def test_surface_brief_note_cli_and_single_file_fallback(tmp_path):
    note = compile_surface_brief(REPO_ROOT, 'note')
    assert note.startswith('> **note 표면 브리프**') and '# 전자회로2 개인 풀이 방식' in note
    assert '#### unit-01:' in note and '#### freq-02-cap-table:' in note

    out = tmp_path / 'brief' / 'svg.md'
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / 'workbook' / 'learning_style.py'), 'compile-surface',
         '--repo', str(REPO_ROOT), '--surface', 'svg', '--out', str(out)],
        capture_output=True, text=True, encoding='utf-8')
    assert result.returncode == 0, result.stderr
    assert out.read_bytes() == compile_surface_brief(REPO_ROOT, 'svg').encode('utf-8')

    legacy = write_profile(tmp_path / 'legacy', ['UNIT-01'])
    assert compile_surface_brief(legacy, 'svg') == (legacy / STYLE_PATH).read_text(encoding='utf-8')


def test_numeric_ignores_figure_numbers_and_subpart_labels_but_sees_figure_values():
    meta = {'id': 'P9.48', 'kind': '장말문제', 'section': '9.2 Current mirrors'}
    base = [
        ('원문', 'Compute the error in $I_{copy}$ for the circuits illustrated in Fig. 9.70.'),
        ('조건', '- 회로: Fig 9.70 (a), (b) — 그림 9.26과 같은 거울, 식 (9.23) 참고'),
        ('구할 것', '- (1) $I_{copy}$ 오차\n- (2) 그 이유'),
    ]
    assert 'numeric' not in extract_problem_signals(meta, base + [
        ('회로 — Fig 9.70', '```spice\nQ1 out b 0 npn\n```\n- 표시: 수치·면적 라벨 없음')])
    assert 'numeric' in extract_problem_signals(meta, base + [
        ('회로 — Fig 9.70', '```spice\nQ1 out b 0 npn\n```\n- 표시: 수치·면적 라벨 "5A_E" (Q1 옆)')])
    assert 'numeric' in extract_problem_signals(meta, base + [
        ('회로 — Fig 9.70', '```spice\nRC VCC out 2k\nQ1 out b 0 npn\n```')])
    assert 'numeric' in extract_problem_signals(meta, [('조건', '- 회로: Fig 9.70, 전류 0.5 mA')])


def test_exam_figure_labels_are_not_device_references():
    meta = {'id': '2021-1_기말-Q5', 'kind': '기출', 'textbook_chapters': [15],
            'selection': {'evidence_sections': ['회로 — Fig Q5', '회로 — Fig M1'], 'topics': ['능동 필터']}}
    sections = [
        ('조건', '- 회로: Fig Q5, 그림 M1과 같은 연산증폭기 필터'),
        ('구할 것', '- 전달 함수'),
        ('회로 — Fig Q5', '```spice\nR4 Vin n2 {R_4}\nX1 n2 n1 Vout opamp\nC1 n3 X {C_1}\n```\n'
                         '- 표시: 수치·면적 라벨 없음\n\n![Q5](figures/fig-Q5.png)\n![M1](figures/fig-M1.png)'),
    ]
    signals = extract_problem_signals(meta, sections)
    assert {'mos', 'bjt'} <= signals
    genuine = extract_problem_signals(meta, sections[:2] + [('회로 — Fig Q5', '- $Q_1$의 베이스\n![Q5](fig-Q5.png)')])
    assert 'bjt' in genuine and 'mos' not in genuine


E12_09_LIKE_SECTIONS = [
    ('원문', '전류 이득이 단위 크기인 그림 12.19(d)의 토폴로지는 전선보다 좋아 보이지 않는다. 이 회로의 장점은 무엇인가?'),
    ('조건', '- 회로: Fig 12.19(d) (공통 게이트 $M_1$, 입력 전류원 $I_{in}$)\n- 소자 값은 주어지지 않음'),
    ('구할 것', '- 전선 대신 CG 단을 쓰는 장점'),
    ('회로 — Fig 12.19(d)', '```spice\nM1   out  Vb  n1  nmos\nIIN  0    n1\n```\n- 표시: 수치·면적 라벨 없음'),
]


def test_router_scans_answer_section_for_capacitor_and_bandwidth():
    # E12.09: 원문·조건에는 커패시터가 없고 답 (검증용)에만 기생 C_p·−3 dB 대역폭·g_m/C_p 극점이 있다.
    meta = {'id': 'E12.09', 'kind': '예제', 'number': '12.9', 'section': '12.3.2 증폭기 형태의 예'}
    assert not {'freq', 'numeric'} & extract_problem_signals(meta, E12_09_LIKE_SECTIONS)
    answer_prose = ('답 (검증용)', '- 입력 전류원이 큰 기생 커패시턴스 $C_p$를 가지면 −3 dB 대역폭이 겨우 '
                    '$(R_D C_p)^{-1}$이다. CG 단을 쓰면 입력 극점이 $g_m/C_p$로 옮겨짐')
    route = route_problem_style(REPO_ROOT, meta, E12_09_LIKE_SECTIONS + [answer_prose])
    assert 'freq' in route['signals']
    assert 'FREQ-01' not in route['auto_not_applicable']
    assert 'FREQ-02' not in route['auto_not_applicable']

    # 정답 회로 SPICE의 커패시터 줄만으로도 freq가 켜진다.
    answer_spice = ('답 (검증용)', '- 입력 임피던스가 낮다.\n\n### 정답 회로 — Fig 12.20(a)\n'
                    '```spice\nIIN  0     Vout\nCP   Vout  0    {C_P}\nRD   Vout  0    {R_D}\n```\n'
                    '- 배치: 접속점 (세 갈래 이상, 2곳) / 수치·면적 라벨 없음')
    signals = extract_problem_signals(meta, E12_09_LIKE_SECTIONS + [answer_spice])
    assert 'freq' in signals
    # 정답 회로의 배치 설명(2곳)은 회로 절처럼 수치로 보지 않는다.
    assert 'numeric' not in signals


def test_router_scans_answer_section_for_numeric_values():
    meta = {'id': 'E9.04', 'kind': '예제', 'section': '9.1 Cascode'}
    base = [('조건', '- 트랜지스터 $M_1$이 포화 영역에 있다.'), ('구할 것', '- 출력 저항의 기호식')]
    assert 'numeric' not in extract_problem_signals(meta, base)
    assert 'numeric' in extract_problem_signals(meta, base + [('답 (검증용)', '- $R_{out} \\approx 50\\ \\text{k}\\Omega$')])
    assert 'numeric' in extract_problem_signals(meta, base + [
        ('답 (검증용)', '### 정답 회로 — Fig 9.1\n```spice\nRD VDD out 2k\nM1 out g 0 0 nmos\n```')])


def test_router_turns_freq_on_for_real_e12_09():
    from problem import load_problem
    problem = load_problem(REPO_ROOT / '교과서/마이크로전자회로/ch12/예제/E12.09.md')
    route = route_problem_style(REPO_ROOT, problem.meta, problem.sections)
    assert 'freq' in route['signals']
    assert not {'FREQ-01', 'FREQ-02'} & set(route['auto_not_applicable'])


def test_answer_section_only_turns_signals_on():
    # 문제 쪽에 소자 단서가 없어 mos·bjt를 둘 다 켠 문항에서 답이 BJT만 말해도 mos를 끄지 않는다.
    meta = {'id': 'E15.11', 'kind': '예제', 'section': '15.3 Sallen-Key'}
    base = [('구할 것', '- 이득을 설명하라.')]
    before = extract_problem_signals(meta, base)
    assert {'mos', 'bjt'} <= before
    after = extract_problem_signals(meta, base + [('답 (검증용)', '- $Q_1$의 $\\beta$가 크면 이득은 $R_C/R_E$이다.')])
    assert before <= after
    after_mos = extract_problem_signals(meta, base + [('답 (검증용)', '```spice\nM1 out g 0 0 nmos\n```')])
    assert before <= after_mos


COMPILED = '.claude/skills/ec2-review-pack/references/solution-style.md'
CARD = '.claude/skills/ec2-review-pack/references/solution-style/cards/unit-01.md'


def test_compiled_header_embeds_sha256_of_body(tmp_path):
    repo = write_registry_repo(tmp_path)
    text = build_style_markdown(repo)
    header, body = text.split('\n', 1)
    assert header.startswith('<!-- AUTO-GENERATED FROM ' + REGISTRY_PATH + ' — DO NOT EDIT DIRECTLY — sha256:')
    assert header.endswith(' -->')
    assert header.split('sha256:', 1)[1].removesuffix(' -->') == hashlib.sha256(body.encode('utf-8')).hexdigest()
    assert build_style_markdown(repo) == text


def test_build_refuses_to_overwrite_hand_edited_compiled_style_unless_forced(tmp_path):
    repo = write_registry_repo(tmp_path)
    out = write_compiled_style(repo)
    edited = out.read_text(encoding='utf-8').replace('V·mA·kΩ·mS', 'V·mA·kΩ·mS·μA')
    out.write_text(edited, encoding='utf-8', newline='\n')

    with pytest.raises(LearningStyleError, match='직접 고쳤') as excinfo:
        read_style(repo)
    assert '동기화 불일치' in str(excinfo.value)
    assert any('직접 고쳤' in e and '동기화 불일치' in e for e in lint_style(repo))
    with pytest.raises(LearningStyleError, match='--force'):
        write_compiled_style(repo)
    assert out.read_text(encoding='utf-8') == edited

    write_compiled_style(repo, force=True)
    assert out.read_bytes() == build_style_markdown(repo).encode('utf-8')
    assert read_style(repo)['rule_ids'] == ['UNIT-01']


def test_card_edit_reports_build_needed_and_build_succeeds(tmp_path):
    repo = write_registry_repo(tmp_path)
    write_compiled_style(repo)
    card = repo / CARD
    card.write_text(card.read_text(encoding='utf-8').replace('공학 단위', '공학 단위 개정'), encoding='utf-8', newline='\n')
    with pytest.raises(LearningStyleError, match='build 필요') as excinfo:
        read_style(repo)
    assert '직접 고쳤' not in str(excinfo.value)
    assert any('build 필요' in e for e in lint_style(repo))
    write_compiled_style(repo)
    assert '공학 단위 개정' in (repo / COMPILED).read_text(encoding='utf-8')
    assert lint_style(repo) == []


def test_build_treats_missing_hash_header_as_hand_edit(tmp_path):
    repo = write_registry_repo(tmp_path)
    out = repo / COMPILED
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text('# 손으로 쓴 명세\n\n### UNIT-01: 단위\n', encoding='utf-8', newline='\n')
    with pytest.raises(LearningStyleError, match='직접 고쳤'):
        write_compiled_style(repo)


def test_build_accepts_crlf_checkout_of_unedited_compiled_style(tmp_path):
    repo = write_registry_repo(tmp_path)
    out = write_compiled_style(repo)
    out.write_bytes(out.read_bytes().replace(b'\n', b'\r\n'))
    with pytest.raises(LearningStyleError, match='build 필요'):
        read_style(repo)
    write_compiled_style(repo)
    assert b'\r\n' not in out.read_bytes()


def test_cli_build_force_flag(tmp_path):
    repo = write_registry_repo(tmp_path)
    script = Path(__file__).resolve().parents[1] / 'learning_style.py'
    command = [sys.executable, str(script), 'build', '--repo', str(repo)]
    assert subprocess.run(command, capture_output=True, text=True, encoding='utf-8').returncode == 0
    out = repo / COMPILED
    out.write_text(out.read_text(encoding='utf-8') + '손으로 덧붙인 규칙\n', encoding='utf-8', newline='\n')
    refused = subprocess.run(command, capture_output=True, text=True, encoding='utf-8')
    assert refused.returncode == 1 and '--force' in refused.stderr and 'Traceback' not in refused.stderr
    assert '손으로 덧붙인 규칙' in out.read_text(encoding='utf-8')
    forced = subprocess.run(command + ['--force'], capture_output=True, text=True, encoding='utf-8')
    assert forced.returncode == 0, forced.stderr
    assert '손으로 덧붙인 규칙' not in out.read_text(encoding='utf-8')


REG = REGISTRY_PATH


def _edit_registry(repo, mutate):
    path = repo / REG
    data = json.loads(path.read_text(encoding='utf-8'))
    mutate(data)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


@pytest.mark.parametrize('mutate, needle', [
    (lambda d: d['rules'][0].pop('auto_na_signal'), 'auto_na_signal'),
    (lambda d: d.update(extra=1), '모르는 키'),
    (lambda d: d['rules'][0].update(note='x'), '모르는 키'),
    (lambda d: d['rules'][0]['cards'][0].update(weight=1), '모르는 키'),
    (lambda d: d.update(version_date='2026-02-30'), 'version_date'),
    (lambda d: d.update(max_card_lines=35.0), 'max_card_lines'),
    (lambda d: d.update(max_card_lines=True), 'max_card_lines'),
])
def test_registry_schema_is_strict(tmp_path, mutate, needle):
    repo = write_registry_repo(tmp_path)
    write_compiled_style(repo)
    _edit_registry(repo, mutate)
    assert any(needle in e for e in lint_style(repo))


@pytest.mark.parametrize('mutate', [
    lambda d: d['rules'][0]['cards'][0].update(file=['cards/x.md']),
    lambda d: d.update(preamble={}),
])
def test_lint_reports_wrong_typed_paths_instead_of_crashing(tmp_path, mutate):
    repo = write_registry_repo(tmp_path)
    write_compiled_style(repo)
    _edit_registry(repo, mutate)
    assert lint_style(repo)  # schema errors, not TypeError: unhashable


def test_lint_rejects_orphan_card_file(tmp_path):
    repo = write_registry_repo(tmp_path)
    write_compiled_style(repo)
    (repo / CARD).with_name('ghost-01.md').write_text('#### ghost-01: x\n', encoding='utf-8', newline='\n')
    assert any('ghost-01.md' in e and '레지스트리에 없는' in e for e in lint_style(repo))


def test_lint_requires_base_signal_card_for_always_on_rule(tmp_path):
    repo = write_registry_repo(tmp_path)
    write_compiled_style(repo)
    _edit_registry(repo, lambda d: d['rules'][0].update(auto_na_signal=None))  # only card has ['numeric']
    assert any('UNIT-01' in e and 'base 신호' in e for e in lint_style(repo))


def test_lint_reports_byte_drift_symlink_missing_and_unreadable(tmp_path, monkeypatch):
    repo = write_registry_repo(tmp_path)
    out = write_compiled_style(repo)
    assert lint_style(repo) == []
    out.write_bytes(out.read_bytes() + b'x')
    assert any('직접 고쳤' in e for e in lint_style(repo))
    out.unlink()
    assert any('컴파일된 명세 없음' in e for e in lint_style(repo))
    target = tmp_path / 'elsewhere.md'
    target.write_text(build_style_markdown(repo), encoding='utf-8', newline='\n')
    out.symlink_to(target)
    assert any('심볼릭 링크' in e for e in lint_style(repo))
    out.unlink()
    out.write_text(build_style_markdown(repo), encoding='utf-8', newline='\n')
    real_read_bytes = Path.read_bytes

    def failing_read_bytes(self):  # the container runs as root, so chmod 000 would not block reads
        if self == out:
            raise PermissionError('denied')
        return real_read_bytes(self)
    monkeypatch.setattr(Path, 'read_bytes', failing_read_bytes)
    errors = lint_style(repo)  # must not raise OSError
    assert any('읽을 수 없' in e for e in errors)


def test_lint_reports_malformed_registry_json(tmp_path):
    repo = write_registry_repo(tmp_path)
    (repo / REG).write_text('{not json', encoding='utf-8', newline='\n')
    errors = lint_style(repo)
    assert len(errors) == 1 and '규칙 레지스트리를 읽을 수 없어요' in errors[0]


@pytest.mark.parametrize('command', ['lint', 'build'])
def test_cli_lint_and_build_exit_codes(tmp_path, command):
    repo = write_registry_repo(tmp_path)
    script = Path(__file__).resolve().parents[1] / 'learning_style.py'

    def run():
        return subprocess.run([sys.executable, str(script), command, '--repo', str(repo)],
                              capture_output=True, text=True, encoding='utf-8')
    if command == 'lint':
        write_compiled_style(repo)
    assert run().returncode == 0
    (repo / REG).write_text('{not json', encoding='utf-8', newline='\n')
    failed = run()
    assert failed.returncode == 1 and 'Traceback' not in failed.stderr


def test_build_refusal_mentions_merge_conflict_resolution(tmp_path):
    repo = write_registry_repo(tmp_path)
    out = write_compiled_style(repo)
    out.write_text(out.read_text(encoding='utf-8') + '병합 잔재\n', encoding='utf-8', newline='\n')
    with pytest.raises(LearningStyleError, match='병합 충돌') as excinfo:
        write_compiled_style(repo)
    assert '--force' in str(excinfo.value)


def test_write_compiled_style_builds_once(tmp_path, monkeypatch):
    import learning_style
    repo = write_registry_repo(tmp_path)
    calls = []
    real = learning_style.build_style_markdown
    monkeypatch.setattr(learning_style, 'build_style_markdown', lambda r: calls.append(r) or real(r))
    write_compiled_style(repo)
    assert len(calls) == 1


import learning_style  # noqa: E402
from problem import load_problem  # noqa: E402

# 라우터 정규식을 좁히기 전 코드로 뽑은 신호(미탐 0 회귀 기준, 2026-12-01).
P15_SIGNALS = {
    'P15.25': ['always', 'bjt', 'circuit', 'freq', 'mos', 'numeric', 'svg'],
    'P15.26': ['always', 'bjt', 'circuit', 'freq', 'mos', 'numeric', 'svg'],
    'P15.27': ['always', 'bjt', 'circuit', 'freq', 'mos', 'numeric', 'svg'],
}


def _signals(**sections):
    meta = {'id': 'P9.99', 'section': '9.1'}
    return extract_problem_signals(meta, list(sections.items()))


def test_markdown_link_in_math_is_kept_but_path_links_are_stripped():
    # 경로·URL 링크 텍스트만 남기고 대상은 지운다. 수식 [..](..)는 건드리지 않는다.
    assert learning_style._strip_figure_markup('[그림](figs/Q5.png)') == '그림'
    kept = learning_style._strip_figure_markup(r'$[g_m](r_o\parallel R_D)$')
    assert kept == r'$[g_m](r_o\parallel R_D)$'
    assert learning_style._strip_figure_markup('[보기](https://x.y/M1)') == '보기'


@pytest.mark.parametrize('math, signal', [
    (r'$[g_m](R_D/2)\,M_1$', 'mos'),
    (r'$$[A](Q_1/2)$$', 'bjt'),
    (r'$[x](M_1.png)$', 'mos'),
])
def test_link_shaped_math_with_slash_or_extension_keeps_its_cues(math, signal):
    assert learning_style._strip_figure_markup(math) == math
    assert signal in _signals(**{'원문': f'출력은 {math} 이다.'})


def test_figure_markup_outside_math_is_still_stripped_next_to_math():
    text = r'[그림](figs/M1.png) 참고, $V_{GS}$ 와 그림 9.3'
    assert learning_style._strip_figure_markup(text) == r'그림 참고, $V_{GS}$ 와 '


def test_figure_file_does_not_swallow_attached_device_label():
    assert 'mos' in _signals(**{'원문': 'M1:fig-a.png 를 보라'})
    stripped = learning_style._strip_figure_markup('M1:fig-a.png')
    assert 'M1' in stripped and 'png' not in stripped


def test_device_labels_inside_subscripts_and_controlled_sources():
    assert 'mos' in _signals(**{'원문': r'$g_{mM_1}$ 을 구하라'})
    assert 'bjt' in _signals(**{'원문': r'$g_{mQ_2}$ 을 구하라'})
    hits = learning_style._surface_hits({'numeric': [], 'prose': [], 'circuit': [],
                                         'spice': ['E1 out 0 in 0 10', 'F1 a b Vsense 5']})
    assert 'numeric' in hits


def test_equation_reference_needs_left_boundary():
    assert 'numeric' in _signals(**{'조건': '방정식 2개를 세운다'})
    assert 'numeric' not in _signals(**{'조건': '식 (9.23)을 이용하라'})


def test_p15_25_to_27_signals_unchanged():
    for pid, expected in P15_SIGNALS.items():
        path = next(REPO_ROOT.glob(f'교과서/**/{pid}.md'))
        problem = load_problem(path)
        assert sorted(extract_problem_signals(problem.meta, problem.sections)) == expected
