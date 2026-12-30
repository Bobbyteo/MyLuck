"""Additional independent HKO 2027 daily Day Pillar observations.

These dates extend the existing HKO 2027 March 1–15 fixture sample into
September, October and December. Expected labels are transcribed from the
HKO Almanac 2027 monthly pages; tests use local noon.
"""
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar


HKO_2027_MONTHLY_DAY_PILLARS = (
    (date(2027, 9, 1), "癸未", "https://www.hko.gov.hk/en/gts/astron2027/files/HKO_almanac_2027.pdf#page=16"),
    (date(2027, 10, 1), "癸丑", "https://www.hko.gov.hk/en/gts/astron2027/files/HKO_almanac_2027.pdf#page=18"),
    (date(2027, 12, 1), "甲寅", "https://www.hko.gov.hk/en/gts/astron2027/files/HKO_almanac_2027.pdf#page=20"),
)


class HKO2027AdditionalDayPillarReferenceTests(unittest.TestCase):
    def test_additional_months_match_hko_almanac(self):
        for civil_date, expected, source_url in HKO_2027_MONTHLY_DAY_PILLARS:
            with self.subTest(civil_date=civil_date, source=source_url):
                actual = day_pillar(civil_date, time(12, 0)).chinese
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
