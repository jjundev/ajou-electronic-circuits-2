"""Validated, revisioned runner state. Semantic review remains human work."""
from __future__ import annotations

from contextlib import contextmanager
from datetime import datetime, timezone
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unicodedata
from uuid import UUID, uuid4
from typing import Callable


class FlowError(ValueError):
    """A state or filesystem precondition failed."""


class StaleInputsError(FlowError):
    """Previously adopted input evidence no longer matches the current attempt."""
    error_code = 'stale_inputs'


def nfc_path(p: str | Path) -> Path:
    """The path spelled in Unicode NFC (no resolve).

    macOS keeps Korean folder names as NFD on disk while tools and workers often
    write NFC. Lookups ignore the spelling; string comparisons do not.
    """
    return Path(unicodedata.normalize("NFC", str(p)))


# RUN holds state, receipts and backups; the OS clears these on reboot.
TEMP_ROOTS = ('/tmp', '/private/tmp', '/var/folders', '/private/var/folders',
              str(Path(tempfile.gettempdir()).resolve()))
BLIND_HISTORY_VERSION = 2  # Includes packet files from every uncertified round.
UNBOUNDED_SLOTS = 2**31  # `next_work` slots meaning "every ready worker".


def cache_root() -> Path:
    """~/.cache, or EC2_CACHE_ROOT so tests on any OS stay out of the home folder."""
    return Path(os.environ.get('EC2_CACHE_ROOT') or Path.home() / '.cache')


def default_run_dir(range_: str, now) -> Path:
    """~/.cache/ec2-review-pack/<range>-<YYYYmmdd-HHMMSS>: survives a reboot."""
    return cache_root() / 'ec2-review-pack' / f"{range_}-{now.strftime('%Y%m%d-%H%M%S')}"


def is_temp_path(path: str | Path) -> bool:
    return any(within(path, root) for root in TEMP_ROOTS)


def within(path: str | Path, root: str | Path) -> bool:
    """path is root or below it, compared in NFC."""
    return nfc_path(path).is_relative_to(nfc_path(root))


_FIELDS = {"schema_version", "revision", "run_id", "repo", "run", "range",
           "capabilities", "phase", "status", "tasks", "actions", "hashes", "backups",
           "fix_rounds", "explain_run", "publication", "recovery"}
_STATUSES = {"ready", "waiting_agents", "running", "needs_fix", "blocked",
             "recovery_required", "withheld", "complete"}
_OWNERS = {"workers", "main", "unavailable"}


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _check_extra_authorization(data: dict, state: dict) -> None:
    required = {'schema_version', 'id', 'run_id', 'category', 'extra_rounds',
                'approved_by', 'human_request', 'request_ref', 'reason'}
    if (not isinstance(data, dict) or set(data) != required
        or type(data['schema_version']) is not int or data['schema_version'] != 1
        or data['run_id'] != state['run_id'] or data['category'] != 'machine_browser'
        or type(data['extra_rounds']) is not int or data['extra_rounds'] != 1
        or data['approved_by'] != 'user'
        or any(not isinstance(data[key], str) or not data[key].strip()
               for key in ('id', 'human_request', 'request_ref', 'reason'))):
        raise FlowError('invalid explicit user authorization for one machine/browser round')


def _fix_limit(state: dict, category: str) -> int:
    if category == 'content': return 1
    if 'extra_fix_authorization' not in state: return 2
    record = state['extra_fix_authorization']
    canonical = Path(state['run']) / 'authorizations/machine-browser-extra.json'
    try:
        if (not isinstance(record, dict) or set(record) != {'path', 'sha256'}
            or record['path'] != str(canonical)
            or not canonical.resolve().is_relative_to(Path(state['run']).resolve())
            or _sha(canonical) != record['sha256']):
            raise FlowError('extra fix authorization evidence changed')
        _check_extra_authorization(_read(canonical), state)
    except (OSError, ValueError, TypeError) as exc:
        raise FlowError('invalid saved extra fix authorization: ' + str(exc)) from exc
    return 3


def _validate(state: dict, run: Path) -> None:
    def require(condition, reason):
        if not condition:
            raise FlowError(f"{run / 'run-status.json'}: {reason}")
    require(isinstance(state, dict), "state must be an object")
    require(_FIELDS <= state.keys(), "missing required state fields")
    require(type(state["schema_version"]) is int and state["schema_version"] == 1, "unsupported schema_version")
    require(type(state["revision"]) is int and state["revision"] >= 0, "invalid revision")
    try:
        UUID(state["run_id"])
    except (ValueError, TypeError, AttributeError):
        raise FlowError(f"{run}: invalid run_id") from None
    for field in ("repo", "run"):
        require(isinstance(state[field], str) and Path(state[field]).is_absolute(), f"{field} must be absolute")
        require(Path(state[field]).is_dir(), f"{field} directory missing: {state[field]}")
    require(nfc_path(Path(state["run"]).resolve()) == nfc_path(run.resolve()), "run path mismatch")
    require(type(state["phase"]) is int and 0 <= state["phase"] <= 10, "invalid phase")
    require(isinstance(state["status"], str) and state["status"] in _STATUSES, "invalid status")
    require(isinstance(state["range"], str) and re.fullmatch(r"\d{4}(?:-\d{4})?", state["range"]), "invalid range")
    for field in ("tasks", "actions", "hashes", "backups", "publication", "recovery", "capabilities", "fix_rounds"):
        require(isinstance(state[field], dict), f"{field} must be an object")
    for owner in ("browser_owner", "pdf_owner"):
        value = state["capabilities"].get(owner)
        require(isinstance(value, str) and value in _OWNERS, f"invalid {owner}")
    for category in ("content", "machine_browser"):
        maximum = _fix_limit(state, category)
        value = state["fix_rounds"].get(category)
        require(type(value) is int and 0 <= value <= maximum, f"invalid {category} fix rounds")
    require(state["explain_run"] is None or (isinstance(state["explain_run"], str) and Path(state["explain_run"]).is_absolute()), "invalid explain_run")
    for path, digest in state["hashes"].items():
        require(Path(path).is_absolute() and isinstance(digest, str) and re.fullmatch(r"[a-f0-9]{64}", digest), "invalid input hash")
        candidate = Path(path).resolve()
        require(any(within(candidate, Path(state[root]).resolve()) for root in ("repo", "run")), f"input outside repo/run: {path}")


@contextmanager
def _locked(run: Path):
    """Nonblocking OS-owned lock; leave its inode in place after release."""
    lock = run / ".pack-flow.lock"
    with lock.open("a+b") as handle:
        acquired = False
        try:
            if os.name == "nt":
                import msvcrt
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            acquired = True
            yield
        except OSError as exc:
            raise FlowError(f"{lock}: {'state write' if acquired else 'lock busy'}: {exc}") from exc
        finally:
            if acquired:
                if os.name == "nt":
                    handle.seek(0)
                    msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _atomic_json(path: Path, data: dict):
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=f".{path.name}.", suffix=".tmp", delete=False, newline="\n") as handle:
            temporary = Path(handle.name)
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except (OSError, TypeError, ValueError) as exc:
        raise FlowError(f"{path}: atomic write failed: {exc}") from exc
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def load_state(run: Path) -> dict:
    run = Path(run).resolve()
    try:
        state = json.loads((run / "run-status.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise FlowError(f"{run / 'run-status.json'}: {exc}") from exc
    _validate(state, run)
    # Version 1 runs created before mode removal recorded the flag in state.
    legacy_lite = state.pop("lite", False)
    if type(legacy_lite) is not bool:
        raise FlowError("invalid legacy lite flag")
    if legacy_lite:
        raise FlowError(
            f"Legacy lite RUN cannot resume or seed. "
            f"Start a new RUN with init --repo <REPO> --range {state['range']}."
        )
    return state


def utc_now():
    return datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')


def utc_time(value):
    if not isinstance(value, str):
        raise FlowError('UTC event timestamp required')
    dt = datetime.fromisoformat(value)
    if dt.utcoffset() != timezone.utc.utcoffset(dt):
        raise FlowError('UTC event timestamp required')
    return dt


def parallel_state(run):
    state = load_state(run)
    if state.get('workflow') != 'parallel':
        raise FlowError('parallel RUN required; use next for the existing legacy contract')
    return state


def event(state, name, tid, attempt=None, *, at=None, **fields):
    state.setdefault('events', []).append(dict(event=name, task_id=tid, attempt=attempt,
                                               at=at or utc_now(), **fields))


def record_completed_receipt(run, tid, attempt, path, produced):
    from pack_parallel import transact
    payload = path.read_bytes()
    if json.loads(payload) != produced:
        raise FlowError('receipt changed after validation')
    digest = hashlib.sha256(payload).hexdigest()
    def apply(state):
        _attempt(state['tasks'][tid], attempt)
        if _sha(path) != digest:
            raise FlowError('receipt changed after validation')
        already = any(e.get('receipt_sha256') == digest and e['event']=='completed'
                      for e in state.get('events', []))
        if not already:
            event(state,'completed',tid,attempt,receipt_sha256=digest)
        return state
    transact(run, apply)


def record_transitions(previous, state):
    from pack_findings import blocked_reason
    rows = {**state['tasks'], **state['actions']}
    now = utc_now()
    for tid, row in rows.items():
        old = _record(previous, tid) if previous else {}
        status, attempt = row['status'], row.get('attempt')
        superseded = old.get('status') == 'done' and (
            status != 'done' or old.get('attempt') != attempt)
        if superseded or (status == 'stale' and old.get('status') != 'stale'):
            event(state, 'invalidated', tid, old.get('attempt'), at=now)
        if status in ('pending','stale') and not row.get('invalidated_active'):
            eligible = (not state.get('stale_inputs') and state['status'] not in ('blocked','withheld','recovery_required')
                        and all(_done(state, dep) for dep in row.get('dependencies', []))
                        and not blocked_reason(state, tid))
            if eligible and not old.get('ready_at'):
                row['ready_at'] = now
                event(state, 'ready', tid, at=now)
            elif not eligible:
                row.pop('ready_at', None)
        if status in ('claimed','running') and attempt != old.get('attempt'):
            ready = old.get('ready_at')
            fields = {'brief_bytes':Path(row['brief']).stat().st_size} if row.get('brief') else {}
            event(state, 'claimed', tid, attempt, at=now, ready_at=ready, **fields)
            row.pop('ready_at', None)
        if (attempt and status in ('done','needs_fix','blocked','failed')
                and (status,attempt) != (old.get('status'),old.get('attempt'))):
            if old.get('attempt') == attempt and old.get('status') in ('claimed','running','recovery_required'):
                digest = None
                receipt = row.get('receipt')
                if receipt and row.get('brief'):
                    path = _read(row['brief'])['receipt']
                    digest = next((r['sha256'] for r in receipt['verified_files'] if r['path']==path),None)
                if not digest or not any(e.get('receipt_sha256')==digest and e['event']=='completed'
                                         for e in state.get('events', [])):
                    event(state, 'completed', tid, attempt, at=row.get('completed_at') or now, receipt_sha256=digest)
                event(state, 'accepted', tid, attempt, at=now, receipt_sha256=digest)


def update_state(run: Path, expected_revision: int, change: Callable[[dict], dict]) -> dict:
    run = Path(run).resolve()
    with _locked(run):
        state = load_state(run)
        if type(expected_revision) is not int or state["revision"] != expected_revision:
            raise FlowError(f"{run}: revision conflict (expected {expected_revision}, current {state['revision']})")
        changed = change(copy.deepcopy(state))
        if state.get('workflow') == 'parallel' and changed.get('public_baseline') != state['public_baseline']:
            raise FlowError('initial public baseline cannot change')
        if changed.get('workflow', 'legacy') != state.get('workflow', 'legacy'):
            raise FlowError('workflow cannot change during a RUN')
        if ('extra_fix_authorization' in state
            and changed.get('extra_fix_authorization') != state['extra_fix_authorization']):
            raise FlowError('extra fix authorization is immutable')
        _validate(changed, run)
        for field in ("run_id", "repo", "run", "range", "schema_version", "revision"):
            if changed[field] != state[field]:
                raise FlowError(f"{run}: immutable field changed: {field}")
        if state.get("workflow") == "parallel":
            record_transitions(state, changed)
        changed["revision"] = expected_revision + 1
        _atomic_json(run / "run-status.json", changed)
        return changed


STYLE_BRIEF_SURFACES = ('note', 'svg')


def _compile_style_briefs(repo: Path, run: Path) -> list[Path]:
    """Write RUN/style-brief-note.md and RUN/style-brief-svg.md, the role slices of the profile."""
    paths = []
    for surface in STYLE_BRIEF_SURFACES:
        out = run / f"style-brief-{surface}.md"
        command = [sys.executable, str(repo / "workbook/learning_style.py"), "compile-surface",
                   "--repo", str(repo), "--surface", surface, "--out", str(out)]
        result = subprocess.run(command, capture_output=True, encoding="utf-8", errors="replace",
                                env=dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8"))
        if result.returncode or not out.is_file():
            raise FlowError(f"{out}: style brief failed: {result.stderr.strip()}")
        paths.append(out)
    return paths


def init_run(repo: Path, run: Path, range_: str, *,
             browser_owner: str = "main", pdf_owner: str = "main",
             seed_from: Path | None = None, redo: list[str] | None = None,
             redo_note: Path | None = None, allow_tmp: bool = False, workflow: str | None = None) -> dict:
    repo, run = nfc_path(Path(repo).resolve()), nfc_path(Path(run).resolve())
    if not allow_tmp and is_temp_path(run):
        raise FlowError(f"{run}: RUN is under a temporary folder that a reboot clears; "
                        "use the default ~/.cache/ec2-review-pack or pass --allow-tmp")
    if (redo or redo_note) and seed_from is None:
        raise FlowError("--redo/--redo-note require --seed-from")
    if redo_note is not None and not Path(redo_note).is_file():
        raise FlowError(f"{redo_note}: redo note missing")
    if not repo.is_dir():
        raise FlowError(f"{repo}: repo directory missing")
    if run.exists() and (not run.is_dir() or any(run.iterdir())):
        raise FlowError(f"{run}: nonempty RUN is not allowed")
    if not re.fullmatch(r"\d{4}(?:-\d{4})?", range_):
        raise FlowError(f"{run}: invalid range: {range_}")
    start, _, end = range_.partition("-")
    end = end or start
    if start > end:
        raise FlowError(f"{run}: reversed range: {range_}")
    if browser_owner not in _OWNERS or pdf_owner not in _OWNERS:
        raise FlowError(f"{run}: invalid capability owner")
    sources = []
    names = set()
    for path in sorted((repo / "STT").glob("*.md")):
        name = unicodedata.normalize("NFC", path.name)
        match = re.fullmatch(r"(\d{4}) 전회2\.md", name)
        if match and start <= match[1] <= end:
            if name in names:
                raise FlowError(f"{path}: NFC filename collision")
            names.add(name)
            sources.append(path)
    if not sources:
        raise FlowError(f"{repo / 'STT'}: no STT sessions for {range_}")
    if workflow is None:
        workflow = 'legacy' if seed_from is not None else 'parallel'
    if workflow not in ('legacy', 'parallel'):
        raise FlowError('unknown workflow')
    seed = load_state(seed_from) if seed_from is not None else None
    if seed and (workflow != 'legacy' or seed.get('workflow', 'legacy') != 'legacy'):
        raise FlowError('seed requires a legacy source and destination RUN')
    run.mkdir(parents=True, exist_ok=True)
    with _locked(run):
        if any(p.name != ".pack-flow.lock" for p in run.iterdir()):
            raise FlowError(f"{run}: nonempty RUN is not allowed")
        snapshot_path = run / "learning-style.json"
        command = [sys.executable, str(repo / "workbook/learning_style.py"), "snapshot",
                   "--repo", str(repo), "--out", str(snapshot_path)]
        result = subprocess.run(command, capture_output=True, encoding="utf-8", errors="replace",
                                env=dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8"))
        if result.returncode:
            raise FlowError(f"{snapshot_path}: snapshot failed: {result.stderr.strip()}")
        try:
            snapshot = json.loads(snapshot_path.read_text(encoding="utf-8"))
            profile = repo / snapshot["path"]
            if not within(profile.resolve(), repo) or snapshot["sha256"] != _sha(profile):
                raise ValueError("snapshot hash/path mismatch")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise FlowError(f"{snapshot_path}: invalid snapshot: {exc}") from exc
        style_briefs = _compile_style_briefs(repo, run) if workflow == 'parallel' else []
        state = dict(schema_version=1, revision=0, run_id=str(uuid4()), repo=str(repo), run=str(run),
                     range=range_, capabilities=dict(browser_owner=browser_owner, pdf_owner=pdf_owner),
                     phase=0, status="ready", tasks={}, actions={}, concept_check_enabled=True,
                     hashes={str(nfc_path(p)): _sha(p) for p in [*sources, profile, snapshot_path, *style_briefs]},
                     backups={},
                     fix_rounds=dict(content=0, machine_browser=0), explain_run=None,
                     publication={}, recovery={}, sessions=[p.name[:4] for p in sources])
        state['workflow'] = workflow
        if workflow == 'parallel':
            state['approval_contract'] = 1
            state['style_brief_contract'] = 1  # role-sliced RUN/style-brief-*.md and per-problem briefs
            state['source_contract'] = 1
            state['problem_contract'] = 1  # one explain-author/-blind pair per selected problem
            state['concept_contract'] = 1
            state['join_contract'] = 2  # pack_findings.LABEL_ONLY_JOIN
            state['probe_contract'] = 1  # a done author receipt needs a current passing `task probe`
            from layout_probe import LAYOUT_POLICY_V2
            state['layout_contract'] = 1  # structural-precheck measures label spacing under layout_policy
            state['layout_policy'] = json.loads(json.dumps(LAYOUT_POLICY_V2))
            state['selection_contract'] = 1  # parallel selection requires exam-first-v3 with structured exam_fit
            from pack_publication import publication_inventory, publication_lock
            with publication_lock(repo / '복습노트' / range_):
                state['public_baseline'] = publication_inventory(repo / '복습노트' / range_, range_)
        if seed is not None:
            from pack_seed import seed_state
            seed_state(state, seed, list(redo or []), redo_note)
        else:
            refresh_tasks(state)
        write_briefs(state)
        if workflow == "parallel":
            record_transitions(None, state)
        _validate(state, run)
        _atomic_json(run / "run-status.json", state)
        return state


def inspect_state(run: Path) -> dict:
    """Return a current view without writing state, locks, or snapshots."""
    state = load_state(run)
    return _current(state)


def _task_change(run, task_id, change):
    state = load_state(run)
    def apply(current):
        if task_id not in current['tasks']:
            raise FlowError('unknown task: ' + task_id)
        change(current, current['tasks'][task_id])
        return current
    if state.get('workflow') == 'parallel':
        from pack_parallel import transact
        return transact(run, apply)
    return update_state(run, state['revision'], apply)


def claim_task(run: Path, task_id: str) -> dict:
    def change(state, task):
        _current(state)
        if state['stale_inputs']: raise FlowError('frozen source/profile changed')
        if task.get('invalidated_active'): raise FlowError('confirm stopped and release stale active attempt first')
        if task['status'] not in ('pending', 'needs_fix', 'stale'):
            raise FlowError('task is already claimed or unavailable')
        if any(not _done(state, dep) for dep in task['dependencies']):
            raise FlowError('task dependencies are not done')
        if state.get('workflow') == 'parallel':
            from pack_parallel import claim_worker
            claim_worker(state, task)
            return
        brief = Path(task['brief']).resolve()
        if not brief.is_relative_to(Path(state['run'])) or not brief.is_file():
            raise FlowError('brief must be a RUN file')
        attempt = str(uuid4())
        # Scheduler-owned briefs carry the claimed attempt so workers never guess it.
        if brief == (Path(state['run']) / 'work' / task_id / 'brief.json').resolve():
            data = _read(brief)
            if 'run_id' in data:
                _atomic_json(brief, dict(data, attempt=attempt))
        task.update(status='claimed', attempt=attempt, agent_id=None,
                    brief_sha256=_sha(brief), receipt=None)
    state = _task_change(run, task_id, change)
    task = state['tasks'][task_id]
    return dict(task_id=task_id, attempt=task['attempt'], brief=task['brief'])


def _attempt(task, attempt):
    if task.get('attempt') != attempt or task['status'] not in ('claimed', 'running'):
        raise FlowError('inactive or late task attempt')
    if _sha(Path(task['brief'])) != task.get('brief_sha256'):
        raise FlowError('brief changed after claim')


AWAITING_BIND = 'awaiting bind'


def require_bound(task: dict) -> str:
    """The bound agent ID, or an `awaiting bind` error a worker can retry on."""
    agent = task.get('agent_id')
    if isinstance(agent, str) and agent.strip():
        return agent
    raise FlowError(f"{AWAITING_BIND}: agent ID not bound yet")


def bind_task(run: Path, task_id: str, attempt: str, agent_id: str) -> dict:
    def change(state, task):
        _attempt(task, attempt)
        if not isinstance(agent_id, str) or not agent_id.strip() or task.get('agent_id'):
            raise FlowError('agent ID missing or already bound')
        task.update(status='running', agent_id=agent_id)
    return _task_change(run, task_id, change)


def accept_task(run: Path, task_id: str, attempt: str, receipt_path: Path) -> dict:
    from pack_receipts import validate_receipt
    if load_state(run).get('workflow') == 'parallel':
        from pack_parallel import accept_worker
        return accept_worker(run, task_id, attempt, receipt_path)
    def change(state, task):
        _current(state)
        _attempt(task, attempt)
        if any(not _done(state, dep) for dep in task['dependencies']):
            raise FlowError('task dependencies are not current')
        receipt = validate_receipt(state, task, receipt_path)
        task.update(status=receipt['task_status'], receipt=receipt)
        if task['status'] == 'done' and task['role'] in ('style-audit', 'content-review'):
            audit = Path(_read(task['brief']).get('audit_output',
                str(Path(state['run']) / ('work/' + task['role'] + '/learning-style-audit-note.json')))).resolve()
            if any(x['path'] == str(audit) for x in receipt['outputs']):
                previous_audit = state.get('active_audit')
                state['active_audit'] = str(audit)
                precheck = state['actions'].get('precheck')
                if precheck and (previous_audit != str(audit) or precheck.get('audit_sha256') != _sha(audit)):
                    precheck['status'] = 'pending'
        refresh_tasks(state)
        if (state.get('seeded_from') or {}).get('deferred'):
            from pack_seed import carry_deferred
            if carry_deferred(state): refresh_tasks(state)
        write_briefs(state)
    return _task_change(run, task_id, change)


def check_task(run: Path, task_id: str, attempt: str, receipt_path: Path) -> dict:
    """Run accept's validation on a copy of the state; never writes run-status.json."""
    from pack_receipts import validate_receipt
    state = copy.deepcopy(load_state(run))
    task = state['tasks'].get(task_id)
    try:
        if task is None: raise FlowError('unknown task: ' + task_id)
        _current(state)
        _attempt(task, attempt)
        if any(not _done(state, dep) for dep in task['dependencies']):
            raise FlowError('task dependencies are not current')
        if state.get('workflow') == 'parallel':
            from pack_parallel import validate_worker as validate_receipt
        receipt = validate_receipt(state, task, receipt_path)
    except FlowError as exc:
        return dict(status='failed', error_code='validation_failed', reason=str(exc))
    return dict(status='ok', error_code=None, reason=None, task_status=receipt['task_status'])


def release_task(run: Path, task_id: str, attempt: str, reason: str) -> dict:
    def change(state, task):
        if task.get('invalidated_active') and task.get('attempt') == attempt and task['status'] == 'stale':
            task.pop('invalidated_active')
        else:
            _attempt(task, attempt)
        if not isinstance(reason, str) or not reason.strip():
            raise FlowError('release reason required')
        task.setdefault('history', []).append(dict(attempt=attempt, agent_id=task.get('agent_id'), reason=reason))
        task.update(status='pending', attempt=None, agent_id=None, receipt=None)
    return _task_change(run, task_id, change)

# Fixed workflow, not a user-configurable graph. Action runners persist dependencies
# and nonempty verified_files; status alone is never completion evidence.
def _record(state, name):
    return state['tasks'].get(name, state['actions'].get(name, {}))


def _done(state, name):
    return _record(state, name).get('status') == 'done'


def _read(path):
    try:
        value = json.loads(Path(path).read_text(encoding='utf-8'))
        if not isinstance(value, dict): raise ValueError('object required')
        return value
    except (OSError, ValueError) as exc:
        raise FlowError(f'{path}: {exc}') from exc


def quiz_render_resources():
    assets = Path(__file__).resolve().parents[2]/'ec2-concept-check/assets'
    return {(assets/name).resolve() for name in ('review-interaction.css','review-prompt.js','review-interaction.js')}


def _current(state):
    from pack_receipts import cached_sha, verify_receipt_files
    hashes = {}
    stale = []
    for path, digest in state['hashes'].items():
        try:
            if cached_sha(path, hashes) == digest: continue
        except OSError: pass
        stale.append(path)
    state['stale_inputs'] = stale
    records = {**state['tasks'], **state['actions']}
    coordinator = state['tasks'].get('child-coordinator')
    if (state.get('workflow') == 'parallel' and coordinator and coordinator.get('status') == 'needs_fix'
            and not coordinator.get('candidate_digest')):
        # Adopted before coordinator findings entered the ledger: nothing can
        # repair it, so a fresh attempt must resubmit structured findings.
        coordinator['status'] = 'stale'
    for name, record in records.items():
        withheld_review = (name == 'concept-review' and record.get('status') == 'blocked'
                           and (record.get('receipt') or {}).get('status') == 'withheld')
        negative_review = withheld_review or (state.get('workflow') == 'parallel' and record.get('status') == 'needs_fix'
                                              and record.get('candidate_digest'))
        if record.get('status') != 'done' and not negative_review: continue
        if state.get('workflow') == 'parallel' and any(
                _record(state, tid).get('attempt') != version
                for tid, version in record.get('input_version', {}).items()):
            record['status'] = 'stale'
            continue
        evidence = record.get('receipt') if name in state['tasks'] else record
        if state.get('concept_contract') and record['status'] == 'done':
            if name == 'concept-review':
                approval = evidence or {}
                certificate = approval.get('blind_certificate') or {}
                if (not approval.get('quiz_files') or certificate.get('solver_history_version') != BLIND_HISTORY_VERSION
                        or certificate not in approval.get('verified_files', [])):
                    record['status'] = 'stale'
            if name == 'concept-draft':
                frozen = {Path(r['path']).resolve() for r in record.get('source_inputs', [])}
                if not quiz_render_resources() <= frozen:
                    record['status'] = 'stale'
        if not evidence or not evidence.get('verified_files') or verify_receipt_files(evidence, hashes):
            record['status'] = 'stale'
        if state.get('approval_contract') == 1 and name in state['tasks']:
            from pack_approvals import ROLES, review_policy
            role = record['role']
            if role in ROLES:
                proof = evidence or {}
                positive = record['status'] == 'done'
                if proof.get('approval_policy') != review_policy(role) or positive and (
                        not proof.get('target_reviews') or not {'fresh_approvals','reused_approvals'} <= proof.keys()):
                    record['status'] = 'stale'
        if record['status'] != 'stale' and state.get('workflow') == 'parallel' and evidence.get('render_environment'):
            from pack_approvals import environment_current
            manifest = _read(evidence['render_environment']['path'])
            if not environment_current(state, _read(record['brief']), manifest):
                record['status'] = 'stale'
    if stale:
        for task in state['tasks'].values():
            if task.get('status') == 'done': task['status'] = 'stale'
    changed = True
    while changed:
        changed = False
        for record in records.values():
            reviewing_old = (state.get('workflow') == 'parallel' and record.get('candidate_digest')
                             and record['status'] == 'needs_fix')
            if (reviewing_old or record.get('status') in ('done', 'pending', 'claimed', 'running')) and any(
                _record(state, dep).get('status') in ('stale', 'needs_fix') for dep in record.get('dependencies', [])):
                if record['status'] in ('claimed', 'running'):
                    record['invalidated_active'] = True
                record['status'] = 'stale'; changed = True
    if any(r.get('status') == 'stale' for name,r in records.items()
           if not (state.get('concept_contract') and name.startswith('concept-'))) or stale:
        if state['status'] not in ('recovery_required', 'withheld', 'blocked'):
            state['status'] = 'needs_fix'
    if state.get('workflow') == 'parallel' and state.get('active_audit'):
        from pack_findings import current_audit
        if not current_audit(state):
            state.pop('active_audit', None)
    child = state['tasks'].get('child-coordinator')
    if state.get('explain_run') and child and child.get('status') == 'stale':
        state.setdefault('stale_explain_runs', []).append(state['explain_run'])
        state['explain_run'] = None
    return state


def _converted_assets(state):
    """Read only the successful converter's explicit, current output inventory."""
    from manifest import note_name
    from pack_receipts import records
    if state.get('workflow') == 'parallel':
        return state['converted_assets']
    action = state['actions'].get('convert-md', {})
    if action.get('status') != 'done': raise FlowError('current successful convert-md required')
    repo = Path(state['repo']).resolve()
    manifest = _read(Path(state['run']) / 'manifest.json')
    pack = repo / '복습노트' / state['range']
    note = (pack / note_name(manifest)).resolve()
    md = (pack / '.assets' / Path(note_name(manifest)).with_suffix('.md')).resolve()
    figures = (pack / '.assets' / ('figures_' + state['range'])).resolve()
    if not all(p.is_relative_to(pack.resolve()) for p in (note, md, figures)):
        raise FlowError('converter outputs escape pack')
    outputs = records(action.get('outputs', []), [repo])
    evidence = records(action.get('verified_files', []), [repo, Path(state['run']).resolve()])
    actual = {str(p.resolve()) for p in figures.glob('*.svg')}
    expected = {p for p in outputs if Path(p).suffix.lower() == '.svg'}
    if set(outputs) != {str(md), *expected} or actual != expected:
        raise FlowError('converter MD/SVG inventory incomplete or changed')
    if not {str(note), *outputs} <= evidence.keys() or any(evidence[p] != h for p, h in outputs.items()):
        raise FlowError('converter outputs/note lack verified hashes')
    return dict(note={'path': str(note), 'sha256': evidence[str(note)]},
                md={'path': str(md), 'sha256': outputs[str(md)]},
                svgs=[{'path': p, 'sha256': outputs[p]} for p in sorted(expected)])


def _stages(state):
    """Only read dynamic identities after the corresponding producer is accepted."""
    run = Path(state['run'])
    stages = [(1, 'task', [('source-prep', 'source-prep', state['sessions'])])]
    if not _done(state, 'source-prep'): return stages
    source = _read(run / 'source-map.json')
    stages.append((1, 'task', [('stt-' + s['date'], 'stt', [s['date']]) for s in source['sessions']]))
    stages.extend([(2, 'task', [('scope-draft', 'scope-draft', state['sessions'])]),
                   (2, 'task', [('selection', 'selection', state['sessions'])])])
    if not _done(state, 'selection'): return stages
    selected = _read(run / 'work/selection/manifest.json')
    sections = [s['id'] for s in selected['sections']]
    if not sections or len(sections) != len(set(sections)) or any(not re.fullmatch(r'[A-Za-z][A-Za-z0-9-]*', s) for s in sections):
        raise FlowError('invalid section identities')
    stages.append((2, 'task', [('scope-final', 'scope-final', sections)]))
    if not _done(state, 'scope-final'): return stages
    manifest = _read(run / 'manifest.json')
    sections = [s['id'] for s in manifest['sections']]
    if sections != [s['id'] for s in selected['sections']]:
        raise FlowError('scope-final section identities differ from section briefs')
    topics = [t['id'] for s in manifest['sections'] for t in s['topics']]
    stages.append((3, 'task', [('author-' + sid, 'author', [sid]) for sid in sections]))
    def action(phase, name): stages.append((phase, 'action', [(name, '', [])]))
    def task(phase, name, targets): stages.append((phase, 'task', [(name, name, targets)]))
    action(4, 'prepare-pack'); action(4, 'assemble-note')
    if manifest['problems']: action(4, 'build-problems')
    task(5, 'style-audit', topics); action(6, 'precheck')
    task(6, 'content-review', topics)
    task(7, 'browser-qa', topics); action(8, 'convert-md')
    if not _done(state, 'convert-md'): return stages
    converted = _converted_assets(state)
    if converted['svgs']:
        task(8, 'standalone-svg-qa', [x['path'] for x in converted['svgs']])
    if manifest['problems']:
        task(9, 'child-coordinator', [p['id'] for p in manifest['problems']])
        action(9, 'publish-explanation'); action(9, 'build-answers')
        task(9, 'pdf-qa', [p['id'] for p in manifest['problems']])
        action(9, 'publish-answer')
    action(10, 'final-check')
    return stages


def refresh_tasks(state: dict) -> dict:
    """Reconcile current evidence and register only the next fixed stage, in memory."""
    _current(state)
    if state.get('workflow') == 'parallel':
        from pack_graph import refresh
        return refresh(state)
    if _done(state, 'convert-md'):
        converted = _converted_assets(state)
        state['standalone_svg_qa'] = dict(status='required' if converted['svgs'] else 'not_required',
            reason='review every emitted SVG' if converted['svgs'] else 'successful conversion emitted zero SVG',
            md=converted['md'], targets=[x['path'] for x in converted['svgs']])
    previous = []
    for phase, kind, group in _stages(state):
        destination = state['tasks'] if kind == 'task' else state['actions']
        for name, role, targets in group:
            if name not in destination:
                destination[name] = dict(id=name, status='pending', dependencies=list(previous))
                if kind == 'task':
                    destination[name].update(role=role, targets=targets, attempt=None, agent_id=None,
                        receipt=None, brief=str(Path(state['run']) / 'work' / name / 'brief.json'))
            elif destination[name]['status'] in ('pending', 'needs_fix', 'stale') and not destination[name].get('invalidated_active'):
                destination[name]['dependencies'] = list(previous)
                if kind == 'task': destination[name]['targets'] = targets
            if kind == 'task' and role == 'child-coordinator' and not state.get('explain_run'):
                state['explain_run'] = str(Path(state['run']) / 'problem-explain' / str(uuid4()))
        if any(not _done(state, name) for name, _, _ in group):
            state['phase'] = phase
            return state
        previous = [name for name, _, _ in group]
    state['phase'] = 10
    return state


_REFERENCES = {
    'concept-review': [],
    'source-prep': [('execution-guide.md', '1. 범위 파악')],
    'stt': [('stt-summary-prompt.md', '전체')],
    'scope-draft': [('manifest-guide.md', '전체')],
    'selection': [('problem-selection.md', '전체')],
    'scope-final': [('manifest-guide.md', '전체'), ('delegation.md', 'manifest 소유권')],
    'author': [('content-rules.md', '전체'), ('execution-guide.md', '3. 작성')],
    'style-audit': [('review-prompt.md', '개인화 감사'), ('note-rule-applicability.md', '전체')],
    'content-review': [('review-prompt.md', '전체'), ('note-rule-applicability.md', '전체')],
    'browser-qa': [('browser-check.md', '전체')],
    'standalone-svg-qa': [('execution-guide.md', '8. MD 변환'), ('browser-check.md', '전체')],
    'child-coordinator': [('problem-explain-integration.md', '전체')],
    'pdf-qa': [('problem-explain-integration.md', '답안 PDF 렌더 검토 기록')],
}
PROFILE_EXEMPT = ('stt', 'selection', 'scope-final')
# Under style_brief_contract these roles neither read nor freeze the profile or any style slice.
STYLE_BRIEF_EXEMPT: tuple[str, ...] = ('source-prep', 'stt', 'scope-draft', 'selection', 'scope-final',
                                       'browser-qa', 'pdf-qa', 'concept-review', 'child-coordinator')
_COMMON_SECTIONS = ['기본 근사와 회로 표기', '전압이득의 계산 순서', '확정한 문제 해설 형식',
                    '본문과 페이지 요약의 계약', '수치 표시', 'HTML 가독성 생성·검사']


def _inputs(state, task):
    paths = set(state['hashes'])
    ancestors = set()
    def visit(name):
        if name in ancestors: return
        ancestors.add(name)
        for dep in _record(state, name).get('dependencies', []): visit(dep)
    for dep in task['dependencies']: visit(dep)
    for name in ancestors:
        record = _record(state, name)
        if record.get('status') != 'done': continue
        if name in state['tasks']:
            receipt = record.get('receipt') or {}
            evidence = receipt.get('verified_files', []) if record.get('role') == 'source-prep' else receipt.get('outputs', [])
        else:
            evidence = record.get('verified_files', [])
        for item in evidence:
            # Canonical audit is a machine staging copy. Reviewers freeze the
            # immutable active producer audit instead of this replaceable copy.
            if Path(item['path']) == Path(state['run']) / 'learning-style-audit.json': continue
            paths.add(item['path'])
    if state.get('active_audit') and task['role'] in ('content-review', 'browser-qa', 'child-coordinator', 'pdf-qa'):
        paths.add(state['active_audit'])
    return [{'path': p, 'sha256': _sha(Path(p))} for p in sorted(paths)]


def write_briefs(state: dict) -> None:
    """Called in init/accept/fix/action write transactions; never from next/status."""
    if state.get('workflow') == 'parallel':
        return  # Parallel briefs freeze the claimed attempt and its inputs together.
    from pack_receipts import ROLE_OUTPUTS, standalone_screenshots
    from pack_seed import attach_redo
    run, repo = Path(state['run']), Path(state['repo'])
    for tid in (state.get('seeded_from') or {}).get('redo', []): attach_redo(state, tid)
    skill = repo / '.claude/skills/ec2-review-pack'
    for task in state['tasks'].values():
        if task.get('invalidated_active') or task['status'] not in ('pending', 'needs_fix', 'stale') or any(not _done(state, d) for d in task['dependencies']): continue
        # Only scheduler-owned briefs; imported test/custom tasks retain their contract.
        brief_path = run / 'work' / task['id'] / 'brief.json'
        if Path(task['brief']) != brief_path: continue
        role = task['role']
        outputs = sorted({str(run / pattern.format(target=target)) for pattern in ROLE_OUTPUTS[role] for target in task['targets']})
        if role in ('style-audit', 'content-review'):
            previous_outputs = {x['path'] for x in (task.get('receipt') or {}).get('outputs', [])}
            if not task.get('audit_output') or task['audit_output'] in previous_outputs:
                task['audit_output'] = str(run / 'work' / role / 'audits' / str(uuid4()) / 'learning-style-audit-note.json')
            outputs = [task['audit_output']]
        refs = [{'path': str(skill / 'references' / name), 'sections': [section]} for name, section in _REFERENCES[role]]
        refs.append({'path': str(skill / 'references/delegation.md'), 'sections': ['전체']})
        if role in ('author', 'style-audit', 'content-review'):
            refs.append({'path': str(skill / 'references/execution-guide.md'), 'sections': _COMMON_SECTIONS})
        snapshot = _read(run / 'learning-style.json')
        data = dict(task_id=task['id'], run_id=state['run_id'], python=sys.executable, attempt=None, role=role, range=state['range'],
            repo=str(repo), run=str(run), skill=str(skill), profile=str(repo / snapshot['path']),
            profile_read='전체 필수', snapshot=str(run / 'learning-style.json'), references=refs,
            targets=task['targets'], inputs=_inputs(state, task), allowed_outputs=outputs,
            allowed_output_roots=[str(run / 'work' / task['id'])],
            report=str(run / 'work' / task['id'] / 'report.md'), receipt=str(run / 'work' / task['id'] / 'receipt.json'),
            return_limit=800, request_paths=task.get('request_paths', []),
            constraints=['원본 읽기 전용; RUN/repo 링크도 예외 없음', '실제 검토 없이 pass 생성 금지',
                         '1920×1080 하단 180px 자막 여백; PDF 16:9', '렌더 오류로 문항 교체 금지',
                         'done/ready-for-publish receipt는 unresolved=[]; 비차단 메모는 report에만',
                         '모든 경로 문자열은 NFC; run_id·attempt는 이 브리프 값만 사용',
                         'Write 도구가 막히면 Bash heredoc으로 report 작성; 반환 전 task check 실행'])
        if role in ('style-audit', 'content-review'): data['audit_output'] = task['audit_output']
        if role == 'selection': data['manifest'] = str(run / 'work/scope-draft/manifest.json')
        elif role == 'scope-final': data['manifest'] = str(run / 'work/selection/manifest.json')
        elif role in ('author', 'style-audit', 'content-review', 'browser-qa', 'child-coordinator', 'pdf-qa'):
            data['manifest'] = str(run / 'manifest.json')
        if role == 'author': data['section_brief'] = str(run / 'briefs' / (task['targets'][0] + '.json'))
        if role in ('content-review', 'browser-qa'): data['audit'] = state.get('active_audit')
        if role == 'browser-qa': data['allowed_output_roots'].append(str(run / 'work/browser'))
        if role == 'standalone-svg-qa':
            converted = _converted_assets(state)
            data['converted_assets'] = converted
            data['manifest'] = str(run / 'manifest.json')
            data['svg_screenshots'] = standalone_screenshots(run, task['targets'])
            data['allowed_outputs'].extend(data['svg_screenshots'].values())
            data['coverage_contract'] = 'counts.targets는 실제 검토한 SVG 절대 경로 배열이며 brief.targets와 중복 없이 정확히 같은 집합이어야 한다.'
            data['inspection_criteria'] = [
                'PROFILE 전체와 NOTATION-01/CIRCUIT-02를 읽고 MD가 참조하는 각 SVG를 독립 문서로 직접 연다.',
                'HTML CSS에 의존하지 않는 실제 Pretendard 600 정체 face, native text/tspan 첨자(기본 78%), 폰트 로딩을 확인한다.',
                '라이트/다크 가시성, 노드·전압 색, 출력/시험 접속 배치, 라벨 간격·겹침·클리핑을 실제 화면에서 확인한다.',
                '각 SVG의 지정 PNG를 남기고 report.json/report.md에 대상 경로·해시·사용 face·검사 결과·미해결을 기록한다.',
                '발행 MD/SVG/노트는 읽기 전용. 결함은 기존 작성자 수정과 재변환 후 재검토하며 machine_browser 공통 예산을 따른다.']
        if role == 'pdf-qa':
            data['report'] = str(run / 'answer-review.md')
            data['allowed_output_roots'].append(str(run / 'answer-pages'))
            for field in ('answer_pdf', 'answer_overlay'):
                path = Path(state.get(field, ''))
                if not path.is_absolute() or not path.resolve().is_relative_to(run) or not path.is_file():
                    raise FlowError('PDF action must record an actual RUN ' + field)
            data['pdf'] = state['answer_pdf']
            data['overlay'] = state['answer_overlay']
        if role == 'child-coordinator':
            data['explain_run'] = state['explain_run']
            data['allowed_output_roots'].append(state['explain_run'])
            data['leaf_contract'] = '메인+조정자+가용 leaf, 중첩 조정자 금지; 독립 검산자·내용 리뷰어 분리'
        owner = _owner(state, task)
        if owner != 'workers':
            data['inspection_request'] = dict(owner=owner, targets=task['targets'],
                instruction='메인이 실제 전체 토픽/화면/PDF 페이지를 검토하고 기존 검토 근거와 receipt를 제출한다. 미실시는 blocked.')
        brief_path.parent.mkdir(parents=True, exist_ok=True)
        # Avoid touching an identical brief on unrelated acceptance.
        if not brief_path.exists() or _read(brief_path) != data: _atomic_json(brief_path, data)


def _owner(state, task):
    if task['role'] in ('browser-qa', 'standalone-svg-qa', 'concept-review'): return state['capabilities']['browser_owner']
    if task['role'] == 'pdf-qa': return state['capabilities']['pdf_owner']
    return 'workers'


def _current_quiz_files(result, state, public):
    from pack_parallel import output
    from pack_paths import checked_file
    manifest = _read(output(state, 'scope-final', 'manifest.json'))
    stem = f"확인문제_{state['range']}_{manifest['slug']}"
    html = checked_file(public, stem + '.html')
    bundle = checked_file(public, '.pack/자료_' + stem)
    physical = {str(html), *(str(path) for path in bundle.rglob('*') if path.is_file())}
    if set(result.get('files', {})) != physical:
        return False
    binding = _read(checked_file(bundle, 'binding.json'))
    source = _read(checked_file(bundle, 'source.json'))
    logical = binding.get('logical_inputs')
    if not logical or binding != dict(parent_run=state['run'], parent_attempt=result['attempt'],
                                       logical_inputs=source.get('logical_inputs')):
        return False
    from pack_publication import registered_quiz_inventory
    if not registered_quiz_inventory(public, html, bundle, receipt=result):
        return False
    worker = _record(state, 'concept-review')
    expected = {str(Path(worker['attempt_dir'])/'quiz'/name):value
                for name,value in worker['receipt'].get('quiz_files', {}).items()}
    if not expected or result.get('reviewed_files') != expected:
        return False
    original = result.get('reviewed_files', {})
    if not original or any(_sha(Path(p)) != h for p,h in {**source['inputs'], **original}.items()):
        return False
    return all(_sha(checked_file(public, key[5:])) == value for key,value in logical.items() if key.startswith('pack/'))


def concept_progress(state):
    result = concept_check_result(state)
    if result or not state.get('concept_check_enabled') or state['status'] != 'complete':
        return result
    if state.get('concept_contract'):
        for name in ('concept-draft', 'concept-review', 'concept-publish'):
            row = _record(state, name)
            if row.get('status') != 'done':
                detail = row.get('detail') or (row.get('receipt') or {}).get('unresolved')
                return dict(status='pending', task=name, reason=detail or row.get('status', 'pending'))
    return dict(status='pending')


def current_concept_parent(state):
    if not state.get('concept_check_enabled') or state['status'] != 'complete' or not _done(state, 'final-check'):
        return False
    if not state.get('concept_contract'):
        return True
    from pack_findings import current_audit
    from pack_publication import current_parent_publication
    public = Path(state['repo'])/'복습노트'/state['range']
    journal = state.get('publication', {}).get('journal')
    return (journal and _done(state, 'publish-pack') and current_audit(state)
            and _record(state, 'publish-pack')['attempt'] == _record(state, 'final-check')['attempt']
            and current_parent_publication(public, journal))


def withheld_quiz_review(state):
    from pack_receipts import verify_receipt_files
    review = _record(state, 'concept-review')
    receipt = review.get('receipt') or {}
    if (review.get('status') == 'blocked' and receipt.get('status') == 'withheld' and receipt.get('unresolved')
            and receipt.get('verified_files') and not verify_receipt_files(receipt)
            and all(_done(state, key) and _record(state, key)['attempt'] == attempt
                    for key,attempt in review['input_version'].items())):
        return dict(status='withheld', range=state['range'], attempt=_record(state, 'final-check')['attempt'],
                    reason=', '.join(map(str, receipt['unresolved'])), review_attempt=review['attempt'])


def concept_check_result(state):
    if not current_concept_parent(state):
        return None
    withheld = withheld_quiz_review(state) if state.get('concept_contract') else None
    receipt = Path(state['run']) / 'concept-check-result.json'
    try:
        result = _read(receipt)
        if (result.get('range'), result.get('attempt')) != (state['range'], state['actions']['final-check'].get('attempt')):
            return withheld
        if state.get('concept_contract'):
            public = Path(state['repo'])/'복습노트'/state['range']
            if result.get('status') == 'published':
                if not result.get('review_attempt') or not result.get('action_attempt'):
                    return withheld
                review = _record(state, 'concept-review')
                if result.get('review_attempt') and (review.get('status') != 'done' or
                        review.get('attempt') != result['review_attempt']):
                    return withheld
                action = _record(state, 'concept-publish')
                if result.get('action_attempt') and (action.get('status') != 'done' or
                        action.get('attempt') != result['action_attempt']):
                    return withheld
                if not _current_quiz_files(result, state, public):
                    return withheld
        if result.get('status') == 'withheld' and result.get('reason'):
            return result
        files = result.get('files', {})
        if result.get('status') == 'published' and isinstance(files, dict) and files and all(
            within(Path(path).resolve(), Path(state['repo']) / '복습노트' / state['range']) and _sha(Path(path)) == digest
            for path, digest in files.items()
        ):
            return result
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return withheld


def next_work(run: Path, *, slots: int) -> dict:
    if type(slots) is not int or slots < 0: raise FlowError('slots must be a nonnegative integer')
    state = inspect_state(run)
    if state.get('workflow') == 'parallel' and (not _done(state, 'final-check') or
            (state.get('concept_contract') and concept_check_result(state) is None)):
        from pack_graph import ready_work
        return ready_work(state, slots=slots)
    def result(kind, tasks=None, action=None, reason=''):
        return dict(kind=kind, tasks=tasks or [], action=action, reason=reason)
    if state['status'] == 'recovery_required': return result('recover', reason='interrupted mutation requires recovery')
    if state['stale_inputs']: return result('blocked', reason='frozen source/profile changed; explicit correction required')
    for _, kind, group in (() if state.get('workflow') == 'parallel' else _stages(state)):
        unfinished = [_record(state, name) for name, _, _ in group if not _done(state, name)]
        if not unfinished: continue
        if not all(unfinished): return result('blocked', reason='stage not materialized; finish preceding write transaction')
        if any(t['status'] == 'blocked' for t in unfinished): return result('blocked', unfinished if kind == 'task' else [], reason='required work blocked')
        if kind == 'action':
            if unfinished[0].get('invalidated_active'):
                return result('wait', reason='invalidated active machine action requires explicit reconciliation')
            if unfinished[0]['status'] in ('running', 'claimed'):
                return result('wait', reason='machine action already running')
            return result('run', action=group[0][0], reason='required machine action')
        ready = [t for t in unfinished if not t.get('invalidated_active') and t['status'] in ('pending', 'needs_fix', 'stale') and all(_done(state, d) for d in t['dependencies'])]
        if not ready: return result('wait', reason='waiting for active attempts or predecessors')
        owner = _owner(state, ready[0])
        if owner == 'unavailable': return result('blocked', ready, reason='actual inspection capability unavailable')
        if owner == 'main': return result('review_locally', ready, reason='main must perform actual review from brief')
        if slots == 0: return result('wait', reason='no worker slots available')
        return result('dispatch', ready[:slots], reason='claim before dispatch')
    if state.get('concept_check_enabled') and state['status'] == 'complete' and concept_check_result(state) is None:
        return dict(result('concept_check', reason='final check current; invoke ec2-concept-check'),
                    range=state['range'], parent_run=state['run'])
    return result('report', reason='final check current; generate final report')


def request_fixes(run: Path, request_path: Path) -> dict:
    run, request_path = Path(run).resolve(), Path(request_path).resolve()
    if not request_path.is_relative_to(run): raise FlowError('fix request must be inside RUN')
    request = _read(request_path)
    state = load_state(run)
    if state.get('workflow') == 'parallel':
        from pack_parallel import transact
        from pack_findings import apply_request
        return transact(run, lambda s: apply_request(s, request))
    def change(s):
        category, rid, items = request.get('category'), request.get('id'), request.get('items')
        if category not in ('content', 'machine_browser') or not isinstance(rid, str) or not rid or not isinstance(items, list) or not items:
            raise FlowError('invalid fix request')
        prior = s.setdefault('fix_requests', {})
        if rid in prior:
            if prior[rid] != request: raise FlowError('fix request ID reused with different content')
            return s
        maximum = _fix_limit(s, category)
        if s['fix_rounds'][category] >= maximum: raise FlowError('shared fix budget exhausted')
        seen = set()
        _current(s)
        if category == 'content': _require_finding_coverage(s, run, request)
        if any(item.get('task_id') == 'standalone-svg-qa' for item in items) and (
                s.get('explain_run') or s.get('stale_explain_runs')
                or s['tasks'].get('child-coordinator', {}).get('attempt')):
            raise FlowError('SVG reconversion requires parent re-review after child allocation')
        for item in items:
            tid = item.get('task_id'); path = Path(item.get('request_path', '')).resolve()
            if tid not in s['tasks'] or tid in seen or not path.is_relative_to(run) or not path.is_file():
                raise FlowError('invalid fix target/request path')
            seen.add(tid); task = s['tasks'][tid]
            if task.get('invalidated_active') or task['status'] in ('claimed', 'running'): raise FlowError('release active attempt before requesting fixes')
            task.setdefault('history', []).append(dict(attempt=task.get('attempt'), agent_id=task.get('agent_id'), receipt=task.get('receipt'), reason='fix ' + rid))
            task.update(status='needs_fix', attempt=None, receipt=None, agent_id=None)
            task.pop('audit_output', None)
            task.setdefault('request_paths', []).append(str(path))
        build = s['actions'].get('build-answers')
        if 'pdf-qa' in seen and build and build.get('status') == 'done':
            # The PDF reviewer's fix lands in the template/overlay; the RUN answer PDF must be rebuilt.
            build.setdefault('history', []).append(dict({k: v for k, v in build.items() if k != 'history'}, reason='fix ' + rid))
            build['status'] = 'stale'
        conversion = s['actions'].get('convert-md')
        if 'standalone-svg-qa' in seen and conversion and conversion.get('status') == 'done':
            conversion.setdefault('history', []).append(dict(
                {k: v for k, v in conversion.items() if k != 'history'}, reason='fix ' + rid))
            conversion['status'] = 'stale'
        s['fix_rounds'][category] += 1; prior[rid] = request
        refresh_tasks(s); write_briefs(s)
        return s
    return update_state(run, state['revision'], change)


def _require_finding_coverage(state: dict, run: Path, request: dict) -> None:
    """The one content round must reach every audit finding's owner, or waive it."""
    from pack_findings import blocking_findings, owner_of
    waived = request.get('waived', [])
    if not isinstance(waived, list) or not all(isinstance(w, dict) and isinstance(w.get('id'), str)
            and isinstance(w.get('reason'), str) and w['reason'].strip() for w in waived):
        raise FlowError('waived must be [{"id", "reason"}] with a nonempty reason')
    manifest = next((run / name for name in ('manifest.json', 'work/selection/manifest.json',
                     'work/scope-draft/manifest.json') if (run / name).is_file()), None)
    manifest = _read(manifest) if manifest else {}
    requested = {item.get('task_id') for item in request['items'] if isinstance(item, dict)}
    skipped = {w['id'] for w in waived}
    missing = []
    for task in state['tasks'].values():
        report = (task.get('receipt') or {}).get('report')
        if task['role'] not in ('style-audit', 'content-review') or task['status'] != 'needs_fix' or not report: continue
        if not Path(report).is_file(): continue
        for _, item_id in blocking_findings(Path(report)):
            owner = owner_of(item_id, manifest)
            if item_id not in skipped and owner not in requested:
                missing.append(f'{item_id}→{owner}')
    if missing:
        raise FlowError('content fix misses findings: ' + ', '.join(dict.fromkeys(missing)))


def authorize_extra_fix(run: Path, authorization_path: Path) -> dict:
    """Main records an explicit user grant; local evidence is not authentication."""
    run = Path(run).resolve()
    authorization_path = Path(authorization_path)
    if not authorization_path.is_absolute(): raise FlowError('absolute authorization path required')
    try:
        authorization = _read(authorization_path)
    except (OSError, ValueError) as exc:
        raise FlowError('authorization file missing/invalid: ' + str(exc)) from exc
    state = load_state(run)
    if state.get('workflow') == 'parallel':
        raise FlowError('extra-round authorization belongs to legacy RUNs')
    def change(s):
        _check_extra_authorization(authorization, s)
        if 'extra_fix_authorization' in s: raise FlowError('one extra round already authorized')
        canonical = run / 'authorizations/machine-browser-extra.json'
        if not canonical.resolve().is_relative_to(run): raise FlowError('authorization path outside RUN')
        canonical.parent.mkdir(parents=True, exist_ok=True)
        # Reuse only identical evidence left by interruption before state commit.
        if canonical.exists():
            if _read(canonical) != authorization: raise FlowError('immutable authorization file already exists')
        else: _atomic_json(canonical, authorization)
        s['extra_fix_authorization'] = dict(path=str(canonical), sha256=_sha(canonical))
        return s
    return update_state(run, state['revision'], change)
