import unittest
from datetime import datetime, date
from research.prototypes.tongshu_date_convention import effective_bazi_date, tongshu_selector_date
from research.prototypes.tongshu_rule_import import load_rule_json, RuleImportError

class DateConventionTests(unittest.TestCase):
    def test_fixed_zi_boundary(self):
        cases = [
            ("2026-12-28T22:59:00", date(2026,12,28)),
            ("2026-12-28T23:00:00", date(2026,12,29)),
            ("2026-12-28T23:59:00", date(2026,12,29)),
            ("2026-12-29T00:00:00", date(2026,12,29)),
            ("2026-12-29T00:59:00", date(2026,12,29)),
            ("2026-12-29T01:00:00", date(2026,12,29)),
        ]
        for raw, expected in cases:
            with self.subTest(raw=raw):
                self.assertEqual(effective_bazi_date(datetime.fromisoformat(raw)), expected)
    def test_zi_hour_halves_share_selector_date(self):
        a=datetime.fromisoformat("2026-12-28T23:30:00")
        b=datetime.fromisoformat("2026-12-29T00:30:00")
        self.assertEqual(tongshu_selector_date(a), tongshu_selector_date(b))
    def test_civil_date_remains_distinct_from_effective_date(self):
        dt=datetime.fromisoformat("2026-12-28T23:30:00")
        self.assertEqual(dt.date(), date(2026,12,28))
        self.assertEqual(effective_bazi_date(dt), date(2026,12,29))

class RuleImportTests(unittest.TestCase):
    def test_load_disabled_provisional_record(self):
        rules=load_rule_json('[{"rule_id":"R1","activity_id":"A1","outcome":"YI"}]')
        self.assertFalse(rules[0].enabled)
    def test_reject_unknown_fields(self):
        with self.assertRaises(RuleImportError):
            load_rule_json('[{"rule_id":"R1","activity_id":"A1","outcome":"YI","magic":true}]')
    def test_reject_enabled_unverified(self):
        with self.assertRaises(RuleImportError):
            load_rule_json('[{"rule_id":"R1","activity_id":"A1","outcome":"YI","enabled":true}]')
    def test_reject_duplicate_ids(self):
        row='{"rule_id":"R1","activity_id":"A1","outcome":"YI"}'
        with self.assertRaises(RuleImportError):
            load_rule_json('['+row+','+row+']')
    def test_reject_bad_json_shape(self):
        with self.assertRaises(RuleImportError):
            load_rule_json('{"rule_id":"R1"}')

if __name__ == "__main__":
    unittest.main()
