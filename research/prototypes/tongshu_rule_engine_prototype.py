"""Research-only, source-neutral Tong Shu rule evaluator prototype.

No historical rule values are bundled here. Rule records must be supplied by a
separately verified transcription pipeline before this engine can be integrated.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import FrozenSet, Iterable, Mapping, Sequence


class Outcome(str, Enum):
    YI = "YI"
    JI = "JI"
    NEITHER = "NEITHER"
    CONDITIONAL = "CONDITIONAL"
    CONFLICT_REVIEW = "CONFLICT_REVIEW"
    UNCLASSIFIED = "UNCLASSIFIED"


class Verification(str, Enum):
    VERIFIED = "VERIFIED"
    PROVISIONAL = "PROVISIONAL"
    REJECTED = "REJECTED"


@dataclass(frozen=True)
class Rule:
    rule_id: str
    activity_id: str
    outcome: Outcome
    required_signals: FrozenSet[str] = frozenset()
    forbidden_signals: FrozenSet[str] = frozenset()
    priority: int = 0
    verification: Verification = Verification.PROVISIONAL
    enabled: bool = False
    source_locator: str = ""

    def __post_init__(self) -> None:
        if not self.rule_id.strip() or not self.activity_id.strip():
            raise ValueError("rule_id and activity_id are required")
        if self.required_signals & self.forbidden_signals:
            raise ValueError("a signal cannot be both required and forbidden")
        if self.outcome in (Outcome.UNCLASSIFIED, Outcome.CONFLICT_REVIEW):
            raise ValueError("these are evaluator results, not source rule outcomes")


@dataclass(frozen=True)
class Evaluation:
    outcome: Outcome
    matched_rule_ids: tuple[str, ...] = ()
    ignored_rule_ids: tuple[str, ...] = ()
    explanation: str = ""


def evaluate_activity(
    activity_id: str,
    observed_signals: Iterable[str],
    rules: Sequence[Rule],
) -> Evaluation:
    """Evaluate only enabled, independently verified, applicable source rules.

    Higher explicit priority wins. At the highest matching priority:
    - a single distinct outcome is returned;
    - conflicting outcomes return CONFLICT_REVIEW;
    - NEITHER is preserved as a first-class outcome.
    No matching admissible rule returns UNCLASSIFIED.
    """
    signals = frozenset(observed_signals)
    ignored = tuple(
        r.rule_id for r in rules
        if r.activity_id == activity_id
        and (not r.enabled or r.verification is not Verification.VERIFIED)
    )
    candidates = [
        r for r in rules
        if r.activity_id == activity_id
        and r.enabled
        and r.verification is Verification.VERIFIED
        and r.required_signals <= signals
        and not (r.forbidden_signals & signals)
    ]
    if not candidates:
        return Evaluation(
            Outcome.UNCLASSIFIED, ignored_rule_ids=ignored,
            explanation="No enabled, verified rule matched this activity and signal set.",
        )
    top_priority = max(r.priority for r in candidates)
    top = [r for r in candidates if r.priority == top_priority]
    outcomes = {r.outcome for r in top}
    ids = tuple(sorted(r.rule_id for r in top))
    if len(outcomes) != 1:
        return Evaluation(
            Outcome.CONFLICT_REVIEW, ids, ignored,
            "Top-priority verified rules disagree; manual review is required.",
        )
    outcome = next(iter(outcomes))
    return Evaluation(
        outcome, ids, ignored,
        f"Resolved by {len(top)} verified rule(s) at priority {top_priority}.",
    )


def validate_rule_set(rules: Sequence[Rule]) -> tuple[str, ...]:
    """Return deterministic validation errors without activating any rule."""
    errors: list[str] = []
    seen: set[str] = set()
    for rule in rules:
        if rule.rule_id in seen:
            errors.append(f"duplicate rule_id: {rule.rule_id}")
        seen.add(rule.rule_id)
        if rule.enabled and rule.verification is not Verification.VERIFIED:
            errors.append(f"enabled rule is not verified: {rule.rule_id}")
        if rule.enabled and not rule.source_locator.strip():
            errors.append(f"enabled rule has no source locator: {rule.rule_id}")
    return tuple(errors)
