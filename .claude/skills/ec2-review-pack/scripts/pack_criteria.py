"""Reviewer criterion proposals and the user's decisions on them.

Reviewers never adjudicate measured numbers themselves. A review receipt may carry
`proposals`: a measurement that disagrees with the screen (`probe-gap`) or a numeric rule
the layout probe does not measure yet (`new-criterion`). Proposals merge per RUN by
(kind, rule, metric). Until each has a recorded decision, publish-pack is blocked.
"""
from __future__ import annotations

import hashlib

import pack_flow as f

PROPOSAL_KINDS = ('probe-gap', 'new-criterion')
PROPOSAL_FIELDS = frozenset({'kind', 'rule', 'metric', 'observed', 'proposed', 'targets', 'evidence'})


def proposal_id(kind: str, rule: str, metric: str) -> str:
    return 'prop-' + hashlib.sha1(f'{kind}|{rule}|{metric}'.encode('utf-8')).hexdigest()[:12]


def _text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def check_proposals(task: dict, proposals: object) -> list[dict]:
    """Validate a receipt's proposals; only review roles may send any."""
    import pack_findings as findings
    if proposals is None or proposals == []:
        return []
    if task.get('role') not in findings.LEDGER_REVIEWS:
        raise f.FlowError('proposals only from review roles')
    if not isinstance(proposals, list):
        raise f.FlowError('invalid criterion proposal')
    for item in proposals:
        if (not isinstance(item, dict) or set(item) != PROPOSAL_FIELDS or item['kind'] not in PROPOSAL_KINDS
                or not all(_text(item[k]) for k in PROPOSAL_FIELDS - {'targets'})
                or not isinstance(item['targets'], list) or not item['targets']
                or not all(_text(t) for t in item['targets'])):
            raise f.FlowError('invalid criterion proposal')
    return proposals


def record_proposals(state: dict, task: dict, receipt: dict) -> None:
    table = state.setdefault('criterion_proposals', {})
    for item in receipt.get('proposals', []) or []:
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
