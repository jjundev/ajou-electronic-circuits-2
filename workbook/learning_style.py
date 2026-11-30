"""개인 풀이 명세의 바이트 스냅샷과 적용 감사 형식을 검사한다.

이 검사는 집합·형식·해시만 확인한다. evidence의 의미 검토와 실제 검산은
작성자와 리뷰어가 수행하며, 이 모듈이 검토 기록을 만들어 주지는 않는다.
"""
from __future__ import annotations

import argparse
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
VALID_SURFACES = frozenset({'explain', 'note', 'pdf', 'svg'})
VALID_SIGNALS = frozenset({'always', 'circuit', 'numeric', 'mos', 'bjt', 'diff_mirror', 'feedback', 'freq', 'svg'})
AUTO_NA_SIGNALS = (None, 'numeric', 'freq')
REQUIRED_CARD_SLOTS = ('- **조건:**', '- **규칙:**', '- **패턴:**', '- **검수:**')
FORBIDDEN_CARD_MARKERS = ('- **관찰:**', '- **확신도:**', '## 변경 이력', '## 내부 리뷰어 부록')
CARD_TOP_HEADING = re.compile(r'^ {0,3}#{1,3}(?:[ \t]|$)')
COMPILED_HEADER = f'<!-- AUTO-GENERATED FROM {REGISTRY_PATH} — DO NOT EDIT DIRECTLY -->\n'
SYNC_ERROR = '규칙 카드와 solution-style.md 동기화 불일치: build 필요'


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


class LearningStyleError(ValueError):
    pass


def _unfenced_lines(source: str) -> tuple[list[str], bool]:
    """코드 펜스 밖의 줄과, 펜스가 열린 채 끝났는지를 돌려준다."""
    lines: list[str] = []
    fence_char = ''
    fence_length = 0
    for line in source.splitlines():
        fence = FENCE.match(line)
        if fence:
            marker, trailing = fence.groups()
            if not fence_char:
                fence_char, fence_length = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_length and not trailing.strip():
                fence_char = ''
            continue
        if not fence_char:
            lines.append(line)
    return lines, bool(fence_char)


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
        raise LearningStyleError(SYNC_ERROR)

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
    if registry.get('schema_version') != SCHEMA_VERSION:
        errors.append(f'schema_version은 {SCHEMA_VERSION}이어야 해요: {registry.get("schema_version")!r}')
    if not isinstance(registry.get('version_date'), str) or not VERSION_DATE.match(registry['version_date']):
        errors.append('version_date는 YYYY-MM-DD 문자열이어야 해요')
    if registry.get('max_card_lines') != MAX_CARD_LINES:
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
        if not isinstance(rule_id, str) or not RULE_ID.match(rule_id):
            errors.append(f'{where}: 규칙 ID는 UNIT-01 형식이어야 해요: {rule_id!r}')
        elif rule_id in rule_ids:
            errors.append(f'{where}: 규칙 ID 중복')
        else:
            rule_ids.add(rule_id)
        title = rule.get('title')
        if not _nonempty_text(title) or '\n' in title or title != title.strip():
            errors.append(f'{where}: title은 앞뒤 공백 없는 한 줄 문자열이어야 해요')
        if rule.get('auto_na_signal') not in AUTO_NA_SIGNALS:
            errors.append(f'{where}: auto_na_signal은 null, numeric, freq 중 하나여야 해요')
        cards = rule.get('cards')
        if not isinstance(cards, list) or not cards:
            errors.append(f'{where}: cards는 비어 있지 않은 배열이어야 해요')
            continue
        for card_index, card in enumerate(cards):
            if not isinstance(card, dict):
                errors.append(f'{where}/cards[{card_index}]: 객체여야 해요')
                continue
            card_id = card.get('card_id')
            label = f'{where}/{card_id}' if isinstance(card_id, str) else f'{where}/cards[{card_index}]'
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
    repo = Path(repo)
    try:
        registry = _parse_registry(repo)
    except LearningStyleError as exc:
        return [str(exc)]
    errors = _registry_errors(registry)
    if not isinstance(registry, dict):
        return errors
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
    if errors:
        return errors

    built = build_style_markdown(repo)
    expected_ids = [rule['id'] for rule in registry['rules']]
    try:
        built_ids = _rule_ids(built)
    except LearningStyleError as exc:
        return [f'컴파일 결과 오류: {exc}']
    if built_ids != expected_ids:
        errors.append(f'컴파일 결과 규칙 제목 불일치: {built_ids} != {expected_ids}')
    if check_compiled:
        out = repo / STYLE_PATH
        if out.is_symlink():
            errors.append(f'{STYLE_PATH}: 심볼릭 링크가 아닌 정규 파일이어야 해요')
        elif not out.is_file():
            errors.append(f'{STYLE_PATH}: 컴파일된 명세 없음: build 필요')
        elif out.read_bytes() != built.encode('utf-8'):
            errors.append(SYNC_ERROR)
    return errors


def build_style_markdown(repo: Path) -> str:
    """레지스트리 순서대로 머리말·카드·근거 링크를 이어 붙인 LF 마크다운을 만든다."""
    registry = load_registry(repo)
    parts = [COMPILED_HEADER, _read_card_source(repo, registry['preamble']).rstrip('\n') + '\n', '\n## 적용 규칙\n']
    for rule in registry['rules']:
        parts.append(f"\n### {rule['id']}: {rule['title']}\n\n")
        parts.append('\n'.join(_read_card_source(repo, card['file']).rstrip('\n') + '\n' for card in rule['cards']))
        refs = list(dict.fromkeys(ref for card in rule['cards'] for ref in card['history_refs']))
        if refs:
            parts.append('\n' + ''.join(f'- [근거 기록](../../../../{ref})\n' for ref in refs))
    return ''.join(parts).rstrip('\n') + '\n'


def write_compiled_style(repo: Path) -> Path:
    """카드 lint를 통과한 경우에만 solution-style.md를 정규 파일로 다시 쓴다."""
    repo = Path(repo)
    errors = lint_style(repo, check_compiled=False)
    if errors:
        raise LearningStyleError('규칙 카드 lint 실패:\n' + '\n'.join(errors))
    text = build_style_markdown(repo)
    out = repo / STYLE_PATH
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
    args = parser.parse_args()
    try:
        if args.command == 'lint':
            errors = lint_style(args.repo)
            if errors:
                raise LearningStyleError('\n'.join(errors))
            print('style lint PASS')
        elif args.command == 'build':
            print(f'style build: {write_compiled_style(args.repo)}')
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
