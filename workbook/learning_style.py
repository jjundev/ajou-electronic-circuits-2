"""개인 풀이 명세의 바이트 스냅샷과 적용 감사 형식을 검사한다.

이 검사는 집합·형식·해시만 확인한다. evidence의 의미 검토와 실제 검산은
작성자와 리뷰어가 수행하며, 이 모듈이 검토 기록을 만들어 주지는 않는다.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Literal, TypedDict


PERSONALIZED_REVIEW_POLICY = 'problem-explain-2026-10-21-learning-style'
STYLE_PATH = '.claude/skills/ec2-review-pack/references/solution-style.md'
STYLE_DIR = '.claude/skills/ec2-review-pack/references/solution-style'
REGISTRY_PATH = '.claude/skills/ec2-review-pack/references/solution-style/registry.json'
RULE_HEADING = re.compile(r'^### ([A-Z][A-Z0-9]*-[0-9]{2})(?=[ \t:]|$)')
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')

SCHEMA_VERSION = 2
MAX_CARD_LINES = 35
RULE_ID = re.compile(r'^[A-Z][A-Z0-9]*-[0-9]{2}$')
CARD_ID = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
VERSION_DATE = re.compile(r'^[0-9]{4}-[0-9]{2}-[0-9]{2}$')
REGISTRY_KEYS = frozenset({'schema_version', 'version_date', 'max_card_lines', 'preamble', 'rules'})
RULE_KEYS = frozenset({'id', 'title', 'auto_na_signal', 'cards'})
CARD_KEYS = frozenset({'card_id', 'file', 'surfaces', 'signals', 'history_refs'})
VALID_SURFACES = frozenset({'explain', 'note', 'pdf', 'svg'})
VALID_SIGNALS = frozenset({'always', 'circuit', 'numeric', 'mos', 'bjt', 'diff_mirror', 'feedback', 'freq', 'svg'})
AUTO_NA_SIGNALS = (None, 'numeric', 'freq')
REQUIRED_CARD_SLOTS = ('- **조건:**', '- **규칙:**', '- **패턴:**', '- **검수:**')
FORBIDDEN_CARD_MARKERS = ('- **관찰:**', '- **확신도:**', '## 변경 이력', '## 내부 리뷰어 부록')
CARD_TOP_HEADING = re.compile(r'^ {0,3}#{1,3}(?:[ \t]|$)')
# 첫 줄에 나머지 본문의 sha256을 적어, 본문을 손으로 고쳤는지(해시 불일치) 카드가 바뀌었는지 구별한다.
COMPILED_HEADER_PREFIX = f'<!-- AUTO-GENERATED FROM {REGISTRY_PATH} — DO NOT EDIT DIRECTLY — sha256:'
COMPILED_HEADER = re.compile(re.escape(COMPILED_HEADER_PREFIX) + r'([0-9a-f]{64}) -->')
SYNC_ERROR = '규칙 카드와 solution-style.md 동기화 불일치: build 필요'
EDITED_ERROR = ('solution-style.md를 직접 고쳤거나 병합 충돌을 해결했어요(머리말 해시 불일치, 규칙 카드와 동기화 불일치): '
                '바뀐 문장은 카드로 옮긴 뒤 build, 카드 쪽 병합·이전이 끝났다면 build --force')

# 문항 라우터: 표면 기호만 보고, 애매하면 켠다(미탐 0 우선). 끄는 규칙은 auto_na_signal이 있는 것뿐이다.
AUTO_NA_REASONS = {
    'numeric': '수치·단위 대입이나 반올림이 없는 순수 정성·기호 문항',
    'freq': '커패시터·주파수 응답 성분이 없는 저주파·DC 문항',
}
PROBLEM_BASE_SIGNALS = ('always', 'circuit', 'svg')
NUMERIC_SECTIONS = ('원문', '조건', '구할 것')
PROSE_SECTIONS = NUMERIC_SECTIONS + ('상속·참조',)
CIRCUIT_SECTION = re.compile(r'^회로(?=$|[\s—–(-])')
# 답 (검증용)도 수치·문장으로 훑는다(기생 C·대역폭이 답에만 나오는 문항). 안의 ### 정답 회로 소절은 회로 절처럼 다룬다.
ANSWER_SECTION = re.compile(r'^답(?=$|[\s(])')
ANSWER_SUBSECTION = re.compile(r'^ {0,3}###[ \t]+(.*?)[ \t#]*$')
ANSWER_CIRCUIT = re.compile(r'^(?:정답[ \t]*)?회로(?=$|[\s—–(-])')
SECTION_CHAPTER = re.compile(r'^\s*(\d+)\.')
ID_CHAPTER = re.compile(r'^[A-Z]+(\d+)\.')
DIFF_MIRROR_SECTION = re.compile(r'^\s*9\.[2-5](?!\d)')
# 첨자·위첨자·식별자 꼬리 숫자($M_1$, $r_{o1}$, $V^2$, M1)는 수치가 아니다.
# workbook/problem.py의 _states_value/NUMBER_IN_MATH_RE와 같은 일(식 안 실제 수치 판정)을 한다.
# 한쪽을 바꾸면 다른 쪽도 검토한다.
NUMERIC_STRIP = re.compile(r'_\{[^{}]*\}|_[A-Za-z0-9]+|\^\{[^{}]*\}|\^[A-Za-z0-9]+|[A-Za-z]\d+')
NUMERIC_VALUE = re.compile(r'=|%|\\approx|≈|(?<![A-Za-z\\])\d')
# 그림·식 번호(Fig 9.8, 그림 10.2(a), 식 (9.23))와 줄머리 소문항 번호 "- (1)"도 수치가 아니다.
NUMERIC_REFERENCE = re.compile(
    r'(?:\bFig(?:ure)?s?\.?|그림|\bEq(?:uation)?s?\.?|(?<![가-힣A-Za-z])식)[ \t]*\(?\d+(?:\.\d+)*[a-z]?\)?(?:[ \t]*\([a-z]\))?'
    r'|(?m:^[ \t]*(?:[-*][ \t]*)?\(\d+\))')
# 그림에만 인쇄된 값: 회로 절의 "수치·면적 라벨 …"(없음 제외)이나 SPICE 소자 값 리터럴(R1 a b 1k)
CIRCUIT_VALUE_LABEL = re.compile(r'수치·면적 라벨(?![ \t]*없음)')
# 종속 전원: E·G는 노드 4개 뒤, F·H는 노드 2개+감지 전원 뒤에 이득 값이 온다.
SPICE_VALUE = re.compile(
    r'(?im)^[ \t]*(?:[RCLVI]\S*(?:[ \t]+\S+){2}[ \t]+(?:(?:dc|ac)[ \t]+)?'
    r'|[EG]\S*(?:[ \t]+\S+){4}[ \t]+|[FH]\S*(?:[ \t]+\S+){3}[ \t]+)[-+]?\.?\d')
# 소자 탐지 전에 지우는 그림 표지: 이미지·링크 대상·그림 파일명, "Fig Q5"·"그림 M1"류 그림 번호
# (기출 그림 id "Q5"를 BJT Q5로, fig-M1.png를 MOS M1로 오인하지 않게)
MARKDOWN_IMAGE = re.compile(r'!\[[^\]\n]*\]\([^)\n]*\)')
# 링크는 대상이 URL·경로(/ 포함)·파일 확장자일 때만 지운다: 수식 $[g_m](r_o\parallel R_D)$는 남긴다.
MARKDOWN_LINK = re.compile(
    r'\[([^\]\n]*)\]\((?:[a-z]+://[^)\s]*'
    r'|[^)\s\\{}$]*(?:/|\.(?:md|html?|png|jpe?g|gif|svg|pdf))[^)\s\\{}$]*)\)')
# 수식 구간($$…$$, $…$)은 그림 표기 제거에서 뺀다. 짝이 어긋나면 덜 지울 뿐이라 오탐 쪽이다.
MATH_SPAN = re.compile(r'(\$\$.*?\$\$|\$[^$\n]*\$)', re.DOTALL)
# 파일명 앞부분에서 :·괄호·따옴표를 빼 "M1:fig-a.png"의 M1을 함께 지우지 않는다.
FIGURE_FILE = re.compile(r'[\w./-]+\.(?:png|jpe?g|gif|svg|pdf)\b', re.IGNORECASE)
FIGURE_LABEL = re.compile(r'(?:\bFig(?:ure)?s?\.?|그림)[ \t]*[A-Za-z]*\d+(?:\.\d+)*')
# selection 안의 검토 메타데이터(절 이름 목록·검토 상태·해시)는 문항 내용이 아니다.
# classification_note의 다른 문항 참조(Q4 등)는 bjt를 켤 수 있다. 미탐 0 우선 원칙상 허용한 오탐이다.
SELECTION_METADATA_KEYS = frozenset({'evidence_sections', 'review_status', 'reviewed_content_sha256'})
MOS_SPICE = re.compile(r'(?im)^\s*M\S+|\b(?:nmos|pmos)\b')
BJT_SPICE = re.compile(r'(?im)^\s*Q\S+|\b(?:npn|pnp)\b')
FREQ_SPICE = re.compile(r'(?im)^\s*C\S+')
MOS_TEXT = re.compile(r'MOS|NMOS|PMOS|V_\{?(?:GS|TH|ov|DS)|W/L|\\mu_[np]|(?<![A-Z])M_?\{?\d|(?i:\b[np]?mos(?:fet)?\b)')
BJT_TEXT = re.compile(r'BJT|바이폴라|\\beta|V_\{?(?:BE|CB|CE|A)|r_\\pi|(?<![A-Z])Q_?\{?\d|(?i:\bbjt\b|bipolar|\bnpn\b|\bpnp\b)')
DIFF_MIRROR_TEXT = re.compile(
    r'CMRR|V_\{?(?:CM|id|od)|I_\{?(?:SS|EE|REF|copy)|(?i:차동|differential|거울|mirror)')
FEEDBACK_TEXT = re.compile(r'A_\{?\\mathrm\{?(?:open|closed)|R_F|(?i:귀환|feedback|loop|루프|레이저)')
FREQ_TEXT = re.compile(
    r'C_\{?(?:\\pi|\\mu|GS|GD|DB|SB|CS|gs|gd|db|sb|in|out|L|F|M|[0-9])|\\omega|\\tau|H\(s\)|Z\(s\)'
    r'|Z_\{?(?:out|in)\}?\(s\)'
    r'|(?i:커패시|용량|주파수|극점|영점|pole|zero|bode|필터|filter|capacit|miller|밀러|frequen|대역폭|bandwidth|시정수)')
BRIEF_ROLES = {
    'author': '아래 카드를 이 문항 해설에 적용한다. 자동 비적용 규칙의 카드는 싣지 않았다.',
    'reviewer': '활성 규칙마다 적용 위치나 not_applicable 이유를 직접 확인해 기록한다. '
                '자동 비적용은 [auto-router] 선채움이며 status는 리뷰어가 정한다.',
}
SURFACE_BRIEFS = {
    'note': '정리노트 작성·검토용: note 표면 카드 전부.',
    'svg': '회로 SVG 작성·검수용: svg 표면 카드만.',
}


class StyleSnapshot(TypedDict):
    path: str
    sha256: str
    rule_ids: list[str]


class RuleAudit(TypedDict):
    disposition: Literal['applied', 'not_applicable']
    evidence: str


class ItemAudit(TypedDict):
    status: Literal['pass', 'not_run', 'fail']
    reviewer: str
    rules: dict[str, RuleAudit]


class StyleAudit(TypedDict):
    learning_style: StyleSnapshot
    items: dict[str, ItemAudit]


class StyleCard(TypedDict):
    card_id: str
    file: str
    surfaces: list[str]
    signals: list[str]
    history_refs: list[str]


class StyleRule(TypedDict):
    id: str
    title: str
    auto_na_signal: Literal['numeric', 'freq'] | None
    cards: list[StyleCard]


class StyleRegistry(TypedDict):
    schema_version: int
    version_date: str
    max_card_lines: int
    preamble: str
    rules: list[StyleRule]


class ProblemStyleRoute(TypedDict):
    signals: list[str]
    card_ids: list[str]
    active_rule_ids: list[str]
    auto_not_applicable: dict[str, str]


class LearningStyleError(ValueError):
    pass


def _scan_fences(source: str) -> tuple[list[tuple[str, str | None]], bool]:
    """각 줄을 (줄, 펜스 안이면 정보 문자열·밖이면 None)으로 나누고 펜스가 열린 채 끝났는지 돌려준다.

    펜스 표지 줄 자체는 결과에 넣지 않는다.
    """
    lines: list[tuple[str, str | None]] = []
    fence_char = ''
    fence_length = 0
    info = ''
    for line in source.splitlines():
        fence = FENCE.match(line)
        if fence:
            marker, trailing = fence.groups()
            if not fence_char:
                fence_char, fence_length, info = marker[0], len(marker), trailing.strip()
            elif marker[0] == fence_char and len(marker) >= fence_length and not trailing.strip():
                fence_char = ''
            continue
        lines.append((line, info if fence_char else None))
    return lines, bool(fence_char)


def _unfenced_lines(source: str) -> tuple[list[str], bool]:
    """코드 펜스 밖의 줄과, 펜스가 열린 채 끝났는지를 돌려준다."""
    lines, unclosed = _scan_fences(source)
    return [line for line, info in lines if info is None], unclosed


def _rule_ids(source: str) -> list[str]:
    rule_ids: list[str] = []
    for line in _unfenced_lines(source)[0]:
        match = RULE_HEADING.match(line)
        if match:
            rule_id = match.group(1)
            if rule_id in rule_ids:
                raise LearningStyleError(f'개인 명세 규칙 ID 중복: {rule_id}')
            rule_ids.append(rule_id)
    return rule_ids


def read_style(repo: Path) -> StyleSnapshot:
    """명세 원본 바이트를 해시하고 코드 블록 밖의 규칙 제목을 순서대로 읽는다.

    레지스트리가 있으면 카드에서 다시 컴파일한 바이트와 같아야 한다.
    """
    try:
        data = (Path(repo) / STYLE_PATH).read_bytes()
        source = data.decode('utf-8')
    except (OSError, UnicodeError) as exc:
        raise LearningStyleError(f'개인 명세를 읽을 수 없어요: {STYLE_PATH}: {exc}') from exc
    if has_registry(repo) and data != build_style_markdown(repo).encode('utf-8'):
        raise LearningStyleError(_drift_error(data))

    rule_ids = _rule_ids(source)
    if not rule_ids:
        raise LearningStyleError('개인 명세 규칙 제목이 없어요: ### UNIT-01 형식 필요')
    return {'path': STYLE_PATH, 'sha256': hashlib.sha256(data).hexdigest(), 'rule_ids': rule_ids}


def has_registry(repo: Path) -> bool:
    """규칙 카드 레지스트리가 있으면 solution-style.md는 컴파일 산출물이다."""
    return (Path(repo) / REGISTRY_PATH).is_file()


def _safe_relpath(value: object) -> bool:
    """저장소 밖으로 나가지 않는 POSIX 상대 경로인지 글자만으로 확인한다."""
    if not isinstance(value, str) or not value or '\\' in value or ':' in value or value.startswith('/'):
        return False
    return all(part not in ('', '.', '..') for part in value.split('/'))


def _string_list(value: object) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def _parse_registry(repo: Path) -> object:
    try:
        return json.loads((Path(repo) / REGISTRY_PATH).read_text(encoding='utf-8'))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise LearningStyleError(f'규칙 레지스트리를 읽을 수 없어요: {REGISTRY_PATH}: {exc}') from exc


def _registry_errors(registry: object) -> list[str]:
    """파일을 열지 않고 레지스트리 JSON의 스키마만 검사한다."""
    if not isinstance(registry, dict):
        return ['registry.json 최상위는 객체여야 해요']
    errors: list[str] = []
    _unknown_keys(errors, 'registry.json', registry, REGISTRY_KEYS)
    if registry.get('schema_version') != SCHEMA_VERSION:
        errors.append(f'schema_version은 {SCHEMA_VERSION}이어야 해요: {registry.get("schema_version")!r}')
    if not _valid_date(registry.get('version_date')):
        errors.append('version_date는 YYYY-MM-DD 문자열이어야 해요')
    max_lines = registry.get('max_card_lines')
    if type(max_lines) is not int or max_lines != MAX_CARD_LINES:
        errors.append(f'max_card_lines는 {MAX_CARD_LINES}이어야 해요: {registry.get("max_card_lines")!r}')
    preamble = registry.get('preamble')
    if not _safe_relpath(preamble) or not preamble.endswith('.md'):
        errors.append(f'preamble은 레지스트리 폴더 안 .md 상대 경로여야 해요: {preamble!r}')
    rules = registry.get('rules')
    if not isinstance(rules, list) or not rules:
        return errors + ['rules는 비어 있지 않은 배열이어야 해요']
    rule_ids: set[str] = set()
    card_ids: set[str] = set()
    for index, rule in enumerate(rules):
        if not isinstance(rule, dict):
            errors.append(f'rules[{index}]: 객체여야 해요')
            continue
        rule_id = rule.get('id')
        where = rule_id if isinstance(rule_id, str) else f'rules[{index}]'
        _unknown_keys(errors, where, rule, RULE_KEYS)
        if not isinstance(rule_id, str) or not RULE_ID.match(rule_id):
            errors.append(f'{where}: 규칙 ID는 UNIT-01 형식이어야 해요: {rule_id!r}')
        elif rule_id in rule_ids:
            errors.append(f'{where}: 규칙 ID 중복')
        else:
            rule_ids.add(rule_id)
        title = rule.get('title')
        if not _nonempty_text(title) or '\n' in title or title != title.strip():
            errors.append(f'{where}: title은 앞뒤 공백 없는 한 줄 문자열이어야 해요')
        if 'auto_na_signal' not in rule:
            errors.append(f'{where}: auto_na_signal 키가 필요해요(null 허용)')
        elif rule['auto_na_signal'] not in AUTO_NA_SIGNALS:
            errors.append(f'{where}: auto_na_signal은 null, numeric, freq 중 하나여야 해요')
        cards = rule.get('cards')
        if not isinstance(cards, list) or not cards:
            errors.append(f'{where}: cards는 비어 있지 않은 배열이어야 해요')
            continue
        # 상시 규칙(auto_na_signal null)은 모든 문항에 활성이므로 base 신호 카드가 있어야 브리프에 실린다.
        if rule.get('auto_na_signal', 'missing') is None and not any(
                isinstance(card, dict) and _string_list(card.get('signals'))
                and set(card['signals']) & set(PROBLEM_BASE_SIGNALS) for card in cards):
            errors.append(f'{where}: 상시 규칙에는 base 신호(always/circuit/svg) 카드가 하나 이상 필요해요')
        for card_index, card in enumerate(cards):
            if not isinstance(card, dict):
                errors.append(f'{where}/cards[{card_index}]: 객체여야 해요')
                continue
            card_id = card.get('card_id')
            label = f'{where}/{card_id}' if isinstance(card_id, str) else f'{where}/cards[{card_index}]'
            _unknown_keys(errors, label, card, CARD_KEYS)
            if not isinstance(card_id, str) or not CARD_ID.match(card_id):
                errors.append(f'{label}: card_id는 소문자·숫자·하이픈이어야 해요: {card_id!r}')
            elif card_id in card_ids:
                errors.append(f'{label}: card_id 중복')
            else:
                card_ids.add(card_id)
                if card.get('file') != f'cards/{card_id}.md':
                    errors.append(f'{label}: file은 cards/{card_id}.md여야 해요: {card.get("file")!r}')
            surfaces = card.get('surfaces')
            if not _string_list(surfaces) or not surfaces or not set(surfaces) <= VALID_SURFACES:
                errors.append(f'{label}: surfaces는 {sorted(VALID_SURFACES)} 중 하나 이상이어야 해요: {surfaces!r}')
            signals = card.get('signals')
            if not _string_list(signals) or not signals or not set(signals) <= VALID_SIGNALS:
                errors.append(f'{label}: signals는 {sorted(VALID_SIGNALS)} 중 하나 이상이어야 해요: {signals!r}')
            refs = card.get('history_refs')
            if not _string_list(refs) or not all(_safe_relpath(ref) for ref in refs):
                errors.append(f'{label}: history_refs는 저장소 상대 경로 배열이어야 해요: {refs!r}')
    return errors


def _unknown_keys(errors: list[str], where: str, obj: dict, allowed: frozenset[str]) -> None:
    extra = set(obj) - allowed
    if extra:
        errors.append(f'{where}: 모르는 키 {sorted(extra)}')


def _valid_date(value: object) -> bool:
    if not isinstance(value, str) or not VERSION_DATE.match(value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def load_registry(repo: Path) -> StyleRegistry:
    """registry.json을 읽고 스키마가 어긋나면 LearningStyleError로 멈춘다."""
    registry = _parse_registry(repo)
    errors = _registry_errors(registry)
    if errors:
        raise LearningStyleError('규칙 레지스트리 스키마 오류:\n' + '\n'.join(errors))
    return registry  # type: ignore[return-value]


def _read_card_source(repo: Path, relpath: str) -> str:
    try:
        return (Path(repo) / STYLE_DIR / relpath).read_text(encoding='utf-8')
    except (OSError, UnicodeError) as exc:
        raise LearningStyleError(f'규칙 카드를 읽을 수 없어요: {relpath}: {exc}') from exc


def _card_errors(repo: Path, card: dict, max_lines: int) -> list[str]:
    """서브카드 한 장의 길이·형식·금지 표지·근거 링크를 검사한다."""
    relpath = card['file']
    try:
        text = _read_card_source(repo, relpath)
    except LearningStyleError as exc:
        return [str(exc)]
    errors: list[str] = []
    lines = text.splitlines()
    if len(lines) > max_lines:
        errors.append(f'{relpath}: {len(lines)}줄 — 카드는 최대 {max_lines}줄')
    heading = f"#### {card['card_id']}: "
    if not lines or not lines[0].startswith(heading) or not lines[0][len(heading):].strip():
        errors.append(f'{relpath}: 첫 줄은 "{heading}<소제목>"이어야 해요')
    unfenced, unclosed = _unfenced_lines(text)
    if unclosed:
        errors.append(f'{relpath}: 닫히지 않은 코드 펜스')
    for slot in REQUIRED_CARD_SLOTS:
        if not any(line.startswith(slot) for line in unfenced):
            errors.append(f'{relpath}: 필수 칸 누락 {slot}')
    for mark in ('❌', '✅'):
        if mark not in text:
            errors.append(f'{relpath}: 패턴 예시 {mark} 누락')
    for marker in FORBIDDEN_CARD_MARKERS:
        if marker in text:
            errors.append(f'{relpath}: 금지된 고고학 표지 {marker}')
    if any(CARD_TOP_HEADING.match(line) for line in unfenced):
        errors.append(f'{relpath}: 카드 안 H1~H3 제목 금지(#### 이하만 허용)')
    for ref in card['history_refs']:
        if not (Path(repo) / ref).is_file():
            errors.append(f'{relpath}: history_refs 파일 없음: {ref}')
    return errors


def lint_style(repo: Path, *, check_compiled: bool = True) -> list[str]:
    """레지스트리 스키마, 카드 규격, 컴파일 결과의 규칙 제목·바이트 일치를 검사한다."""
    return _lint(Path(repo), check_compiled=check_compiled)[0]


def _lint(repo: Path, *, check_compiled: bool) -> tuple[list[str], str | None]:
    """lint 에러와, 카드 단계를 통과했으면 한 번 컴파일한 결과(아니면 None)를 돌려준다."""
    repo = Path(repo)
    try:
        registry = _parse_registry(repo)
    except LearningStyleError as exc:
        return [str(exc)], None
    errors = _registry_errors(registry)
    if not isinstance(registry, dict):
        return errors, None
    max_lines = registry.get('max_card_lines')
    if not isinstance(max_lines, int) or isinstance(max_lines, bool):
        max_lines = MAX_CARD_LINES

    preamble = registry.get('preamble')
    if _safe_relpath(preamble):
        try:
            text = _read_card_source(repo, preamble)
        except LearningStyleError as exc:
            errors.append(str(exc))
        else:
            unfenced, unclosed = _unfenced_lines(text)
            if unclosed:
                errors.append(f'{preamble}: 닫히지 않은 코드 펜스')
            if any(RULE_HEADING.match(line) for line in unfenced):
                errors.append(f'{preamble}: 머리말에는 ### 규칙 제목을 둘 수 없어요')

    rules = registry.get('rules')
    for rule in rules if isinstance(rules, list) else []:
        cards = rule.get('cards') if isinstance(rule, dict) else None
        for card in cards if isinstance(cards, list) else []:
            if (isinstance(card, dict) and isinstance(card.get('card_id'), str)
                    and card.get('file') == f"cards/{card['card_id']}.md"
                    and CARD_ID.match(card['card_id'])):
                refs = card.get('history_refs')
                safe_refs = [ref for ref in refs if _safe_relpath(ref)] if _string_list(refs) else []
                errors += _card_errors(repo, {**card, 'history_refs': safe_refs}, max_lines)
    errors += _orphan_card_errors(repo, registry)
    if errors:
        return errors, None

    built = build_style_markdown(repo)
    expected_ids = [rule['id'] for rule in registry['rules']]
    try:
        built_ids = _rule_ids(built)
    except LearningStyleError as exc:
        return [f'컴파일 결과 오류: {exc}'], None
    if built_ids != expected_ids:
        errors.append(f'컴파일 결과 규칙 제목 불일치: {built_ids} != {expected_ids}')
    if check_compiled:
        out = repo / STYLE_PATH
        if out.is_symlink():
            errors.append(f'{STYLE_PATH}: 심볼릭 링크가 아닌 정규 파일이어야 해요')
        elif not out.is_file():
            errors.append(f'{STYLE_PATH}: 컴파일된 명세 없음: build 필요')
        else:
            try:
                data = out.read_bytes()
            except OSError as exc:
                errors.append(f'{STYLE_PATH}: 읽을 수 없어요: {exc}')
            else:
                if data != built.encode('utf-8'):
                    errors.append(_drift_error(data))
    return errors, built


def _orphan_card_errors(repo: Path, registry: dict) -> list[str]:
    """cards/ 폴더에 있지만 레지스트리(카드 file·preamble)가 가리키지 않는 .md를 찾는다."""
    preamble = registry.get('preamble')
    known = {preamble} if isinstance(preamble, str) else set()  # schema errors report wrong types; never hash them
    rules = registry.get('rules')
    for rule in rules if isinstance(rules, list) else []:
        cards = rule.get('cards') if isinstance(rule, dict) else None
        known |= {card.get('file') for card in (cards if isinstance(cards, list) else []) if isinstance(card, dict)
                  and isinstance(card.get('file'), str)}
    folder = Path(repo) / STYLE_DIR / 'cards'
    found = sorted(path.relative_to(Path(repo) / STYLE_DIR).as_posix() for path in folder.glob('*.md'))
    return [f'{rel}: 레지스트리에 없는 카드 파일' for rel in found if rel not in known]


def _compiled_unedited(data: bytes) -> bool:
    """컴파일 산출물이 첫 줄에 적힌 자기 본문 해시와 맞는지 본다(CRLF 체크아웃은 LF로 보고 비교)."""
    try:
        text = data.decode('utf-8').replace('\r\n', '\n')
    except UnicodeError:
        return False
    header, sep, body = text.partition('\n')
    match = COMPILED_HEADER.fullmatch(header)
    return bool(sep and match and match.group(1) == hashlib.sha256(body.encode('utf-8')).hexdigest())


def _drift_error(data: bytes) -> str:
    """컴파일 파일을 직접 고친 경우와 카드만 바뀐 경우를 다른 문구로 알린다."""
    return SYNC_ERROR if _compiled_unedited(data) else EDITED_ERROR


def build_style_markdown(repo: Path) -> str:
    """레지스트리 순서대로 머리말·카드·근거 링크를 이어 붙인 LF 마크다운을 만든다."""
    registry = load_registry(repo)
    parts = [_read_card_source(repo, registry['preamble']).rstrip('\n') + '\n', '\n## 적용 규칙\n']
    for rule in registry['rules']:
        parts.append(_rule_block(repo, rule, rule['cards']))
        refs = list(dict.fromkeys(ref for card in rule['cards'] for ref in card['history_refs']))
        if refs:
            parts.append('\n' + ''.join(f'- [근거 기록](../../../../{ref})\n' for ref in refs))
    body = ''.join(parts).rstrip('\n') + '\n'
    return f"{COMPILED_HEADER_PREFIX}{hashlib.sha256(body.encode('utf-8')).hexdigest()} -->\n" + body


def _rule_block(repo: Path, rule: StyleRule, cards: list[StyleCard]) -> str:
    """### 규칙 제목 한 줄과 주어진 카드 본문을 레지스트리 순서로 잇는다."""
    head = f"\n### {rule['id']}: {rule['title']}\n\n"
    return head + '\n'.join(_read_card_source(repo, card['file']).rstrip('\n') + '\n' for card in cards)


def _render_rules(repo: Path, registry: StyleRegistry, card_ids: set[str]) -> str:
    """고른 카드만 규칙 제목 아래 모은다. 카드가 없는 규칙은 제목도 넣지 않는다."""
    blocks = []
    for rule in registry['rules']:
        cards = [card for card in rule['cards'] if card['card_id'] in card_ids]
        if cards:
            blocks.append(_rule_block(repo, rule, cards))
    return '\n## 적용 규칙\n' + ''.join(blocks)


def _chapters(meta: dict) -> set[int]:
    chapters: set[int] = set()
    raw = meta.get('textbook_chapters') or ()
    for value in raw if isinstance(raw, (list, tuple)) else (raw,):
        if str(value).strip().isdigit():
            chapters.add(int(str(value).strip()))
    for pattern, key in ((SECTION_CHAPTER, 'section'), (ID_CHAPTER, 'id')):
        match = pattern.match(str(meta.get(key) or ''))
        if match:
            chapters.add(int(match.group(1)))
    return chapters


def _flatten_text(value: object) -> list[str]:
    if isinstance(value, dict):
        return [text for key, item in value.items() for text in (str(key), *_flatten_text(item))]
    if isinstance(value, (list, tuple)):
        return [text for item in value for text in _flatten_text(item)]
    return [] if value is None else [str(value)]


def _selection_text(selection: object) -> list[str]:
    if isinstance(selection, dict):
        selection = {key: value for key, value in selection.items() if key not in SELECTION_METADATA_KEYS}
    return _flatten_text(selection)


def _strip_figure_markup(text: str) -> str:
    """이미지·링크 대상·그림 파일명·그림 번호를 지워 소자 기호로 오인하지 않게 한다.

    수식 안은 건드리지 않는다: $[g_m](R_D/2)$처럼 링크 모양인 식을 지우면 괄호 안 단서를 잃는다(미탐).
    """
    def strip(part: str) -> str:
        part = MARKDOWN_LINK.sub(r'\1', MARKDOWN_IMAGE.sub('', part))
        return FIGURE_LABEL.sub('', FIGURE_FILE.sub('', part))
    pieces = MATH_SPAN.split(text)  # odd indexes are the captured math spans
    return ''.join(piece if i % 2 else strip(piece) for i, piece in enumerate(pieces))


def _has_numeric_value(text: str) -> bool:
    """그림·식 번호, 소문항 번호, 첨자·위첨자·식별자 숫자를 지운 뒤 실제 수치나 =, %, ≈가 남는지 본다."""
    return bool(NUMERIC_VALUE.search(NUMERIC_STRIP.sub('', NUMERIC_REFERENCE.sub('', text))))


def _is_spice(info: str | None) -> bool:
    return info is not None and info.split()[:1] == ['spice']


def _collect_sections(sections: list[tuple[str, str]]) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    """문제 쪽 절과 답 절의 줄을 따로 모은다: 각각 numeric·prose·spice·circuit 목록."""
    problem: dict[str, list[str]] = {key: [] for key in ('numeric', 'prose', 'spice', 'circuit')}
    answer: dict[str, list[str]] = {key: [] for key in ('numeric', 'prose', 'spice', 'circuit')}
    for title, body in sections:
        name = str(title).strip()
        if name in NUMERIC_SECTIONS:
            problem['numeric'].append(body)
        if name in PROSE_SECTIONS:
            problem['prose'].append(body)
        elif CIRCUIT_SECTION.match(name):
            for line, info in _scan_fences(body)[0]:
                problem['spice' if _is_spice(info) else 'circuit'].append(line)
        elif ANSWER_SECTION.match(name):
            in_circuit = False
            for line, info in _scan_fences(body)[0]:
                heading = ANSWER_SUBSECTION.match(line) if info is None else None
                if heading:
                    in_circuit = bool(ANSWER_CIRCUIT.match(heading.group(1).strip()))
                    answer['prose'].append(heading.group(1))
                elif _is_spice(info):
                    answer['spice'].append(line)
                elif in_circuit:
                    answer['circuit'].append(line)
                else:
                    answer['numeric'].append(line)
                    answer['prose'].append(line)
    return problem, answer


def _surface_hits(parts: dict[str, list[str]]) -> set[str]:
    """한 묶음의 줄에서 실제로 보인 표면 기호만 신호로 돌려준다(대체값 없음)."""
    spice = '\n'.join(parts['spice'])
    circuit = '\n'.join(parts['circuit'])
    text = _strip_figure_markup('\n'.join(parts['prose'] + parts['circuit'])) + '\n' + spice
    hits: set[str] = set()
    if (_has_numeric_value('\n'.join(parts['numeric'])) or SPICE_VALUE.search(spice)
            or CIRCUIT_VALUE_LABEL.search(circuit)):
        hits.add('numeric')
    if MOS_SPICE.search(spice) or MOS_TEXT.search(text):
        hits.add('mos')
    if BJT_SPICE.search(spice) or BJT_TEXT.search(text):
        hits.add('bjt')
    if DIFF_MIRROR_TEXT.search(text):
        hits.add('diff_mirror')
    if FEEDBACK_TEXT.search(text):
        hits.add('feedback')
    if FREQ_SPICE.search(spice) or FREQ_TEXT.search(text):
        hits.add('freq')
    return hits


def extract_problem_signals(meta: dict, sections: list[tuple[str, str]]) -> set[str]:
    """문항 MD의 meta와 ## 절에서 표면 신호를 보수적으로 뽑는다(애매하면 켠다).

    답 (검증용) 절은 신호를 켜기만 한다: 문제 쪽에 소자 단서가 없어 mos·bjt를 둘 다 켠 경우를
    답의 소자 기호가 끄지 않는다.
    """
    problem, answer = _collect_sections(sections)
    problem['prose'][:0] = _selection_text(meta.get('selection'))
    hits = _surface_hits(problem)
    signals = set(PROBLEM_BASE_SIGNALS) | hits
    if not hits & {'mos', 'bjt'}:
        signals |= {'mos', 'bjt'}
    signals |= _surface_hits(answer)

    chapters = _chapters(meta)
    if 10 in chapters or DIFF_MIRROR_SECTION.match(str(meta.get('section') or '')):
        signals.add('diff_mirror')
    if 12 in chapters:
        signals.add('feedback')
    if chapters & {11, 15}:
        signals.add('freq')
    return signals


def route_problem_style(repo: Path, meta: dict, sections: list[tuple[str, str]]) -> ProblemStyleRoute:
    """문항 신호로 explain 카드와 활성 규칙을 고르고, 신호가 없는 auto_na 규칙만 자동 비적용한다."""
    registry = load_registry(repo)
    signals = extract_problem_signals(meta, sections)
    card_ids: list[str] = []
    active: list[str] = []
    auto_na: dict[str, str] = {}
    for rule in registry['rules']:
        na_signal = rule['auto_na_signal']
        if na_signal is not None and na_signal not in signals:
            auto_na[rule['id']] = AUTO_NA_REASONS[na_signal]
            continue
        active.append(rule['id'])
        card_ids += [card['card_id'] for card in rule['cards']
                     if 'explain' in card['surfaces'] and signals & set(card['signals'])]
    return {'signals': sorted(signals), 'card_ids': card_ids,
            'active_rule_ids': active, 'auto_not_applicable': auto_na}


def _route_card_ids(registry: StyleRegistry, routes: list[ProblemStyleRoute]) -> set[str]:
    known = {card['card_id'] for rule in registry['rules'] for card in rule['cards']}
    wanted = {card_id for route in routes for card_id in route['card_ids']}
    if wanted - known:
        raise LearningStyleError(f'레지스트리에 없는 카드: {sorted(wanted - known)}')
    return wanted


def _auto_na_summary(route: ProblemStyleRoute) -> str:
    """같은 사유의 자동 비적용 규칙을 묶어 한 줄로 적는다."""
    by_reason: dict[str, list[str]] = {}
    for rule_id, reason in route['auto_not_applicable'].items():
        by_reason.setdefault(reason, []).append(rule_id)
    return '; '.join(f"{'·'.join(ids)} — {reason}" for reason, ids in by_reason.items()) or '없음'


def _preamble(repo: Path, registry: StyleRegistry) -> str:
    return _read_card_source(repo, registry['preamble']).rstrip('\n') + '\n'


def compile_problem_brief(repo: Path, route: ProblemStyleRoute, *, role: Literal['author', 'reviewer'] = 'author',
                          problem_label: str = '') -> str:
    """머리말과 이 문항에 켜진 explain 카드만 담은 역할별 브리프를 만든다(근거 링크 없음)."""
    if role not in BRIEF_ROLES:
        raise LearningStyleError(f'브리프 역할은 author 또는 reviewer여야 해요: {role!r}')
    registry = load_registry(repo)
    card_ids = _route_card_ids(registry, [route])
    header = (
        f"> **문항 브리프** {problem_label or '문항'} · {role}: {BRIEF_ROLES[role]}\n"
        f"> 활성 규칙: {', '.join(route['active_rule_ids']) or '없음'}\n"
        f"> 자동 비적용: {_auto_na_summary(route)}\n\n"
    )
    body = header + _preamble(repo, registry) + _render_rules(repo, registry, card_ids)
    return body.rstrip('\n') + '\n'


def _table_cell(text: str) -> str:
    return text.replace('|', '\\|').replace('\n', ' ')


def compile_pack_reviewer_brief(repo: Path, routes: dict[str, ProblemStyleRoute]) -> str:
    """팩 전체 문항이 켠 카드의 합집합(카드당 한 번)과 문항별 활성·자동 비적용 표를 만든다."""
    registry = load_registry(repo)
    card_ids = _route_card_ids(registry, list(routes.values()))
    rows = ''.join(
        f"| {_table_cell(label)} | {', '.join(route['active_rule_ids']) or '없음'} "
        f"| {_table_cell(_auto_na_summary(route))} |\n"
        for label, route in routes.items()
    )
    header = (
        f"> **팩 리뷰어 브리프** 문항 {len(routes)}개 · reviewer: {BRIEF_ROLES['reviewer']}\n\n"
        '| 문항 | 활성 규칙 | 자동 비적용 |\n|---|---|---|\n' + rows + '\n'
    )
    body = header + _preamble(repo, registry) + _render_rules(repo, registry, card_ids)
    return body.rstrip('\n') + '\n'


def compile_surface_brief(repo: Path, surface: Literal['note', 'svg']) -> str:
    """note는 머리말+note 카드 전부, svg는 svg 카드만. 레지스트리가 없으면 단일 명세 파일 그대로."""
    if surface not in SURFACE_BRIEFS:
        raise LearningStyleError(f'표면은 note 또는 svg여야 해요: {surface!r}')
    repo = Path(repo)
    if not has_registry(repo):
        try:
            return (repo / STYLE_PATH).read_text(encoding='utf-8')
        except (OSError, UnicodeError) as exc:
            raise LearningStyleError(f'개인 명세를 읽을 수 없어요: {STYLE_PATH}: {exc}') from exc
    registry = load_registry(repo)
    card_ids = {card['card_id'] for rule in registry['rules'] for card in rule['cards'] if surface in card['surfaces']}
    header = f'> **{surface} 표면 브리프** {SURFACE_BRIEFS[surface]}\n\n'
    preamble = _preamble(repo, registry) if surface == 'note' else ''
    body = header + preamble + _render_rules(repo, registry, card_ids)
    return body.rstrip('\n') + '\n'


def write_compiled_style(repo: Path, *, force: bool = False) -> Path:
    """카드 lint를 통과한 경우에만 solution-style.md를 정규 파일로 다시 쓴다.

    기존 파일이 자기 머리말 해시와 맞지 않으면(직접 수정) force 없이는 덮어쓰지 않는다.
    """
    repo = Path(repo)
    errors, text = _lint(repo, check_compiled=False)
    if errors or text is None:
        raise LearningStyleError('규칙 카드 lint 실패:\n' + '\n'.join(errors))
    out = repo / STYLE_PATH
    if not force and out.is_file() and not out.is_symlink():
        data = out.read_bytes()
        if data != text.encode('utf-8') and not _compiled_unedited(data):
            raise LearningStyleError(
                f'{STYLE_PATH}를 직접 고쳤거나 병합 충돌을 해결했어요(머리말 해시 불일치·없음): 덮어쓰지 않았어요. '
                '바뀐 규칙 문장을 solution-style/cards/의 카드로 옮긴 뒤 build하거나, '
                '카드 쪽 병합·이전이 끝났거나 직접 고친 내용을 버리려면 build --force')
    if out.is_symlink():
        out.unlink()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding='utf-8', newline='\n')
    return out


def check_style(repo: Path, expected: StyleSnapshot) -> None:
    """명세의 어떤 바이트라도 바뀌면 이전 검토를 거부한다."""
    if read_style(repo) != expected:
        raise LearningStyleError('개인 명세 변경: 현재 명세로 다시 검토해야 해요')


def _nonempty_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_style_audit(audit: dict, snapshot: StyleSnapshot, item_ids: list[str]) -> list[str]:
    """기대 문항/규칙 전체의 실제 pass 기록과 비어 있지 않은 근거를 요구한다."""
    errors: list[str] = []
    if len(set(item_ids)) != len(item_ids):
        errors.append('검토 대상 item ID 중복')
    if not isinstance(audit, dict):
        return errors + ['개인화 감사는 객체여야 해요']
    if audit.get('learning_style') != snapshot:
        errors.append('개인화 감사의 명세 스냅샷 불일치')
    items = audit.get('items')
    if not isinstance(items, dict):
        return errors + ['개인화 감사 items 객체 누락']
    if set(items) != set(item_ids):
        errors.append('개인화 감사 item 집합 불일치')
    expected_rules = set(snapshot['rule_ids'])
    for item_id in item_ids:
        item = items.get(item_id)
        if not isinstance(item, dict):
            errors.append(f'{item_id}: 검토 객체 누락')
            continue
        if item.get('status') != 'pass':
            errors.append(f'{item_id}: 실제 pass 검토 필요')
        if not _nonempty_text(item.get('reviewer')):
            errors.append(f'{item_id}: reviewer 누락')
        rules = item.get('rules')
        if not isinstance(rules, dict):
            errors.append(f'{item_id}: rules 객체 누락')
            continue
        if set(rules) != expected_rules:
            errors.append(f'{item_id}: 규칙 집합 불일치')
        for rule_id in snapshot['rule_ids']:
            rule = rules.get(rule_id)
            if not isinstance(rule, dict):
                errors.append(f'{item_id}/{rule_id}: 규칙 감사 누락')
                continue
            if rule.get('disposition') not in ('applied', 'not_applicable'):
                errors.append(f'{item_id}/{rule_id}: disposition 오류')
            if not _nonempty_text(rule.get('evidence')):
                errors.append(f'{item_id}/{rule_id}: 적용 근거 또는 비적용 이유 누락')
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest='command', required=True)
    snapshot_parser = subparsers.add_parser('snapshot')
    snapshot_parser.add_argument('--repo', type=Path, required=True)
    snapshot_parser.add_argument('--out', type=Path, required=True)
    check_parser = subparsers.add_parser('check')
    check_parser.add_argument('--repo', type=Path, required=True)
    check_parser.add_argument('--snapshot', type=Path, required=True)
    check_parser.add_argument('--audit', type=Path, required=True)
    check_parser.add_argument('--items', nargs='*', required=True)
    lint_parser = subparsers.add_parser('lint')
    lint_parser.add_argument('--repo', type=Path, required=True)
    build_parser = subparsers.add_parser('build')
    build_parser.add_argument('--repo', type=Path, required=True)
    build_parser.add_argument('--force', action='store_true',
                              help='solution-style.md를 직접 고친 내용을 버리고 카드에서 다시 쓴다')
    surface_parser = subparsers.add_parser('compile-surface')
    surface_parser.add_argument('--repo', type=Path, required=True)
    surface_parser.add_argument('--surface', choices=sorted(SURFACE_BRIEFS), required=True)
    surface_parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == 'compile-surface':
            text = compile_surface_brief(args.repo, args.surface)
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(text, encoding='utf-8', newline='\n')
            print(f'style surface brief: {args.out}')
        elif args.command == 'lint':
            errors = lint_style(args.repo)
            if errors:
                raise LearningStyleError('\n'.join(errors))
            print('style lint PASS')
        elif args.command == 'build':
            print(f'style build: {write_compiled_style(args.repo, force=args.force)}')
        elif args.command == 'snapshot':
            snapshot = read_style(args.repo)
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
            print(f'style snapshot: {args.out}')
        else:
            snapshot = json.loads(args.snapshot.read_text(encoding='utf-8'))
            check_style(args.repo, snapshot)
            audit = json.loads(args.audit.read_text(encoding='utf-8'))
            errors = validate_style_audit(audit, snapshot, args.items)
            if errors:
                raise LearningStyleError('\n'.join(errors))
            print('style PASS')
    except (LearningStyleError, OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f'style FAIL: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
