import unittest

from research.prototypes.tongshu_rule_engine_prototype import (
    Evaluation,
    Outcome,
    Rule,
    Verification,
    evaluate_activity,
    validate_rule_set,
)


class RuleEvaluationTests(unittest.TestCase):
    def rule(self, rule_id, outcome, *, priority=0, required=(), forbidden=(),
             verification=Verification.VERIFIED, enabled=True, locator="NDL-frame-35"):
        return Rule(
            rule_id=rule_id,
            activity_id="A1",
            outcome=outcome,
            priority=priority,
            required_signals=frozenset(required),
            forbidden_signals=frozenset(forbidden),
            verification=verification,
            enabled=enabled,
            source_locator=locator,
        )

    def test_no_matching_rule_fails_closed(self):
        result = evaluate_activity("A1", {"DAY_STEM_A"}, [])
        self.assertEqual(result.outcome, Outcome.UNCLASSIFIED)
        self.assertEqual(result.matched_rule_ids, ())

    def test_provisional_rule_is_ignored(self):
        rule = self.rule("R1", Outcome.YI, verification=Verification.PROVISIONAL)
        result = evaluate_activity("A1", set(), [rule])
        self.assertEqual(result.outcome, Outcome.UNCLASSIFIED)
        self.assertEqual(result.ignored_rule_ids, ("R1",))

    def test_disabled_verified_rule_is_ignored(self):
        rule = self.rule("R1", Outcome.JI, enabled=False)
        result = evaluate_activity("A1", set(), [rule])
        self.assertEqual(result.outcome, Outcome.UNCLASSIFIED)
        self.assertEqual(result.ignored_rule_ids, ("R1",))

    def test_higher_priority_rule_wins(self):
        low = self.rule("LOW", Outcome.JI, priority=1)
        high = self.rule("HIGH", Outcome.YI, priority=2)
        result = evaluate_activity("A1", set(), [low, high])
        self.assertEqual(result.outcome, Outcome.YI)
        self.assertEqual(result.matched_rule_ids, ("HIGH",))

    def test_conflicting_top_priority_rules_require_review(self):
        yi = self.rule("YI", Outcome.YI, priority=5)
        ji = self.rule("JI", Outcome.JI, priority=5)
        result = evaluate_activity("A1", set(), [yi, ji])
        self.assertEqual(result.outcome, Outcome.CONFLICT_REVIEW)
        self.assertEqual(result.matched_rule_ids, ("JI", "YI"))

    def test_same_top_priority_same_outcome_is_preserved(self):
        first = self.rule("R1", Outcome.YI, priority=5)
        second = self.rule("R2", Outcome.YI, priority=5)
        result = evaluate_activity("A1", set(), [first, second])
        self.assertEqual(result.outcome, Outcome.YI)
        self.assertEqual(result.matched_rule_ids, ("R1", "R2"))

    def test_required_signal_must_be_present(self):
        rule = self.rule("R1", Outcome.YI, required={"DAY_STEM_A"})
        result = evaluate_activity("A1", set(), [rule])
        self.assertEqual(result.outcome, Outcome.UNCLASSIFIED)

    def test_forbidden_signal_blocks_match(self):
        rule = self.rule("R1", Outcome.YI, forbidden={"CLASH"})
        result = evaluate_activity("A1", {"CLASH"}, [rule])
        self.assertEqual(result.outcome, Outcome.UNCLASSIFIED)

    def test_neither_is_a_first_class_result(self):
        rule = self.rule("R1", Outcome.NEITHER)
        result = evaluate_activity("A1", set(), [rule])
        self.assertEqual(result.outcome, Outcome.NEITHER)

    def test_rules_for_other_activity_do_not_match(self):
        rule = Rule(
            rule_id="R1",
            activity_id="A2",
            outcome=Outcome.YI,
            verification=Verification.VERIFIED,
            enabled=True,
            source_locator="NDL-frame-35",
        )
        result = evaluate_activity("A1", set(), [rule])
        self.assertEqual(result.outcome, Outcome.UNCLASSIFIED)

    def test_validator_rejects_enabled_unverified_and_missing_locator(self):
        provisional = self.rule("R1", Outcome.YI, verification=Verification.PROVISIONAL)
        missing_locator = self.rule("R2", Outcome.JI, locator="")
        errors = validate_rule_set([provisional, missing_locator])
        self.assertTrue(any("not verified" in error for error in errors))
        self.assertTrue(any("no source locator" in error for error in errors))

    def test_validator_rejects_duplicate_rule_ids(self):
        first = self.rule("DUP", Outcome.YI)
        second = self.rule("DUP", Outcome.JI)
        self.assertIn("duplicate rule_id: DUP", validate_rule_set([first, second]))


if __name__ == "__main__":
    unittest.main()
