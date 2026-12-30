"""Independent daily Day Pillar fixtures transcribed from HKO 2026 monthly calendars.

Each observation is the published daily 干支 label for the first Gregorian
day of a month. Noon is used so the fixture tests the civil-date Day Pillar
without crossing MyLuck's fixed 23:00 Zi-hour effective-day boundary.
"""
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar


# HKO Almanac 2026 monthly calendar PDFs. Each expected label was read from
# the printed daily calendar cell, not generated from MyLuck's Jia-Zi anchor.
# Monthly source: https://www.hko.gov.hk/en/gts/astron2026/files/2026calMM.pdf
HKO_2026_DAY_PILLARS = (
    (date(2026, 1, 1), "乙亥", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal01.pdf"),
    (date(2026, 2, 1), "丙午", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal02.pdf"),
    (date(2026, 3, 1), "甲戌", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal03.pdf"),
    (date(2026, 4, 1), "乙巳", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal04.pdf"),
    (date(2026, 5, 1), "乙亥", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal05.pdf"),
    (date(2026, 6, 1), "丙午", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal06.pdf"),
    (date(2026, 7, 1), "丙子", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal07.pdf"),
    (date(2026, 8, 1), "丁未", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal08.pdf"),
    (date(2026, 9, 1), "戊寅", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal09.pdf"),
    (date(2026, 10, 1), "戊申", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal10.pdf"),
    (date(2026, 11, 1), "己卯", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal11.pdf"),
    (date(2026, 12, 1), "己酉", "https://www.hko.gov.hk/en/gts/astron2026/files/2026cal12.pdf"),
)


class HKO2026DayPillarReferenceTests(unittest.TestCase):
    def test_monthly_day_pillars_match_hko_calendar_cells(self):
        for civil_date, expected, source_url in HKO_2026_DAY_PILLARS:
            with self.subTest(civil_date=civil_date, source=source_url):
                actual = day_pillar(civil_date, time(12, 0)).chinese
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
