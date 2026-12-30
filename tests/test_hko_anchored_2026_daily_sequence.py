"""Check every 2026 civil date against the sexagenary sequence anchored by HKO.

The 12 first-of-month Gan-Zhi labels are independent HKO observations. For
intervening dates, expected labels are generated from the traditional 60-day
cycle, not from MyLuck's own day-pillar function. This gives 365 sequence
checks while keeping the evidence distinction explicit: 12 external anchors,
365 deterministic day-cycle assertions.
"""
import calendar
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar


STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
SEXAGENARY_CYCLE = tuple(STEMS[i % 10] + BRANCHES[i % 12] for i in range(60))

HKO_2026_MONTH_STARTS = (
    (1, "乙亥"), (2, "丙午"), (3, "甲戌"), (4, "乙巳"),
    (5, "乙亥"), (6, "丙午"), (7, "丙子"), (8, "丁未"),
    (9, "戊寅"), (10, "戊申"), (11, "己卯"), (12, "己酉"),
)


class HKOAnchored2026DailySequenceTests(unittest.TestCase):
    def test_all_365_days_follow_the_hko_anchored_sexagenary_sequence(self):
        checked = 0
        for month, anchor in HKO_2026_MONTH_STARTS:
            anchor_index = SEXAGENARY_CYCLE.index(anchor)
            days_in_month = calendar.monthrange(2026, month)[1]
            for day_number in range(1, days_in_month + 1):
                civil_date = date(2026, month, day_number)
                expected = SEXAGENARY_CYCLE[(anchor_index + day_number - 1) % 60]
                with self.subTest(civil_date=civil_date, anchor=anchor):
                    actual = day_pillar(civil_date, time(12, 0)).chinese
                    self.assertEqual(actual, expected)
                checked += 1
        self.assertEqual(checked, 365)


if __name__ == "__main__":
    unittest.main(verbosity=2)
