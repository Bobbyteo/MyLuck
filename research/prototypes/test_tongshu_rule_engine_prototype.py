import unittest

from tongshu_rule_engine_prototype import (
    Evaluation, Outcome, Rule, Verification, evaluate_activity, validate_rule_set,
)


class RuleEnginePrototypeTests(unittest.TestCase):
    def verified(self, rule_id, outcome, **kwargs):
        return Rule(
            rule_id=rule_id, activity_id="ACT_TEST", outcome=outcome,
            verification=Verification.VERIFIED, enabled=True,
            source_locator="SYNTHETIC-TEST-FIXTURE", **kwargs,
        )

    def test_no_match_is_unclassified(self):
        result = evaluate_activity("ACT_TEST", {"A"}, [])
        self.assertEqual(result.outcome, Outcome.UNCLASSIFIED)

    def test_provisional_rule_is_not_executable(self):
        rule = Rule("R1", "ACT_TEST", Outcome.YI, required_signals=frozenset({"A"}))
        result = evaluate_activity("ACT_TEST", {"A"}, [rule])
        self.assertEqual(result.outcome, Outcome.UNCLASSIFIED)
        self.assertEqual(result.ignored_rule_ids, ("R1",))

    def test_neither_is_preserved(self):
        rule = self.verified("R1", Outcome.NEITHER, required_signals=frozenset({"A"}))
        self.assertEqual(evaluate_activity("ACT_TEST", {"A"}, [rule]).outcome, Outcome.NEITHER)

    def test_higher_explicit_priority_wins(self):
        rules = [
            self.verified("R1", Outcome.JI, required_signals=frozenset({"A"}), priority=1),
            self.verified("R2", Outcome.YI, required_signals=frozenset({"A"}), priority=2),
        ]
        result = evaluate_activity("ACT_TEST", {"A"}, rules)
        self.assertEqual(result.outcome, Outcome.YI)
        self.assertEqual(result.matched_rule_ids, ("R2",))

    def test_equal_priority_disagreement_requires_review(self):
        rules = [
            self.verified("R1", Outcome.YI, required_signals=frozenset({"A"})),
            self.verified("R2", Outcome.JI, required_signals=frozenset({"A"})),
        ]
        self.assertEqual(
            evaluate_activity("ACT_TEST", {"A"}, rules).outcome,
            Outcome.CONFLICT_REVIEW,
        )

    def test_forbidden_signal_blocks_rule(self):
        rule = self.verified(
            "R1", Outcome.YI, required_signals=frozenset({"A"}),
            forbidden_signals=frozenset({"B"}),
        )
        self.assertEqual(evaluate_activity("ACT_TEST", {"A", "B"}, [rule]).outcome,
                         Outcome.UNCLASSIFIED)

    def test_enabled_unverified_rule_is_invalid(self):
        rule = Rule("R1", "ACT_TEST", Outcome.YI, enabled=True,
                    verification=Verification.PROVISIONAL)
        self.assertTrue(any("not verified" in e for e in validate_rule_set([rule])))

    def test_enabled_rule_requires_locator(self):
        rule = Rule("R1", "ACT_TEST", Outcome.YI, enabled=True,
                    verification=Verification.VERIFIED)
        self.assertTrue(any("no source locator" in e for e in validate_rule_set([rule])))


if __name__ == "__main__":
    unittest.main()
