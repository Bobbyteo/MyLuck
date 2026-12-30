"""Independent HKO reference test for the fixed 23:00 Zi-hour day rollover.

HKO's December 2026 calendar labels 23 December as 辛未 and 24 December
as 壬申. MyLuck's fixed convention changes its effective BaZi date at
23:00, so both 23:00–23:59 and the following 00:00–00:59 use 24 December's
published Day Pillar.
"""
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar


HKO_DEC_2026 = "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal12.pdf"


class HKO2026ZiBoundaryReferenceTests(unittest.TestCase):
    def test_day_pillar_uses_same_effective_day_across_midnight(self):
        cases = (
            (date(2026, 12, 23), time(22, 59), "辛未"),
            (date(2026, 12, 23), time(23, 0), "壬申"),
            (date(2026, 12, 23), time(23, 59), "壬申"),
            (date(2026, 12, 24), time(0, 0), "壬申"),
            (date(2026, 12, 24), time(0, 59), "壬申"),
            (date(2026, 12, 24), time(1, 0), "壬申"),
        )
        for civil_date, local_time, expected in cases:
            with self.subTest(civil_date=civil_date, local_time=local_time, source=HKO_DEC_2026):
                actual = day_pillar(civil_date, local_time).chinese
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
