"""Strict JSON rule-record loader for the research-only Tong Shu prototype.

The loader validates structure and provenance; it does not certify historical
correctness. Imported records remain disabled unless independently reviewed.
"""
from __future__ import annotations
import json
from typing import Any, Iterable
from research.prototypes.tongshu_rule_engine_prototype import Outcome, Rule, Verification, validate_rule_set

_ALLOWED = {
    "rule_id", "activity_id", "outcome", "required_signals",
    "forbidden_signals", "priority", "verification", "enabled", "source_locator",
}

class RuleImportError(ValueError):
    pass

def rule_from_mapping(record: dict[str, Any]) -> Rule:
    if not isinstance(record, dict):
        raise RuleImportError("each rule record must be a JSON object")
    unknown = set(record) - _ALLOWED
    missing = {"rule_id", "activity_id", "outcome"} - set(record)
    if unknown:
        raise RuleImportError(f"unknown fields: {', '.join(sorted(unknown))}")
    if missing:
        raise RuleImportError(f"missing fields: {', '.join(sorted(missing))}")
    for key in ("rule_id", "activity_id"):
        if not isinstance(record[key], str) or not record[key].strip():
            raise RuleImportError(f"{key} must be a non-empty string")
    for key in ("required_signals", "forbidden_signals"):
        value = record.get(key, [])
        if not isinstance(value, list) or any(not isinstance(x, str) or not x.strip() for x in value):
            raise RuleImportError(f"{key} must be an array of non-empty strings")
        if len(value) != len(set(value)):
            raise RuleImportError(f"{key} must not contain duplicates")
    priority = record.get("priority", 0)
    if type(priority) is not int:
        raise RuleImportError("priority must be an integer")
    enabled = record.get("enabled", False)
    if type(enabled) is not bool:
        raise RuleImportError("enabled must be a boolean")
    locator = record.get("source_locator", "")
    if not isinstance(locator, str):
        raise RuleImportError("source_locator must be a string")
    try:
        rule = Rule(
            rule_id=record["rule_id"], activity_id=record["activity_id"],
            outcome=Outcome(record["outcome"]),
            required_signals=frozenset(record.get("required_signals", [])),
            forbidden_signals=frozenset(record.get("forbidden_signals", [])),
            priority=priority,
            verification=Verification(record.get("verification", "PROVISIONAL")),
            enabled=enabled, source_locator=locator,
        )
    except (ValueError, TypeError) as exc:
        raise RuleImportError(str(exc)) from exc
    errors = validate_rule_set([rule])
    if errors:
        raise RuleImportError("; ".join(errors))
    return rule

def load_rule_json(text: str) -> tuple[Rule, ...]:
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise RuleImportError(f"invalid JSON: {exc.msg}") from exc
    if not isinstance(payload, list):
        raise RuleImportError("top-level JSON value must be an array")
    rules = tuple(rule_from_mapping(item) for item in payload)
    errors = validate_rule_set(rules)
    if errors:
        raise RuleImportError("; ".join(errors))
    ids = [rule.rule_id for rule in rules]
    if len(ids) != len(set(ids)):
        raise RuleImportError("duplicate rule_id values in import")
    return rules
