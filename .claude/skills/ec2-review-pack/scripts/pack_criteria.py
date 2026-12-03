"""Reviewer criterion proposals and the user's decisions on them.

Reviewers never adjudicate measured numbers themselves. A review receipt may carry
`proposals`: a measurement that disagrees with the screen (`probe-gap`) or a numeric rule
the layout probe does not measure yet (`new-criterion`). Proposals merge per RUN by
(kind, rule, metric). Until each has a recorded decision, publish-pack is blocked.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import re

import pack_flow as f

PROPOSAL_KINDS = ('probe-gap', 'new-criterion')
PROPOSAL_FIELDS = frozenset({'kind', 'rule', 'metric', 'observed', 'proposed', 'targets', 'evidence'})
# layout_policy keys a RUN can change; a probe-gap names the one whose measurement it disputes.
_POLICY_NUMBERS = frozenset({'wire_em', 'loc_em', 'own_em', 'own_arrow_em', 'foreign_em', 'overlap_em', 'ambiguous_em'})


def proposal_id(kind: str, rule: str, metric: str) -> str:
    return 'prop-' + hashlib.sha1(f'{kind}|{rule}|{metric}'.encode('utf-8')).hexdigest()[:12]


def _text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def check_proposals(task: dict, proposals: object, *, state: dict | None = None) -> list[dict]:
    """Validate a receipt's proposals; only review roles of a layout_contract RUN may send any."""
    import pack_findings as findings
    if proposals is None or proposals == []:
        return []
    if task.get('role') not in findings.LEDGER_REVIEWS:
        raise f.FlowError('proposals only from review roles')
    if state is not None and not state.get('layout_contract'):
        raise f.FlowError('proposals need a layout_contract RUN; report label spacing as findings')
    if not isinstance(proposals, list):
        raise f.FlowError('invalid criterion proposal')
    for item in proposals:
        if (not isinstance(item, dict) or set(item) != PROPOSAL_FIELDS or item['kind'] not in PROPOSAL_KINDS
                or not all(_text(item[k]) for k in PROPOSAL_FIELDS - {'targets'})
                or not isinstance(item['targets'], list) or not item['targets']
                or not all(_text(t) for t in item['targets'])
                or (item['kind'] == 'probe-gap' and item['metric'] not in _POLICY_NUMBERS)):
            raise f.FlowError('invalid criterion proposal')
    return proposals


def record_proposals(state: dict, task: dict, receipt: dict) -> None:
    items = receipt.get('proposals') or []
    if not items:
        return  # RUNs that never receive a proposal keep their state unchanged
    table = state.setdefault('criterion_proposals', {})
    for item in items:
        pid = proposal_id(item['kind'], item['rule'], item['metric'])
        row = table.setdefault(pid, dict(id=pid, kind=item['kind'], rule=item['rule'], metric=item['metric'],
                                         targets=[], observations=[], decision=None))
        row['targets'] = sorted(set(row['targets']) | set(item['targets']))
        row['observations'].append(dict(review_id=task['id'], attempt=receipt.get('attempt', task.get('attempt')),
                                        observed=item['observed'], proposed=item['proposed'],
                                        evidence=item['evidence']))


def undecided(state: dict) -> list[str]:
    """Proposals without any recorded decision; a deferral counts as decided."""
    return sorted(pid for pid, row in state.get('criterion_proposals', {}).items() if row.get('decision') is None)


DECISION_FIELDS = frozenset({'schema_version', 'id', 'run_id', 'proposal_id', 'decision', 'scope', 'value',
                             'approved_by', 'human_request', 'request_ref', 'reason'})
DECISIONS = ('adopt', 'reject', 'defer')
SCOPES = ('run', 'skill')
_SAFE_ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$')


def _check_decision(data: object, state: dict) -> None:
    if (not isinstance(data, dict) or set(data) != DECISION_FIELDS
            or type(data['schema_version']) is not int or data['schema_version'] != 1
            or data['run_id'] != state['run_id'] or data['approved_by'] != 'user'
            or data['decision'] not in DECISIONS or data['scope'] not in SCOPES
            or any(not _text(data[k]) for k in ('id', 'proposal_id', 'human_request', 'request_ref', 'reason'))
            or not _SAFE_ID.match(data['id'])):
        raise f.FlowError('invalid explicit user criterion decision')


def _adopt_value(data: dict, row: dict, state: dict):
    """The new policy value for adopt+run; None for every other decision."""
    if not (data['decision'] == 'adopt' and data['scope'] == 'run'):
        if data['value'] is not None:
            raise f.FlowError('value is only for adopt with scope run')
        return None
    if row['metric'] not in _POLICY_NUMBERS or row['metric'] not in (state.get('layout_policy') or {}):
        raise f.FlowError('adopt for this RUN needs a measured layout_policy metric: ' + row['metric'])
    value = data['value']
    if type(value) not in (int, float) or not 0 < value <= 2:
        raise f.FlowError('adopted value must be a number in (0, 2]')
    return value


def decide_criterion(run: Path, decision_path: Path) -> dict:
    """Record the user's decision on one proposal; only main writes it, from the user's own answer."""
    run = Path(run).resolve()
    decision_path = Path(decision_path)
    if not decision_path.is_absolute():
        raise f.FlowError('absolute decision path required')
    try:
        data = f._read(decision_path)
    except (OSError, ValueError) as exc:
        raise f.FlowError('decision file missing/invalid: ' + str(exc)) from exc
    state = f.load_state(run)

    def change(s):
        _check_decision(data, s)
        if s.get('status') == 'complete':
            raise f.FlowError('RUN is complete; criterion decisions are closed')
        row = s.get('criterion_proposals', {}).get(data['proposal_id'])
        if row is None:
            raise f.FlowError('unknown criterion proposal: ' + data['proposal_id'])
        decisions = s.setdefault('criterion_decisions', {})
        canonical = run / 'criteria' / (data['id'] + '.json')
        if data['id'] in decisions:
            if not canonical.is_file() or f._read(canonical) != data:
                raise f.FlowError('decision id already used with different content')
            return s  # the same decision delivered again
        previous = row.get('decision')
        if previous is not None and decisions[previous]['decision'] != 'defer':
            raise f.FlowError('criterion proposal already decided: ' + data['proposal_id'])
        value = _adopt_value(data, row, s)
        canonical.parent.mkdir(parents=True, exist_ok=True)
        # Reuse only identical evidence left by an interruption before the state commit.
        if canonical.exists():
            if f._read(canonical) != data:
                raise f.FlowError('immutable decision file already exists')
        else:
            f._atomic_json(canonical, data)
        decisions[data['id']] = dict(path=str(canonical), sha256=f._sha(canonical), proposal_id=data['proposal_id'],
                                     decision=data['decision'], scope=data['scope'], value=value)
        row['decision'] = data['id']
        if value is not None:
            s['layout_policy'][row['metric']] = value
            if 'structural-precheck' in s.get('actions', {}):
                s['actions']['structural-precheck']['status'] = 'stale'
            f.refresh_tasks(s)
        return s

    return f.update_state(run, state['revision'], change)


def list_criteria(run: Path) -> dict:
    """Read-only view: proposals, recorded decisions and the RUN's current layout policy."""
    state = f.load_state(Path(run).resolve())
    return dict(proposals=state.get('criterion_proposals', {}), decisions=state.get('criterion_decisions', {}),
                layout_policy=state.get('layout_policy'))
