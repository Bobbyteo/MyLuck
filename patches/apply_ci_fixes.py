from pathlib import Path
import re

root = Path("my-luck-forecast-v0.8.2")

# Reviewed Windows socket compatibility fix.
target = root / "desktop_entry.py"
text = target.read_text(encoding="utf-8")
old = 'if getattr(exc, "winerror", None) == 10048 or getattr(exc, "errno", None) in {48, 98, 10048}:'
new = 'if getattr(exc, "winerror", None) in {10013, 10048} or getattr(exc, "errno", None) in {48, 98, 10013, 10048}:'
if old not in text:
    if new not in text:
        raise SystemExit("Expected desktop port-error handling was not found; refusing to patch an unknown source version.")
else:
    text = text.replace(old, new)
text = text.replace(
    'A required local port is already in use (API {self.api_port} or UI {self.ui_port}). ',
    'A required local port is already in use or reserved (API {self.api_port} or UI {self.ui_port}). '
)
target.write_text(text, encoding="utf-8")

# Phase 1 Windows UI scope: retain BaZi, Tong Shu, BaZi structural analysis,
# and the activity-date finder placeholder. Remove all non-Phase-1 controls.
html_path = root / "index.html"
html = html_path.read_text(encoding="utf-8")

excluded_system_labels = (
    "Zi Wei Dou Shu 紫微斗数",
    "I Ching 易经",
    "Tarot",
    "Feng Shui / Flying Stars",
    "Supporting systems",
)
for label in excluded_system_labels:
    pattern = r'<div class="system-card"><strong>' + re.escape(label) + r'</strong>.*?</div>'
    html, count = re.subn(pattern, "", html, count=1, flags=re.DOTALL)
    if count != 1:
        raise SystemExit(f"Could not find exactly one excluded system card: {label}")

excluded_workbench_labels = (
    "I Ching 易经 · three-coin casting",
    "Tarot · Rider–Waite–Smith structure",
    "Feng Shui · Xuan Kong annual Flying Stars",
    "Supporting calculations · numerology and moon phase",
    "Zi Wei Dou Shu 紫微斗数",
)
for label in excluded_workbench_labels:
    pattern = r'<div class="notice workbench-card"><strong>' + re.escape(label) + r'</strong>.*?(?=<div class=)'
    html, count = re.subn(pattern, "", html, count=1, flags=re.DOTALL)
    if count != 1:
        raise SystemExit(f"Could not find exactly one excluded workbench: {label}")

html = html.replace(
    '<h2>Additional calculation workbench</h2>\n'
    '      <p class="muted">These tools expose the calculations currently implemented. Where interpretation rules or reference data are incomplete, results are labelled accordingly and are excluded from consolidated forecasts.</p>',
    '<h2>Phase 1 date-selection tools</h2>\n'
    '      <p class="muted">Date-selection results will be shown only when supported by validated BaZi and Tong Shu rules and rights-cleared reference data.</p>'
)
html = html.replace(
    'The iOS build is on hold until the calculation and prediction modules are fully incorporated and validated.',
    'The iOS Phase 1 release follows the Windows release after the BaZi and Tong Shu calculations, forecast functions and Windows acceptance checks are complete.'
)

# Guard against accidental scope leakage in the resulting user-facing HTML.
for forbidden in ("castIChing", "drawTarot", "loadFlyingStars", "loadSupporting", "loadZiweiStatus"):
    if forbidden in html:
        raise SystemExit(f"Phase 2/3 control remains in the Phase 1 HTML: {forbidden}")
for forbidden_label in excluded_system_labels:
    if forbidden_label in html:
        raise SystemExit(f"Phase 2/3 system label remains in the Phase 1 HTML: {forbidden_label}")
if 'id="findActivityDates"' not in html:
    raise SystemExit("Phase 1 activity-date finder was unexpectedly removed.")

html_path.write_text(html, encoding="utf-8")
print("Applied Windows compatibility fix and Phase 1-only user-interface scope.")


# Phase 1 fixed BaZi convention: Zi hour is always 23:00–01:00 and begins
# the BaZi day at 23:00 on the previous civil date. No midnight alternative.
def patch_source_file(relative_path, replacements):
    path = root / relative_path
    source = path.read_text(encoding="utf-8")
    for old, new, label in replacements:
        if old in source:
            source = source.replace(old, new, 1)
        elif new not in source:
            raise SystemExit(f"Could not safely apply fixed Zi-hour patch ({label}) in {relative_path}")
    path.write_text(source, encoding="utf-8")


patch_source_file("engine/bazi_core.py", [
    (
        'class DayBoundary(str, Enum):\n    MIDNIGHT = "midnight"\n    ZI_START_23 = "zi_start_23"\n',
        'class DayBoundary(str, Enum):\n    """Fixed Phase 1 BaZi day-boundary convention."""\n    ZI_START_23 = "zi_start_23"\n',
        "remove midnight enum",
    ),
    (
        'def effective_day(date_value: date, local_time: time,\n                  boundary: DayBoundary = DayBoundary.ZI_START_23) -> date:\n    """Resolve the civil date used for day pillar under the selected convention."""\n    if boundary == DayBoundary.ZI_START_23 and local_time.hour == 23:\n',
        'def effective_day(date_value: date, local_time: time) -> date:\n    """Resolve the BaZi date using the fixed 23:00 Zi-hour rollover.\n\n    Zi hour is 23:00–01:00. The portion from 23:00 belongs to the\n    following BaZi day, whose day pillar continues through 00:59.\n    """\n    if local_time.hour == 23:\n',
        "fix effective day",
    ),
    (
        'def day_pillar(date_value: date,\n               boundary: DayBoundary = DayBoundary.ZI_START_23,\n               local_time: time = time(12, 0)) -> Pillar:\n    """Day pillar; 2000-01-07 is the 甲子 anchor (cycle index 0)."""\n    d = effective_day(date_value, local_time, boundary)\n',
        'def day_pillar(date_value: date, local_time: time = time(12, 0)) -> Pillar:\n    """Day pillar; 2000-01-07 is the 甲子 anchor (cycle index 0).\n\n    The 23:00 Zi-hour rollover is fixed and cannot be overridden.\n    """\n    d = effective_day(date_value, local_time)\n',
        "fix day pillar signature",
    ),
    (
        '    local_time: time, day_boundary: DayBoundary = DayBoundary.ZI_START_23,\n',
        '    local_time: time,\n',
        "remove four-pillar boundary argument",
    ),
    (
        '    d = day_pillar(civil_date, day_boundary, local_time)\n',
        '    d = day_pillar(civil_date, local_time)\n',
        "fix four-pillar day calculation",
    ),
    (
        '                        "day_boundary": day_boundary.value,\n',
        '                        "day_boundary": "zi_start_23",\n',
        "fix convention metadata",
    ),
    (
        '    parser.add_argument("--day-boundary", choices=[x.value for x in DayBoundary], default="zi_start_23")\n',
        '',
        "remove CLI override",
    ),
    (
        '    dp = day_pillar(dt.date(), DayBoundary(args.day_boundary), dt.time())\n',
        '    dp = day_pillar(dt.date(), dt.time())\n',
        "fix CLI day calculation",
    ),
    (
        '                      "day_boundary": args.day_boundary,\n',
        '                      "day_boundary": "zi_start_23 (fixed)",\n',
        "fix CLI convention metadata",
    ),
])

patch_source_file("engine/bazi_chart.py", [
    (
        'from engine.bazi_core import DayBoundary, effective_day, four_pillars_from_resolved_context',
        'from engine.bazi_core import effective_day, four_pillars_from_resolved_context',
        "remove chart enum import",
    ),
    (
        '    day_boundary: DayBoundary = DayBoundary.ZI_START_23,\n',
        '',
        "remove chart boundary argument",
    ),
    (
        '        day_boundary=day_boundary,\n',
        '',
        "remove chart boundary forwarding",
    ),
    (
        '    bazi_day_date = effective_day(calculation_local_date, calculation_local_time, day_boundary)\n',
        '    bazi_day_date = effective_day(calculation_local_date, calculation_local_time)\n',
        "fix effective chart date",
    ),
])

patch_source_file("engine/workbench.py", [
    ('from engine.bazi_core import DayBoundary\n', '', "remove workbench enum import"),
    (
        'def bazi_birth_chart(birth_datetime: str, *, timezone_name: str = "Asia/Singapore",\n                     day_boundary: str = "zi_start_23", solar_time_mode: str = "civil",\n',
        'def bazi_birth_chart(birth_datetime: str, *, timezone_name: str = "Asia/Singapore",\n                     solar_time_mode: str = "civil",\n',
        "remove birth chart boundary option",
    ),
    (
        '    try:\n        boundary = DayBoundary(day_boundary)\n    except ValueError as exc:\n        raise ValueError("day_boundary must be \'midnight\' or \'zi_start_23\'") from exc\n    result = calculate_four_pillars(instant, timezone_name=timezone_name,\n        day_boundary=boundary, solar_time_mode=solar_time_mode,\n',
        '    result = calculate_four_pillars(instant, timezone_name=timezone_name,\n        solar_time_mode=solar_time_mode,\n',
        "remove boundary selection",
    ),
    (
        'def bazi_analysis_report(birth_datetime: str, *, timezone_name: str = "Asia/Singapore",\n                         day_boundary: str = "zi_start_23", solar_time_mode: str = "civil",\n',
        'def bazi_analysis_report(birth_datetime: str, *, timezone_name: str = "Asia/Singapore",\n                         solar_time_mode: str = "civil",\n',
        "remove report boundary option",
    ),
    (
        '        day_boundary=day_boundary, solar_time_mode=solar_time_mode,\n',
        '        solar_time_mode=solar_time_mode,\n',
        "remove report boundary forwarding",
    ),
])

patch_source_file("engine/forecast.py", [
    (
        '                              four_pillars_from_resolved_context, DayBoundary)',
        '                              four_pillars_from_resolved_context)',
        "remove forecast enum import",
    ),
    (
        '                           personal_zodiac_branch: str | None = None,\n                           day_boundary: DayBoundary = DayBoundary.ZI_START_23) -> dict:',
        '                           personal_zodiac_branch: str | None = None) -> dict:',
        "remove forecast boundary option",
    ),
    ('    dp = day_pillar(selected_date, day_boundary)\n', '    dp = day_pillar(selected_date)\n', "fix forecast day pillar"),
    (
        '        civil_date=selected_date, local_time=time(12, 0), day_boundary=day_boundary)',
        '        civil_date=selected_date, local_time=time(12, 0))',
        "remove forecast boundary forwarding",
    ),
    (
        '                           "day_boundary": day_boundary.value,',
        '                           "day_boundary": "zi_start_23",',
        "fix forecast convention metadata",
    ),
])

patch_source_file("engine/local_api.py", [
    (
        "            if path == '/api/bazi/report':\n                return self._send(200, bazi_analysis_report(data['birth_datetime'], timezone_name=data.get('timezone','Asia/Singapore'), day_boundary=data.get('day_boundary','zi_start_23'), solar_time_mode=data.get('solar_time_mode','civil'), longitude_degrees=data.get('longitude_degrees'), gender_convention=data.get('gender_convention'), include_luck_pillars=data.get('include_luck_pillars',True)))\n            if path == '/api/bazi/chart':\n                return self._send(200, bazi_birth_chart(data['birth_datetime'], timezone_name=data.get('timezone','Asia/Singapore'), day_boundary=data.get('day_boundary','zi_start_23'), solar_time_mode=data.get('solar_time_mode','civil'), longitude_degrees=data.get('longitude_degrees')))\n",
        "            if path in {'/api/bazi/report', '/api/bazi/chart'}:\n                requested_boundary = data.get('day_boundary', 'zi_start_23')\n                if requested_boundary != 'zi_start_23':\n                    raise ValueError('The BaZi Zi-hour day boundary is fixed at 23:00; alternative boundaries are not supported.')\n                if path == '/api/bazi/report':\n                    return self._send(200, bazi_analysis_report(data['birth_datetime'], timezone_name=data.get('timezone','Asia/Singapore'), solar_time_mode=data.get('solar_time_mode','civil'), longitude_degrees=data.get('longitude_degrees'), gender_convention=data.get('gender_convention'), include_luck_pillars=data.get('include_luck_pillars',True)))\n                return self._send(200, bazi_birth_chart(data['birth_datetime'], timezone_name=data.get('timezone','Asia/Singapore'), solar_time_mode=data.get('solar_time_mode','civil'), longitude_degrees=data.get('longitude_degrees')))\n",
        "enforce fixed boundary at API",
    ),
])

patch_source_file("index.html", [
    (
        '        <label for="baziDayBoundary">Zi-hour day boundary</label>\n        <select id="baziDayBoundary"><option value="zi_start_23" selected>Zi hour starts day (23:00, previous civil date)</option><option value="midnight">Midnight (00:00) — alternative</option></select>\n',
        '        <p class="muted"><strong>Fixed day-boundary convention:</strong> Zi hour (子时) is 23:00–01:00 and always begins at 23:00 on the previous civil date.</p>\n',
        "replace boundary selector with fixed explanation",
    ),
])

patch_source_file("app.js", [
    (
        "body:JSON.stringify({birth_datetime:birthDatetime,timezone:zone,day_boundary:$('baziDayBoundary').value,gender_convention:choice==='none'?null:choice,include_luck_pillars:true})",
        "body:JSON.stringify({birth_datetime:birthDatetime,timezone:zone,gender_convention:choice==='none'?null:choice,include_luck_pillars:true})",
        "remove boundary selector from request",
    ),
])

patch_source_file("tests/test_bazi_core.py", [
    (
        '    BRANCHES, DayBoundary, cycle_index, day_pillar, effective_day,\n',
        '    BRANCHES, DayBoundary, cycle_index, day_pillar,\n',
        "update core test imports",
    ),
    (
        'class TestDayAndHour(unittest.TestCase):\n',
        'class TestDayAndHour(unittest.TestCase):\n    def test_only_fixed_zi_start_boundary_is_defined(self):\n        self.assertEqual([boundary.value for boundary in DayBoundary], ["zi_start_23"])\n\n',
        "assert one fixed convention",
    ),
    (
        '    def test_midnight_boundary(self):\n        self.assertEqual(day_pillar(date(2000, 1, 7), DayBoundary.MIDNIGHT, time(23, 0)).chinese, "甲子")\n        self.assertEqual(day_pillar(date(2000, 1, 8), DayBoundary.MIDNIGHT, time(0, 0)).chinese, "乙丑")\n\n',
        '',
        "remove midnight calculation test",
    ),
    ('day_pillar(date(2000, 1, 6), local_time=time(23, 0))', 'day_pillar(date(2000, 1, 6), time(23, 0))', "update late Zi test"),
    ('day_pillar(date(2000, 1, 7), local_time=time(0, 0))', 'day_pillar(date(2000, 1, 7), time(0, 0))', "update midnight continuation test"),
    ('day_pillar(date(2000, 1, 7), DayBoundary.ZI_START_23, time(22, 59))', 'day_pillar(date(2000, 1, 7), time(22, 59))', "update pre-Zi test"),
    ('day_pillar(date(2000, 1, 7), DayBoundary.ZI_START_23, time(23, 0))', 'day_pillar(date(2000, 1, 7), time(23, 0))', "update Zi-start test"),
])

patch_source_file("tests/test_zi_boundary_integration.py", [
    (
        "    def test_midnight_alternative_remains_consistent(self):\n        result = bazi_birth_chart('1990-01-01T23:30:00+08:00', day_boundary='midnight')\n        self.assertEqual(result['bazi_day_date'], '1990-01-01')\n        self.assertEqual(result['conventions']['day_boundary'], 'midnight')\n",
        "    def test_midnight_alternative_is_not_an_available_option(self):\n        with self.assertRaises(TypeError):\n            bazi_birth_chart('1990-01-01T23:30:00+08:00', day_boundary='midnight')\n",
        "replace midnight integration test",
    ),
    (
        "        self.assertEqual(after_midnight['bazi_day_date'], '1990-01-02')\n",
        "        self.assertEqual(after_midnight['bazi_day_date'], '1990-01-02')\n        self.assertEqual(after_midnight['pillars']['day']['chinese'], at['pillars']['day']['chinese'])\n",
        "assert day pillar continues after midnight",
    ),
])

patch_source_file("tests/test_birth_chart_api.py", [
    (
        "    def test_rejects_unknown_day_boundary(self):\n        with self.assertRaisesRegex(ValueError, 'day_boundary'):\n            bazi_birth_chart('1990-01-01T12:00:00+08:00', day_boundary='lunar-midnight')\n",
        "    def test_day_boundary_is_not_a_configurable_api_argument(self):\n        with self.assertRaises(TypeError):\n            bazi_birth_chart('1990-01-01T12:00:00+08:00', day_boundary='midnight')\n",
        "replace API boundary option test",
    ),
])

patch_source_file("tests/test_forecast_pillars.py", [
    ('from engine.bazi_core import DayBoundary\n', '', "remove forecast test enum import"),
    (
        'r = build_daily_diagnostic(date(2026, 12, 23), day_boundary=DayBoundary.ZI_START_23)',
        'r = build_daily_diagnostic(date(2026, 12, 23))',
        "remove forecast test option",
    ),
])

patch_source_file("METHODOLOGY-DECISIONS.md", [
    (
        '- Day pillar: 2000-01-07 = 甲子 reference; 23:00 Zi-hour rollover as the default: the BaZi day changes at 23:00 on the previous civil date; midnight remains an optional alternative.\n',
        '- Day pillar: 2000-01-07 = 甲子 reference; fixed, non-configurable 23:00 Zi-hour rollover. Zi hour (子时) is 23:00–01:00 and always begins at 23:00 on the previous civil date. The BaZi day changes at 23:00; no midnight-boundary alternative is supported.\n',
        "document fixed convention",
    ),
])

patch_source_file("README.md", [
    (
        "The BaZi chart response now exposes the local datetime actually used for pillar calculation and the effective BaZi day date after applying the selected 23:00 Zi-hour boundary. The report and Analysis screen explain that the Hour Pillar stem is derived from the Day Pillar stem, while Da Yun sequence/direction/start-age use the Month Pillar, Year Stem convention, and Jie distance respectively; the Zi-hour day-boundary setting does not change those Da Yun inputs. The midnight alternative remains available.",
        "The BaZi chart response exposes the local datetime used for pillar calculation and the effective BaZi day date under the fixed 23:00 Zi-hour boundary. Zi hour (子时) is 23:00–01:00 and always begins at 23:00 on the previous civil date; this convention is non-configurable. The report explains that the Hour Pillar stem is derived from the Day Pillar stem, while Da Yun sequence/direction/start-age use the Month Pillar, Year Stem convention, and Jie distance respectively.",
        "update historical README convention description",
    ),
])

print("Applied fixed, non-configurable 23:00 Zi-hour convention across engine, API, UI, tests and methodology.")


patch_source_file("tests/test_local_api.py", [
    (
        "    def test_birth_chart_endpoint_is_provisional(self):\n        result=self.req('/api/bazi/chart',{'birth_datetime':'1990-01-01T12:00:00+08:00'})\n        self.assertFalse(result['personalised_forecast_enabled'])\n        self.assertEqual(len(result['pillars']),4)\n",
        "    def test_birth_chart_endpoint_is_provisional(self):\n        result=self.req('/api/bazi/chart',{'birth_datetime':'1990-01-01T12:00:00+08:00'})\n        self.assertFalse(result['personalised_forecast_enabled'])\n        self.assertEqual(len(result['pillars']),4)\n        self.assertEqual(result['conventions']['day_boundary'],'zi_start_23')\n    def test_bazi_api_rejects_midnight_boundary_override(self):\n        with self.assertRaises(urllib.error.HTTPError) as ctx:\n            self.req('/api/bazi/chart',{'birth_datetime':'1990-01-01T23:30:00+08:00','day_boundary':'midnight'})\n        self.assertEqual(ctx.exception.code,400)\n",
        "test API enforces fixed Zi-hour boundary",
    ),
])

print("Added API regression coverage for rejecting a midnight-boundary override.")


# The 23:00 hourly BaZi pillar must use the Day Pillar of the next BaZi day.
patch_source_file("engine/forecast.py", [
    (
        '        descriptor = assess_hour(day_branch, t)\n        hp = hour_pillar(dp.stem_index, t)\n        hours.append({"hour": f"{h:02d}:00", "hour_pillar": hp.to_dict(),\n                      "traditional_period": branch, **descriptor})\n',
        '        descriptor = assess_hour(day_branch, t)\n        # The 23:00 Zi hour begins the next BaZi day, so its hour stem\n        # must be derived from that effective day\'s Day Pillar, not noon\'s.\n        hour_day_pillar = day_pillar(selected_date, t)\n        hp = hour_pillar(hour_day_pillar.stem_index, t)\n        hours.append({"hour": f"{h:02d}:00", "day_pillar": hour_day_pillar.to_dict(),\n                      "hour_pillar": hp.to_dict(), "traditional_period": branch, **descriptor})\n',
        "derive each hourly pillar from its effective BaZi day",
    ),
])

patch_source_file("tests/test_forecast_pillars.py", [
    (
        'from datetime import date\n',
        'from datetime import date, time\n',
        "import time for Zi-hour tests",
    ),
    (
        'from engine.forecast import build_daily_diagnostic\n',
        'from engine.forecast import build_daily_diagnostic\nfrom engine.bazi_core import day_pillar, hour_pillar\n',
        "import BaZi day/hour helpers",
    ),
    (
        '    def test_zi_start_day_boundary_is_exposed(self):\n',
        '    def test_23_hour_pillar_uses_next_bazi_day_stem(self):\n        selected = date(2026, 12, 23)\n        result = build_daily_diagnostic(selected)\n        effective_day = day_pillar(selected, time(23, 0))\n        expected = hour_pillar(effective_day.stem_index, time(23, 0))\n        self.assertEqual(result[\'hourly_descriptors\'][23][\'day_pillar\'][\'chinese\'], effective_day.chinese)\n        self.assertEqual(result[\'hourly_descriptors\'][23][\'hour_pillar\'][\'chinese\'], expected.chinese)\n\n    def test_midnight_hour_pillar_uses_selected_civil_date_bazi_day(self):\n        selected = date(2026, 12, 23)\n        result = build_daily_diagnostic(selected)\n        effective_day = day_pillar(selected, time(0, 0))\n        expected = hour_pillar(effective_day.stem_index, time(0, 0))\n        self.assertEqual(result[\'hourly_descriptors\'][0][\'day_pillar\'][\'chinese\'], effective_day.chinese)\n        self.assertEqual(result[\'hourly_descriptors\'][0][\'hour_pillar\'][\'chinese\'], expected.chinese)\n\n    def test_zi_start_day_boundary_is_exposed(self):\n',
        "test hourly BaZi day rollover",
    ),
])

print("Applied correct Day Pillar stem to each hourly BaZi pillar, including the 23:00 Zi rollover.")


# Independent fixed-date arithmetic regression fixtures. These fixtures use
# hard-coded expected sexagenary labels rather than calling the production
# cycle helpers to calculate their expected values. They validate the day
# cycle and Zi-hour boundary arithmetic; they do NOT replace independent
# almanac/ephemeris validation of Li Chun or Jie instants.
fixture_test = root / "tests" / "test_bazi_boundary_fixtures.py"
fixture_test.write_text(r'''"""Hard-coded BaZi arithmetic fixtures for day and hour boundaries.

The day-cycle labels are fixed regression expectations. Solar-year/month
boundary instants require separate external ephemeris/almanac validation.
"""
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar, hour_pillar, year_pillar, month_pillar


class TestFixedBaZiFixtures(unittest.TestCase):
    def test_day_pillar_reference_fixtures(self):
        fixtures = (
            (date(2000, 1, 7), time(12, 0), "甲子"),
            (date(2000, 1, 8), time(12, 0), "乙丑"),
            (date(1990, 1, 1), time(12, 0), "丙寅"),
            (date(2024, 2, 9), time(12, 0), "癸卯"),
            (date(2024, 2, 10), time(12, 0), "甲辰"),
        )
        for civil_date, local_time, expected in fixtures:
            with self.subTest(civil_date=civil_date, local_time=local_time):
                self.assertEqual(day_pillar(civil_date, local_time).chinese, expected)

    def test_zi_hour_is_one_bazi_day_across_midnight(self):
        # Civil 23:00 on Dec 23 is already the Dec 24 BaZi day.
        expected_day = "壬申"
        for civil_date, local_time in (
            (date(2026, 12, 23), time(23, 0)),
            (date(2026, 12, 23), time(23, 59)),
            (date(2026, 12, 24), time(0, 0)),
            (date(2026, 12, 24), time(0, 59)),
        ):
            with self.subTest(civil_date=civil_date, local_time=local_time):
                self.assertEqual(day_pillar(civil_date, local_time).chinese, expected_day)
                self.assertEqual(hour_pillar(8, local_time).chinese, "庚子")

    def test_day_and_hour_pillar_change_at_fixed_boundaries(self):
        before_zi = day_pillar(date(2026, 12, 23), time(22, 59))
        at_zi = day_pillar(date(2026, 12, 23), time(23, 0))
        at_one = day_pillar(date(2026, 12, 24), time(1, 0))
        self.assertEqual(before_zi.chinese, "辛未")
        self.assertEqual(at_zi.chinese, "壬申")
        self.assertEqual(at_one.chinese, "壬申")
        self.assertEqual(hour_pillar(before_zi.stem_index, time(22, 59)).chinese, "己亥")
        self.assertEqual(hour_pillar(at_zi.stem_index, time(23, 0)).chinese, "庚子")
        self.assertEqual(hour_pillar(at_one.stem_index, time(1, 0)).chinese, "辛丑")

    def test_year_and_month_pillar_fixed_fixtures(self):
        self.assertEqual(year_pillar(1984).chinese, "甲子")
        self.assertEqual(year_pillar(2024).chinese, "甲辰")
        self.assertEqual(month_pillar(0, 2).chinese, "丙寅")
        self.assertEqual(month_pillar(0, 1).chinese, "丁丑")


if __name__ == "__main__":
    unittest.main()
''', encoding="utf-8")
print("Created independent fixed-date BaZi arithmetic regression fixtures.")


# Solar-time longitude correction must use the zone's standard-time meridian.
# The civil UTC offset may include daylight saving time; that DST shift is
# already part of the recorded civil clock and must not move the standard
# meridian by 15 degrees.
patch_source_file("engine/solar_time.py", [
    (
        '    offset = local.utcoffset().total_seconds() / 3600\n    meridian = offset * 15.0\n',
        '    offset = local.utcoffset().total_seconds() / 3600\n    dst_delta = local.dst() or timedelta(0)\n    standard_offset = offset - dst_delta.total_seconds() / 3600\n    meridian = standard_offset * 15.0\n',
        "use standard offset for solar-time meridian",
    ),
    (
        "        'Approximate equation-of-time correction; verify against an authoritative ephemeris for boundary-sensitive charts.')",
        "        'Longitude correction uses the standard-time meridian (excluding DST); equation-of-time is approximate and boundary-sensitive charts require authoritative verification.')",
        "document standard meridian and DST handling",
    ),
])

patch_source_file("tests/test_solar_time.py", [
    (
        'from datetime import datetime, timezone\n',
        'from datetime import datetime, timezone\nfrom zoneinfo import ZoneInfo\n',
        "import ZoneInfo for DST regression",
    ),
    (
        "    def test_chart_exposes_optional_solar_time_correction(self):\n",
        "    def test_dst_does_not_shift_standard_meridian(self):\n        local = datetime(2026, 7, 1, 12, 0, tzinfo=ZoneInfo('America/New_York'))\n        result = correct_birth_time(local, timezone_name='America/New_York', longitude_degrees=-74.0, mode='local_mean')\n        self.assertEqual(result.utc_offset_hours, -4.0)\n        self.assertEqual(result.standard_meridian_degrees, -75.0)\n        self.assertAlmostEqual(result.longitude_correction_minutes, 4.0)\n        self.assertAlmostEqual(result.total_correction_minutes, 4.0)\n\n    def test_standard_meridian_in_winter(self):\n        local = datetime(2026, 1, 15, 12, 0, tzinfo=ZoneInfo('America/New_York'))\n        result = correct_birth_time(local, timezone_name='America/New_York', longitude_degrees=-74.0, mode='local_mean')\n        self.assertEqual(result.utc_offset_hours, -5.0)\n        self.assertEqual(result.standard_meridian_degrees, -75.0)\n        self.assertAlmostEqual(result.longitude_correction_minutes, 4.0)\n\n    def test_chart_exposes_optional_solar_time_correction(self):\n",
        "add DST-safe solar-time regression tests",
    ),
])
print("Corrected solar-time standard-meridian calculation to exclude daylight-saving offset and added summer/winter regressions.")


# Independent HKO 2025 reference fixtures for all twelve month-changing Jie
# terms. HKO date-only annual conversion data cover all twelve; its Almanac
# publishes exact local times for the selected Li Chun, Qing Ming and Li Qiu
# observations. These are external reference fixtures, not self-generated.
hko_fixture = root / "tests" / "test_hko_2025_jie_fixtures.py"
hko_fixture.write_text(r'''"""Independent 2025 Jie-date fixtures transcribed from HKO publications.

The date fixtures cover all 12 BaZi month-changing Jie terms. Three exact
HKT timestamps are also checked against the 2025 HKO Almanac. The model is
still estimated; passing date/time fixtures is not full ephemeris validation.
"""
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

from engine.solar_terms import solar_term_instant

HKT = ZoneInfo("Asia/Hong_Kong")

# HKO 2025 Gregorian-Lunar Calendar Conversion Table, Solar Terms section.
# Values are Gregorian month/day in Hong Kong local time.
HKO_2025_JIE_DATES = (
    (285.0, (1, 5), "小寒"),
    (315.0, (2, 3), "立春"),
    (345.0, (3, 5), "驚蟄"),
    (15.0, (4, 4), "清明"),
    (45.0, (5, 5), "立夏"),
    (75.0, (6, 5), "芒種"),
    (105.0, (7, 7), "小暑"),
    (135.0, (8, 7), "立秋"),
    (165.0, (9, 7), "白露"),
    (195.0, (10, 8), "寒露"),
    (225.0, (11, 7), "立冬"),
    (255.0, (12, 7), "大雪"),
)

# Exact times published in the HKO 2025 Almanac monthly pages.
HKO_2025_JIE_TIMES = (
    (315.0, datetime(2025, 2, 3, 22, 10, tzinfo=HKT), 180, "立春"),
    (15.0, datetime(2025, 4, 4, 20, 49, tzinfo=HKT), 600, "清明"),
    (135.0, datetime(2025, 8, 7, 13, 52, tzinfo=HKT), 120, "立秋"),
)


class HKO2025JieReferenceTests(unittest.TestCase):
    def test_all_12_jie_match_hko_2025_local_dates(self):
        for longitude, (month, day), name in HKO_2025_JIE_DATES:
            with self.subTest(jie=name, longitude=longitude):
                actual = solar_term_instant(2025, longitude).astimezone(HKT)
                self.assertEqual((actual.month, actual.day), (month, day))

    def test_selected_jie_instants_match_hko_almanac_times_within_documented_limits(self):
        for longitude, expected, tolerance_seconds, name in HKO_2025_JIE_TIMES:
            with self.subTest(jie=name, longitude=longitude):
                actual = solar_term_instant(2025, longitude).astimezone(HKT)
                difference = abs((actual - expected).total_seconds())
                self.assertLessEqual(difference, tolerance_seconds)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Created all-12-Jie HKO 2025 date fixtures and selected exact-time comparisons.")


# Independent day-pillar fixtures transcribed from the HKO 2025 Almanac's
# daily calendar cells. These compare the implementation against published
# sexagenary day labels rather than deriving expectations from the 甲子 anchor.
day_fixture = root / "tests" / "test_hko_2025_day_pillar_fixtures.py"
day_fixture.write_text(r'''"""Independent Day Pillar fixtures transcribed from HKO Almanac 2025."""
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar

# HKO Almanac 2025 daily calendar entries: date -> published 干支.
# Sources include February (1–8), August (1 and 7), October (1),
# and November (29–30), covering multiple parts of the calendar year.
HKO_2025_DAY_PILLARS = (
    (date(2025, 2, 1), "辛丑"),
    (date(2025, 2, 2), "壬寅"),
    (date(2025, 2, 3), "癸卯"),
    (date(2025, 2, 4), "甲辰"),
    (date(2025, 2, 5), "乙巳"),
    (date(2025, 2, 6), "丙午"),
    (date(2025, 2, 7), "丁未"),
    (date(2025, 2, 8), "戊申"),
    (date(2025, 8, 1), "壬寅"),
    (date(2025, 8, 7), "戊申"),
    (date(2025, 10, 1), "癸卯"),
    (date(2025, 11, 29), "壬寅"),
    (date(2025, 11, 30), "癸卯"),
)


class HKO2025DayPillarReferenceTests(unittest.TestCase):
    def test_day_pillars_match_hko_daily_calendar_labels(self):
        for civil_date, expected in HKO_2025_DAY_PILLARS:
            with self.subTest(civil_date=civil_date):
                self.assertEqual(day_pillar(civil_date, time(12, 0)).chinese, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Created 13 independent HKO daily Ganzhi fixtures.")


# HKO's 2026 official solar-term table shows the low-order provider's largest
# sampled Jie timestamp deviation is about 13m54s. Increase the manual-review
# guard from 10 to 20 minutes so the current estimated provider is not treated
# as certain outside the observed error envelope.
patch_source_file("engine/solar_terms.py", [
    (
        "boundary_guard_minutes: int = 10",
        "boundary_guard_minutes: int = 20",
        "increase provisional solar-term boundary guard to 20 minutes",
    ),
])

# Full 2026 HKO reference-time fixture for all 12 month-changing Jie terms.
hko_2026_fixture = root / "tests" / "test_hko_2026_jie_times.py"
hko_2026_fixture.write_text(r'''"""All-12-Jie 2026 timestamp comparison against HKO's official table."""
import unittest
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from engine.solar_terms import solar_term_instant, resolve_bazi_context

HKT = ZoneInfo("Asia/Hong_Kong")

# HKO Date and Time of the 24 Solar Terms, 2026 table (Hong Kong time).
HKO_2026_JIE_TIMES = (
    (285.0, datetime(2026, 1, 5, 16, 23, tzinfo=HKT), "小寒"),
    (315.0, datetime(2026, 2, 4, 4, 2, tzinfo=HKT), "立春"),
    (345.0, datetime(2026, 3, 5, 21, 59, tzinfo=HKT), "驚蟄"),
    (15.0, datetime(2026, 4, 5, 2, 40, tzinfo=HKT), "清明"),
    (45.0, datetime(2026, 5, 5, 19, 49, tzinfo=HKT), "立夏"),
    (75.0, datetime(2026, 6, 5, 23, 48, tzinfo=HKT), "芒種"),
    (105.0, datetime(2026, 7, 7, 9, 57, tzinfo=HKT), "小暑"),
    (135.0, datetime(2026, 8, 7, 19, 43, tzinfo=HKT), "立秋"),
    (165.0, datetime(2026, 9, 7, 22, 41, tzinfo=HKT), "白露"),
    (195.0, datetime(2026, 10, 8, 14, 29, tzinfo=HKT), "寒露"),
    (225.0, datetime(2026, 11, 7, 17, 52, tzinfo=HKT), "立冬"),
    (255.0, datetime(2026, 12, 7, 10, 53, tzinfo=HKT), "大雪"),
)


class HKO2026JieReferenceTests(unittest.TestCase):
    def test_all_12_jie_instants_within_15_minutes_of_hko(self):
        differences = []
        for longitude, expected, name in HKO_2026_JIE_TIMES:
            with self.subTest(jie=name, longitude=longitude):
                actual = solar_term_instant(2026, longitude).astimezone(HKT)
                difference = abs((actual - expected).total_seconds())
                differences.append((difference, name))
                self.assertLessEqual(difference, 15 * 60)
        self.assertLessEqual(max(differences)[0], 15 * 60)

    def test_default_manual_review_guard_covers_15_minutes_from_jie(self):
        # The current model's largest 2026 HKO residual is about 13m54s.
        # A birth instant 15 minutes from a Jie boundary must be flagged.
        boundary = solar_term_instant(2026, 315)
        result = resolve_bazi_context(boundary + timedelta(minutes=15))
        self.assertEqual(result["boundary_guard_minutes"], 20)
        self.assertTrue(result["requires_manual_verification"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Set a 20-minute provisional Jie guard and generated all-12-term 2026 HKO timestamp tests.")


# Rights-aware Tong Shu ruleset import contract. This adds no calendar rules
# or activity recommendations: it validates provenance, reuse permissions,
# coverage and review evidence before any future source data can be imported.
tongshu_module = root / "engine" / "tongshu_ruleset.py"
tongshu_module.write_text(r'''"""Rights-aware Tong Shu rule import contract; no default almanac data included.

This module deliberately validates source and rule metadata without inventing
宜忌 or auspicious-hour content. Missing matches return None, never neutral.
"""
from __future__ import annotations

from datetime import date
from urllib.parse import urlparse
from zoneinfo import ZoneInfo


POLARITIES = {-2, -1, 0, 1, 2}
DAY_OFFICERS = {"建", "除", "满", "平", "定", "执", "破", "危", "成", "收", "开", "闭"}
BRANCHES = set("子丑寅卯辰巳午未申酉戌亥")


class TongShuRulesetError(ValueError):
    """Raised when ruleset provenance or rule structure is incomplete."""


def _required_text(mapping: dict, key: str, where: str) -> str:
    value = mapping.get(key)
    if not isinstance(value, str) or not value.strip():
        raise TongShuRulesetError(f"{where}.{key} is required")
    return value.strip()


def _https_url(value: str, field: str) -> None:
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc:
        raise TongShuRulesetError(f"{field} must be an HTTPS URL")


def _iso_date(value: str, field: str) -> date:
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError) as exc:
        raise TongShuRulesetError(f"{field} must be an ISO date (YYYY-MM-DD)") from exc


def validate_ruleset(document: dict) -> dict:
    """Validate a candidate ruleset; never upgrades it to production by itself."""
    if not isinstance(document, dict):
        raise TongShuRulesetError("ruleset document must be an object")
    provenance = document.get("provenance")
    review = document.get("review")
    if not isinstance(provenance, dict) or not isinstance(review, dict):
        raise TongShuRulesetError("provenance and review objects are required")

    for field in ("ruleset_id", "name", "version", "publisher", "edition",
                  "license_name", "attribution", "calendar_convention",
                  "method_notes", "retrieved_on", "coverage_start", "coverage_end",
                  "timezone"):
        _required_text(provenance, field, "provenance")
    source_url = _required_text(provenance, "source_url", "provenance")
    license_url = _required_text(provenance, "license_url", "provenance")
    _https_url(source_url, "provenance.source_url")
    _https_url(license_url, "provenance.license_url")

    if provenance.get("commercial_reuse_allowed") is not True:
        raise TongShuRulesetError(
            "commercial_reuse_allowed must be explicitly true before bundling"
        )
    try:
        ZoneInfo(provenance["timezone"])
    except Exception as exc:
        raise TongShuRulesetError("provenance.timezone must be a valid IANA timezone") from exc

    start = _iso_date(provenance["coverage_start"], "provenance.coverage_start")
    end = _iso_date(provenance["coverage_end"], "provenance.coverage_end")
    _iso_date(provenance["retrieved_on"], "provenance.retrieved_on")
    if start > end:
        raise TongShuRulesetError("coverage_start must not be after coverage_end")

    activity_rules = document.get("activity_rules")
    hour_rules = document.get("hour_rules")
    if not isinstance(activity_rules, list) or not isinstance(hour_rules, list):
        raise TongShuRulesetError("activity_rules and hour_rules must be lists")
    if not activity_rules or not hour_rules:
        raise TongShuRulesetError("both activity_rules and hour_rules are required for a complete ruleset")

    seen_ids = set()
    for index, rule in enumerate(activity_rules):
        where = f"activity_rules[{index}]"
        if not isinstance(rule, dict):
            raise TongShuRulesetError(f"{where} must be an object")
        rule_id = _required_text(rule, "rule_id", where)
        if rule_id in seen_ids:
            raise TongShuRulesetError(f"duplicate rule_id: {rule_id}")
        seen_ids.add(rule_id)
        _required_text(rule, "activity_id", where)
        _required_text(rule, "explanation", where)
        _required_text(rule, "source_reference", where)
        if not any(rule.get(key) for key in ("day_officer", "day_branch", "month_branch")):
            raise TongShuRulesetError(f"{where} needs at least one calendar selector")
        if rule.get("day_officer") is not None and rule["day_officer"] not in DAY_OFFICERS:
            raise TongShuRulesetError(f"{where}.day_officer is invalid")
        for key in ("day_branch", "month_branch"):
            if rule.get(key) is not None and rule[key] not in BRANCHES:
                raise TongShuRulesetError(f"{where}.{key} is invalid")
        if rule.get("polarity") not in POLARITIES:
            raise TongShuRulesetError(f"{where}.polarity must be an integer from -2 to 2")

    for index, rule in enumerate(hour_rules):
        where = f"hour_rules[{index}]"
        if not isinstance(rule, dict):
            raise TongShuRulesetError(f"{where} must be an object")
        rule_id = _required_text(rule, "rule_id", where)
        if rule_id in seen_ids:
            raise TongShuRulesetError(f"duplicate rule_id: {rule_id}")
        seen_ids.add(rule_id)
        _required_text(rule, "activity_id", where)
        _required_text(rule, "explanation", where)
        _required_text(rule, "source_reference", where)
        if rule.get("hour_branch") not in BRANCHES:
            raise TongShuRulesetError(f"{where}.hour_branch is invalid")
        if rule.get("polarity") not in POLARITIES:
            raise TongShuRulesetError(f"{where}.polarity must be an integer from -2 to 2")

    independently_reviewed = review.get("independent_review") is True
    fixtures_passed = review.get("reference_fixtures_passed") is True
    return {
        "ruleset_id": provenance["ruleset_id"],
        "status": "FORECAST_ELIGIBLE" if independently_reviewed and fixtures_passed
                  else "IMPORTABLE_PENDING_INDEPENDENT_REVIEW",
        "forecast_eligible": independently_reviewed and fixtures_passed,
        "commercial_reuse_allowed": True,
        "coverage_start": start.isoformat(),
        "coverage_end": end.isoformat(),
        "timezone": provenance["timezone"],
        "activity_rule_count": len(activity_rules),
        "hour_rule_count": len(hour_rules),
        "review_evidence": {
            "independent_review": independently_reviewed,
            "reference_fixtures_passed": fixtures_passed,
        },
        "notice": "Schema validation does not establish the correctness of traditional rules or authorize use beyond the documented licence.",
    }


def matching_activity_rules(document: dict, *, activity_id: str, day_officer: str,
                            day_branch: str, month_branch: str) -> list[dict] | None:
    """Return explicit matching rules, or None when evidence is absent."""
    validate_ruleset(document)
    matches = []
    for rule in document["activity_rules"]:
        if rule["activity_id"] != activity_id:
            continue
        if rule.get("day_officer") is not None and rule["day_officer"] != day_officer:
            continue
        if rule.get("day_branch") is not None and rule["day_branch"] != day_branch:
            continue
        if rule.get("month_branch") is not None and rule["month_branch"] != month_branch:
            continue
        matches.append(rule)
    return matches or None


def matching_hour_rules(document: dict, *, activity_id: str, hour_branch: str) -> list[dict] | None:
    """Return explicit matching hour rules, or None when evidence is absent."""
    validate_ruleset(document)
    matches = [rule for rule in document["hour_rules"]
               if rule["activity_id"] == activity_id and rule["hour_branch"] == hour_branch]
    return matches or None
''', encoding="utf-8")

tongshu_test = root / "tests" / "test_tongshu_ruleset.py"
tongshu_test.write_text(r'''import unittest

from engine.tongshu_ruleset import (
    TongShuRulesetError, matching_activity_rules, matching_hour_rules,
    validate_ruleset,
)


def sample_ruleset():
    return {
        "provenance": {
            "ruleset_id": "fixture-demo-v1",
            "name": "Fixture-only demonstration rules",
            "version": "1.0",
            "publisher": "Example Publisher",
            "edition": "2026",
            "source_url": "https://example.org/source",
            "license_name": "Example commercial reuse licence",
            "license_url": "https://example.org/license",
            "commercial_reuse_allowed": True,
            "attribution": "Example Publisher, used under fixture terms",
            "calendar_convention": "Gregorian date with named Tong Shu school",
            "method_notes": "Test fixture only; not traditional advice.",
            "retrieved_on": "2026-12-23",
            "coverage_start": "2026-01-01",
            "coverage_end": "2026-12-31",
            "timezone": "Asia/Singapore",
        },
        "activity_rules": [{
            "rule_id": "activity-1", "activity_id": "travel",
            "day_officer": "成", "day_branch": None, "month_branch": None,
            "polarity": 1, "explanation": "Fixture-only example.",
            "source_reference": "example-page-1",
        }],
        "hour_rules": [{
            "rule_id": "hour-1", "activity_id": "travel", "hour_branch": "午",
            "polarity": 1, "explanation": "Fixture-only example.",
            "source_reference": "example-page-2",
        }],
        "review": {"independent_review": False, "reference_fixtures_passed": False},
    }


class TongShuRulesetContractTests(unittest.TestCase):
    def test_valid_document_is_importable_but_not_forecast_eligible(self):
        result = validate_ruleset(sample_ruleset())
        self.assertEqual(result["status"], "IMPORTABLE_PENDING_INDEPENDENT_REVIEW")
        self.assertFalse(result["forecast_eligible"])

    def test_review_and_reference_evidence_are_both_required(self):
        document = sample_ruleset()
        document["review"] = {"independent_review": True, "reference_fixtures_passed": True}
        self.assertTrue(validate_ruleset(document)["forecast_eligible"])

    def test_missing_commercial_permission_is_rejected(self):
        document = sample_ruleset()
        document["provenance"]["commercial_reuse_allowed"] = False
        with self.assertRaises(TongShuRulesetError):
            validate_ruleset(document)

    def test_missing_attribution_is_rejected(self):
        document = sample_ruleset()
        document["provenance"]["attribution"] = ""
        with self.assertRaises(TongShuRulesetError):
            validate_ruleset(document)

    def test_invalid_coverage_is_rejected(self):
        document = sample_ruleset()
        document["provenance"]["coverage_start"] = "2027-01-01"
        with self.assertRaises(TongShuRulesetError):
            validate_ruleset(document)

    def test_duplicate_rule_ids_are_rejected(self):
        document = sample_ruleset()
        document["hour_rules"][0]["rule_id"] = "activity-1"
        with self.assertRaises(TongShuRulesetError):
            validate_ruleset(document)

    def test_no_matching_activity_rule_returns_none_not_neutral(self):
        self.assertIsNone(matching_activity_rules(
            sample_ruleset(), activity_id="travel", day_officer="破",
            day_branch="子", month_branch="寅"))

    def test_matching_activity_rule_returns_source_backed_rule(self):
        result = matching_activity_rules(
            sample_ruleset(), activity_id="travel", day_officer="成",
            day_branch="子", month_branch="寅")
        self.assertEqual(result[0]["rule_id"], "activity-1")

    def test_no_matching_hour_rule_returns_none(self):
        self.assertIsNone(matching_hour_rules(
            sample_ruleset(), activity_id="travel", hour_branch="子"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Added fail-closed, provenance/licence-aware Tong Shu ruleset contract and tests. No real almanac content or auspicious recommendations were added.")


# Rights-aware Tong Shu ruleset import contract. This adds no calendar rules
# or activity recommendations: it validates provenance, reuse permissions,
# coverage and review evidence before any future source data can be imported.
tongshu_module = root / "engine" / "tongshu_ruleset.py"
tongshu_module.write_text(r'''"""Rights-aware Tong Shu rule import contract; no default almanac data included.

This module deliberately validates source and rule metadata without inventing
宜忌 or auspicious-hour content. Missing matches return None, never neutral.
"""
from __future__ import annotations

from datetime import date
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

POLARITIES = {-2, -1, 0, 1, 2}
DAY_OFFICERS = {"建", "除", "满", "平", "定", "执", "破", "危", "成", "收", "开", "闭"}
BRANCHES = set("子丑寅卯辰巳午未申酉戌亥")


class TongShuRulesetError(ValueError):
    """Raised when ruleset provenance or rule structure is incomplete."""


def _required_text(mapping: dict, key: str, where: str) -> str:
    value = mapping.get(key)
    if not isinstance(value, str) or not value.strip():
        raise TongShuRulesetError(f"{where}.{key} is required")
    return value.strip()


def _https_url(value: str, field: str) -> None:
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc:
        raise TongShuRulesetError(f"{field} must be an HTTPS URL")


def _iso_date(value: str, field: str) -> date:
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError) as exc:
        raise TongShuRulesetError(f"{field} must be an ISO date (YYYY-MM-DD)") from exc


def validate_ruleset(document: dict) -> dict:
    """Validate a candidate ruleset; never upgrades it to production by itself."""
    if not isinstance(document, dict):
        raise TongShuRulesetError("ruleset document must be an object")
    provenance = document.get("provenance")
    review = document.get("review")
    if not isinstance(provenance, dict) or not isinstance(review, dict):
        raise TongShuRulesetError("provenance and review objects are required")

    for field in ("ruleset_id", "name", "version", "publisher", "edition",
                  "license_name", "attribution", "calendar_convention",
                  "method_notes", "retrieved_on", "coverage_start", "coverage_end",
                  "timezone"):
        _required_text(provenance, field, "provenance")
    source_url = _required_text(provenance, "source_url", "provenance")
    license_url = _required_text(provenance, "license_url", "provenance")
    _https_url(source_url, "provenance.source_url")
    _https_url(license_url, "provenance.license_url")

    if provenance.get("commercial_reuse_allowed") is not True:
        raise TongShuRulesetError(
            "commercial_reuse_allowed must be explicitly true before bundling"
        )
    try:
        ZoneInfo(provenance["timezone"])
    except Exception as exc:
        raise TongShuRulesetError("provenance.timezone must be a valid IANA timezone") from exc

    start = _iso_date(provenance["coverage_start"], "provenance.coverage_start")
    end = _iso_date(provenance["coverage_end"], "provenance.coverage_end")
    _iso_date(provenance["retrieved_on"], "provenance.retrieved_on")
    if start > end:
        raise TongShuRulesetError("coverage_start must not be after coverage_end")

    activity_rules = document.get("activity_rules")
    hour_rules = document.get("hour_rules")
    if not isinstance(activity_rules, list) or not isinstance(hour_rules, list):
        raise TongShuRulesetError("activity_rules and hour_rules must be lists")
    if not activity_rules or not hour_rules:
        raise TongShuRulesetError("both activity_rules and hour_rules are required for a complete ruleset")

    seen_ids = set()
    for index, rule in enumerate(activity_rules):
        where = f"activity_rules[{index}]"
        if not isinstance(rule, dict):
            raise TongShuRulesetError(f"{where} must be an object")
        rule_id = _required_text(rule, "rule_id", where)
        if rule_id in seen_ids:
            raise TongShuRulesetError(f"duplicate rule_id: {rule_id}")
        seen_ids.add(rule_id)
        _required_text(rule, "activity_id", where)
        _required_text(rule, "explanation", where)
        _required_text(rule, "source_reference", where)
        if not any(rule.get(key) for key in ("day_officer", "day_branch", "month_branch")):
            raise TongShuRulesetError(f"{where} needs at least one calendar selector")
        if rule.get("day_officer") is not None and rule["day_officer"] not in DAY_OFFICERS:
            raise TongShuRulesetError(f"{where}.day_officer is invalid")
        for key in ("day_branch", "month_branch"):
            if rule.get(key) is not None and rule[key] not in BRANCHES:
                raise TongShuRulesetError(f"{where}.{key} is invalid")
        if rule.get("polarity") not in POLARITIES:
            raise TongShuRulesetError(f"{where}.polarity must be an integer from -2 to 2")

    for index, rule in enumerate(hour_rules):
        where = f"hour_rules[{index}]"
        if not isinstance(rule, dict):
            raise TongShuRulesetError(f"{where} must be an object")
        rule_id = _required_text(rule, "rule_id", where)
        if rule_id in seen_ids:
            raise TongShuRulesetError(f"duplicate rule_id: {rule_id}")
        seen_ids.add(rule_id)
        _required_text(rule, "activity_id", where)
        _required_text(rule, "explanation", where)
        _required_text(rule, "source_reference", where)
        if rule.get("hour_branch") not in BRANCHES:
            raise TongShuRulesetError(f"{where}.hour_branch is invalid")
        if rule.get("polarity") not in POLARITIES:
            raise TongShuRulesetError(f"{where}.polarity must be an integer from -2 to 2")

    independently_reviewed = review.get("independent_review") is True
    fixtures_passed = review.get("reference_fixtures_passed") is True
    return {
        "ruleset_id": provenance["ruleset_id"],
        "status": "FORECAST_ELIGIBLE" if independently_reviewed and fixtures_passed
                  else "IMPORTABLE_PENDING_INDEPENDENT_REVIEW",
        "forecast_eligible": independently_reviewed and fixtures_passed,
        "commercial_reuse_allowed": True,
        "coverage_start": start.isoformat(),
        "coverage_end": end.isoformat(),
        "timezone": provenance["timezone"],
        "activity_rule_count": len(activity_rules),
        "hour_rule_count": len(hour_rules),
        "review_evidence": {
            "independent_review": independently_reviewed,
            "reference_fixtures_passed": fixtures_passed,
        },
        "notice": "Schema validation does not establish the correctness of traditional rules or authorize use beyond the documented licence.",
    }


def matching_activity_rules(document: dict, *, activity_id: str, day_officer: str,
                            day_branch: str, month_branch: str) -> list[dict] | None:
    """Return explicit matching rules, or None when evidence is absent."""
    validate_ruleset(document)
    matches = []
    for rule in document["activity_rules"]:
        if rule["activity_id"] != activity_id:
            continue
        if rule.get("day_officer") is not None and rule["day_officer"] != day_officer:
            continue
        if rule.get("day_branch") is not None and rule["day_branch"] != day_branch:
            continue
        if rule.get("month_branch") is not None and rule["month_branch"] != month_branch:
            continue
        matches.append(rule)
    return matches or None


def matching_hour_rules(document: dict, *, activity_id: str, hour_branch: str) -> list[dict] | None:
    """Return explicit matching hour rules, or None when evidence is absent."""
    validate_ruleset(document)
    matches = [rule for rule in document["hour_rules"]
               if rule["activity_id"] == activity_id and rule["hour_branch"] == hour_branch]
    return matches or None
''', encoding="utf-8")

tongshu_test = root / "tests" / "test_tongshu_ruleset.py"
tongshu_test.write_text(r'''import unittest

from engine.tongshu_ruleset import (
    TongShuRulesetError, matching_activity_rules, matching_hour_rules,
    validate_ruleset,
)


def sample_ruleset():
    return {
        "provenance": {
            "ruleset_id": "fixture-demo-v1",
            "name": "Fixture-only demonstration rules",
            "version": "1.0",
            "publisher": "Example Publisher",
            "edition": "2026",
            "source_url": "https://example.org/source",
            "license_name": "Example commercial reuse licence",
            "license_url": "https://example.org/license",
            "commercial_reuse_allowed": True,
            "attribution": "Example Publisher, used under fixture terms",
            "calendar_convention": "Gregorian date with named Tong Shu school",
            "method_notes": "Test fixture only; not traditional advice.",
            "retrieved_on": "2026-12-23",
            "coverage_start": "2026-01-01",
            "coverage_end": "2026-12-31",
            "timezone": "Asia/Singapore",
        },
        "activity_rules": [{
            "rule_id": "activity-1", "activity_id": "travel",
            "day_officer": "成", "day_branch": None, "month_branch": None,
            "polarity": 1, "explanation": "Fixture-only example.",
            "source_reference": "example-page-1",
        }],
        "hour_rules": [{
            "rule_id": "hour-1", "activity_id": "travel", "hour_branch": "午",
            "polarity": 1, "explanation": "Fixture-only example.",
            "source_reference": "example-page-2",
        }],
        "review": {"independent_review": False, "reference_fixtures_passed": False},
    }


class TongShuRulesetContractTests(unittest.TestCase):
    def test_valid_document_is_importable_but_not_forecast_eligible(self):
        result = validate_ruleset(sample_ruleset())
        self.assertEqual(result["status"], "IMPORTABLE_PENDING_INDEPENDENT_REVIEW")
        self.assertFalse(result["forecast_eligible"])

    def test_review_and_reference_evidence_are_both_required(self):
        document = sample_ruleset()
        document["review"] = {"independent_review": True, "reference_fixtures_passed": True}
        self.assertTrue(validate_ruleset(document)["forecast_eligible"])

    def test_missing_commercial_permission_is_rejected(self):
        document = sample_ruleset()
        document["provenance"]["commercial_reuse_allowed"] = False
        with self.assertRaises(TongShuRulesetError):
            validate_ruleset(document)

    def test_missing_attribution_is_rejected(self):
        document = sample_ruleset()
        document["provenance"]["attribution"] = ""
        with self.assertRaises(TongShuRulesetError):
            validate_ruleset(document)

    def test_invalid_coverage_is_rejected(self):
        document = sample_ruleset()
        document["provenance"]["coverage_start"] = "2027-01-01"
        with self.assertRaises(TongShuRulesetError):
            validate_ruleset(document)

    def test_duplicate_rule_ids_are_rejected(self):
        document = sample_ruleset()
        document["hour_rules"][0]["rule_id"] = "activity-1"
        with self.assertRaises(TongShuRulesetError):
            validate_ruleset(document)

    def test_no_matching_activity_rule_returns_none_not_neutral(self):
        self.assertIsNone(matching_activity_rules(
            sample_ruleset(), activity_id="travel", day_officer="破",
            day_branch="子", month_branch="寅"))

    def test_matching_activity_rule_returns_source_backed_rule(self):
        result = matching_activity_rules(
            sample_ruleset(), activity_id="travel", day_officer="成",
            day_branch="子", month_branch="寅")
        self.assertEqual(result[0]["rule_id"], "activity-1")

    def test_no_matching_hour_rule_returns_none(self):
        self.assertIsNone(matching_hour_rules(
            sample_ruleset(), activity_id="travel", hour_branch="子"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Generated Tong Shu ruleset provenance validator and fail-closed tests; no real almanac data is included.")


# Tighten Tong Shu import contract: reject bool-as-integer polarity and never
# match rules outside the source's explicitly documented coverage window.
patch_source_file("engine/tongshu_ruleset.py", [
    (
        '        if rule.get("polarity") not in POLARITIES:',
        '        if type(rule.get("polarity")) is not int or rule.get("polarity") not in POLARITIES:',
        "require integer activity polarity",
    ),
    (
        '        if rule.get("polarity") not in POLARITIES:',
        '        if type(rule.get("polarity")) is not int or rule.get("polarity") not in POLARITIES:',
        "require integer hour polarity",
    ),
    (
        'def matching_activity_rules(document: dict, *, activity_id: str, day_officer: str,\n                            day_branch: str, month_branch: str) -> list[dict] | None:\n',
        'def matching_activity_rules(document: dict, *, on_date: date, activity_id: str, day_officer: str,\n                            day_branch: str, month_branch: str) -> list[dict] | None:\n',
        "require date for activity coverage matching",
    ),
    (
        '    validate_ruleset(document)\n    matches = []\n    for rule in document["activity_rules"]:\n',
        '    validate_ruleset(document)\n    if not _date_is_covered(document, on_date):\n        return None\n    matches = []\n    for rule in document["activity_rules"]:\n',
        "fail closed outside activity coverage",
    ),
    (
        'def matching_hour_rules(document: dict, *, activity_id: str, hour_branch: str) -> list[dict] | None:\n',
        'def matching_hour_rules(document: dict, *, on_date: date, activity_id: str, hour_branch: str) -> list[dict] | None:\n',
        "require date for hour coverage matching",
    ),
    (
        '    validate_ruleset(document)\n    matches = [rule for rule in document["hour_rules"]\n',
        '    validate_ruleset(document)\n    if not _date_is_covered(document, on_date):\n        return None\n    matches = [rule for rule in document["hour_rules"]\n',
        "fail closed outside hour coverage",
    ),
    (
        'def matching_activity_rules(document: dict, *, on_date: date, activity_id: str, day_officer: str,',
        'def _date_is_covered(document: dict, on_date: date) -> bool:\n    if not isinstance(on_date, date):\n        raise TongShuRulesetError("on_date must be a date object")\n    start = date.fromisoformat(document["provenance"]["coverage_start"])\n    end = date.fromisoformat(document["provenance"]["coverage_end"])\n    return start <= on_date <= end\n\n\ndef matching_activity_rules(document: dict, *, on_date: date, activity_id: str, day_officer: str,',
        "add explicit coverage predicate",
    ),
])

patch_source_file("tests/test_tongshu_ruleset.py", [
    (
        'sample_ruleset(), activity_id="travel", day_officer="破",',
        'sample_ruleset(), on_date=__import__("datetime").date(2026, 6, 1), activity_id="travel", day_officer="破",',
        "pass date for unmatched activity",
    ),
    (
        'sample_ruleset(), activity_id="travel", day_officer="成",',
        'sample_ruleset(), on_date=__import__("datetime").date(2026, 6, 1), activity_id="travel", day_officer="成",',
        "pass date for matched activity",
    ),
    (
        'sample_ruleset(), activity_id="travel", hour_branch="子"))',
        'sample_ruleset(), on_date=__import__("datetime").date(2026, 6, 1), activity_id="travel", hour_branch="子"))',
        "pass date for unmatched hour",
    ),
    (
        '    def test_no_matching_hour_rule_returns_none(self):',
        '    def test_rules_outside_coverage_return_none(self):\n        document = sample_ruleset()\n        on_date = __import__("datetime").date(2027, 1, 1)\n        self.assertIsNone(matching_activity_rules(document, on_date=on_date, activity_id="travel", day_officer="成", day_branch="子", month_branch="寅"))\n        self.assertIsNone(matching_hour_rules(document, on_date=on_date, activity_id="travel", hour_branch="午"))\n\n    def test_no_hour_match_returns_none(self):',
        "test out-of-coverage rules fail closed",
    ),
])


# Tong Shu cannot be forecast-eligible unless both activity and hour data,
# coverage/timezone conventions, a named school, and independent fixtures pass.
patch_source_file("engine/readiness.py", [
    (
        '"tongshu": ("method_selected", "licensed_activity_data", "reference_fixtures", "independent_review"),',
        '"tongshu": ("method_selected", "school_selected", "licensed_activity_data", "licensed_hour_data", "source_coverage", "timezone_validation", "reference_fixtures", "independent_review"),',
        "require complete rights-cleared Tong Shu activity and hour evidence",
    ),
])

patch_source_file("tests/test_release_readiness.py", [
    (
        '    def test_unknown_engine_rejected(self):\n',
        '    def test_tongshu_requires_licensed_activity_and_hour_data(self):\n        result = evaluate_engine("tongshu", {"method_selected": True, "school_selected": True, "licensed_activity_data": True, "reference_fixtures": True, "independent_review": True})\n        self.assertFalse(result["release_ready"])\n        self.assertIn("licensed_hour_data", result["missing_evidence"])\n        self.assertIn("source_coverage", result["missing_evidence"])\n\n    def test_unknown_engine_rejected(self):\n',
        "test Tong Shu hour-data release gate",
    ),
])


# The chart builder exposes its own guard parameter; keep its default aligned
# with the 20-minute guard enforced by the solar-term resolver.
patch_source_file("engine/bazi_chart.py", [
    (
        "boundary_guard_minutes: int = 10",
        "boundary_guard_minutes: int = 20",
        "align birth chart boundary guard with resolver",
    ),
])

patch_source_file("tests/test_hko_2026_jie_times.py", [
    (
        'from engine.solar_terms import solar_term_instant, resolve_bazi_context\n',
        'from engine.solar_terms import solar_term_instant, resolve_bazi_context\nfrom engine.bazi_chart import calculate_four_pillars\n',
        "import chart builder for guard integration test",
    ),
    (
        '    def test_default_manual_review_guard_covers_15_minutes_from_jie(self):\n',
        '    def test_chart_builder_uses_20_minute_manual_review_guard(self):\n        boundary = solar_term_instant(2026, 315)\n        chart = calculate_four_pillars(boundary + timedelta(minutes=15))\n        self.assertEqual(chart["solar_term_context"]["boundary_guard_minutes"], 20)\n        self.assertTrue(chart["solar_term_context"]["requires_manual_verification"])\n\n    def test_default_manual_review_guard_covers_15_minutes_from_jie(self):\n',
        "verify birth chart builder passes widened guard",
    ),
])


# Expand independent Day Pillar comparisons with HKO Almanac 2024 entries.
# These daily 干支 labels are transcribed from the January, March and July
# calendar pages; expected labels are external observations, not engine output.
hko_2024_day_fixture = root / "tests" / "test_hko_2024_day_pillar_fixtures.py"
hko_2024_day_fixture.write_text(r'''"""Independent Day Pillar fixtures transcribed from HKO Almanac 2024."""
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar

# HKO Almanac 2024 daily calendar cells:
# January 1–4; March 17–24; July 7–11 and July 28–30.
HKO_2024_DAY_PILLARS = (
    (date(2024, 1, 1), "甲子"),
    (date(2024, 1, 2), "乙丑"),
    (date(2024, 1, 3), "丙寅"),
    (date(2024, 1, 4), "丁卯"),
    (date(2024, 3, 17), "庚辰"),
    (date(2024, 3, 18), "辛巳"),
    (date(2024, 3, 19), "壬午"),
    (date(2024, 3, 20), "癸未"),
    (date(2024, 3, 21), "甲申"),
    (date(2024, 3, 22), "乙酉"),
    (date(2024, 3, 23), "丙戌"),
    (date(2024, 3, 24), "丁亥"),
    (date(2024, 7, 7), "壬申"),
    (date(2024, 7, 8), "癸酉"),
    (date(2024, 7, 9), "甲戌"),
    (date(2024, 7, 10), "乙亥"),
    (date(2024, 7, 11), "丙子"),
    (date(2024, 7, 28), "癸巳"),
    (date(2024, 7, 29), "甲午"),
    (date(2024, 7, 30), "乙未"),
)


class HKO2024DayPillarReferenceTests(unittest.TestCase):
    def test_day_pillars_match_hko_daily_calendar_labels(self):
        for civil_date, expected in HKO_2024_DAY_PILLARS:
            with self.subTest(civil_date=civil_date):
                self.assertEqual(day_pillar(civil_date, time(12, 0)).chinese, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Created 20 independent HKO 2024 daily Ganzhi fixtures.")


# Add a consecutive 15-day HKO 2023 daily Ganzhi comparison sample.
hko_2023_day_fixture = root / "tests" / "test_hko_2023_day_pillar_fixtures.py"
hko_2023_day_fixture.write_text(r'''"""Independent Day Pillar fixtures transcribed from HKO Almanac 2023."""
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar

# HKO Almanac 2023 December daily calendar, 1–15 December.
HKO_2023_DAY_PILLARS = (
    (date(2023, 12, 1), "癸巳"),
    (date(2023, 12, 2), "甲午"),
    (date(2023, 12, 3), "乙未"),
    (date(2023, 12, 4), "丙申"),
    (date(2023, 12, 5), "丁酉"),
    (date(2023, 12, 6), "戊戌"),
    (date(2023, 12, 7), "己亥"),
    (date(2023, 12, 8), "庚子"),
    (date(2023, 12, 9), "辛丑"),
    (date(2023, 12, 10), "壬寅"),
    (date(2023, 12, 11), "癸卯"),
    (date(2023, 12, 12), "甲辰"),
    (date(2023, 12, 13), "乙巳"),
    (date(2023, 12, 14), "丙午"),
    (date(2023, 12, 15), "丁未"),
)


class HKO2023DayPillarReferenceTests(unittest.TestCase):
    def test_day_pillars_match_hko_daily_calendar_labels(self):
        for civil_date, expected in HKO_2023_DAY_PILLARS:
            with self.subTest(civil_date=civil_date):
                self.assertEqual(day_pillar(civil_date, time(12, 0)).chinese, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Created 15 consecutive independent HKO 2023 daily Ganzhi fixtures.")


# Harden evidence aggregation against malformed or non-finite rule signals.
scoring_path = root / "engine" / "scoring.py"
scoring_path.write_text(r'''"""Evidence-based interpretive aggregation with strict input validation.

Signals must be supplied by verified rule modules. Missing evidence produces
no score. The output is an interpretive index, never a probability.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import isfinite
from typing import Iterable


@dataclass(frozen=True)
class Signal:
    source: str
    category: str
    value: float       # -2 very unfavourable .. +2 very favourable
    weight: float      # non-negative rule strength
    confidence: float  # 0..1 evidence/input confidence
    correlation_group: str
    explanation: str


def _valid_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and isfinite(value)


def _validate_signal(signal: Signal) -> None:
    if not isinstance(signal, Signal):
        raise TypeError("every evidence item must be a Signal")
    for field in ("source", "category", "correlation_group", "explanation"):
        value = getattr(signal, field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Signal.{field} must be a non-empty string")
    if not _valid_number(signal.value) or not -2 <= signal.value <= 2:
        raise ValueError("Signal.value must be a finite number from -2 to 2")
    if not _valid_number(signal.weight) or signal.weight < 0:
        raise ValueError("Signal.weight must be a finite non-negative number")
    if not _valid_number(signal.confidence) or not 0 <= signal.confidence <= 1:
        raise ValueError("Signal.confidence must be a finite number from 0 to 1")


def aggregate(signals: Iterable[Signal], *, category: str) -> dict:
    if not isinstance(category, str) or not category.strip():
        raise ValueError("category must be a non-empty string")
    all_signals = list(signals)
    for signal in all_signals:
        _validate_signal(signal)
    relevant = [s for s in all_signals if s.category == category]
    if not relevant:
        return {"category": category, "score": None, "confidence": 0.0,
                "status": "INSUFFICIENT_VERIFIED_EVIDENCE", "signals_used": 0,
                "explanations": []}
    # Within each correlation group, retain the strongest absolute signal;
    # do not let multiple restatements of the same fact multiply its vote.
    grouped = {}
    for s in relevant:
        old = grouped.get(s.correlation_group)
        if old is None or abs(s.value) * s.weight > abs(old.value) * old.weight:
            grouped[s.correlation_group] = s
    used = list(grouped.values())
    denom = sum(s.weight for s in used)
    if denom <= 0:
        return {"category": category, "score": None, "confidence": 0.0,
                "status": "INSUFFICIENT_WEIGHTED_EVIDENCE", "signals_used": 0,
                "explanations": []}
    raw = sum(s.value * s.weight for s in used) / denom
    score = round(50 + raw * 25)
    confidence = sum(s.confidence * s.weight for s in used) / denom
    return {"category": category, "score": max(0, min(100, score)),
            "confidence": round(confidence, 3), "status": "INTERPRETIVE_INDEX_NOT_PROBABILITY",
            "signals_used": len(used), "correlation_groups": len(grouped),
            "explanations": [s.explanation for s in used]}


def combine_categories(results: list[dict]) -> dict:
    valid = [r for r in results if r.get("score") is not None]
    if not valid:
        return {"overall_score": None, "status": "INSUFFICIENT_VERIFIED_EVIDENCE"}
    # Equal category weight until empirically reviewed; no fabricated zeros.
    return {"overall_score": round(sum(r["score"] for r in valid) / len(valid)),
            "coverage": f"{len(valid)}/{len(results)} categories",
            "status": "INTERPRETIVE_INDEX_NOT_PROBABILITY"}
''', encoding="utf-8")
scoring_tests = root / "tests" / "test_scoring_validation.py"
scoring_tests.write_text(r'''"""Strict validation tests for evidence-based scoring inputs."""
import math
import unittest

from engine.scoring import Signal, aggregate


def valid_signal(**overrides):
    values = {
        "source": "fixture-source",
        "category": "career",
        "value": 1.0,
        "weight": 1.0,
        "confidence": 0.8,
        "correlation_group": "bazi-day-master",
        "explanation": "A documented test signal.",
    }
    values.update(overrides)
    return Signal(**values)


class ScoringValidationTests(unittest.TestCase):
    def test_valid_signal_produces_interpretive_index(self):
        result = aggregate([valid_signal()], category="career")
        self.assertEqual(result["score"], 75)
        self.assertEqual(result["signals_used"], 1)
        self.assertEqual(result["status"], "INTERPRETIVE_INDEX_NOT_PROBABILITY")

    def test_missing_evidence_stays_null(self):
        result = aggregate([], category="career")
        self.assertIsNone(result["score"])
        self.assertEqual(result["status"], "INSUFFICIENT_VERIFIED_EVIDENCE")

    def test_boolean_numeric_values_are_rejected(self):
        for field in ("value", "weight", "confidence"):
            with self.subTest(field=field):
                with self.assertRaises(ValueError):
                    aggregate([valid_signal(**{field: True})], category="career")

    def test_non_finite_numeric_values_are_rejected(self):
        for field in ("value", "weight", "confidence"):
            for number in (math.nan, math.inf, -math.inf):
                with self.subTest(field=field, number=number):
                    with self.assertRaises(ValueError):
                        aggregate([valid_signal(**{field: number})], category="career")

    def test_out_of_range_values_are_rejected(self):
        cases = (("value", 2.1), ("value", -2.1), ("weight", -0.1),
                 ("confidence", 1.1), ("confidence", -0.1))
        for field, number in cases:
            with self.subTest(field=field, number=number):
                with self.assertRaises(ValueError):
                    aggregate([valid_signal(**{field: number})], category="career")

    def test_required_provenance_and_correlation_fields_are_rejected_when_blank(self):
        for field in ("source", "category", "correlation_group", "explanation"):
            with self.subTest(field=field):
                with self.assertRaises(ValueError):
                    aggregate([valid_signal(**{field: "  "})], category="career")

    def test_non_signal_objects_are_rejected(self):
        with self.assertRaises(TypeError):
            aggregate([{"category": "career", "value": 1}], category="career")

    def test_zero_weight_evidence_does_not_create_a_score(self):
        result = aggregate([valid_signal(weight=0)], category="career")
        self.assertIsNone(result["score"])
        self.assertEqual(result["status"], "INSUFFICIENT_WEIGHTED_EVIDENCE")

    def test_correlated_restatements_do_not_multiply_the_vote(self):
        first = valid_signal(value=1.0, weight=1.0, explanation="First statement.")
        second = valid_signal(value=2.0, weight=1.0, explanation="Restatement.")
        result = aggregate([first, second], category="career")
        self.assertEqual(result["signals_used"], 1)
        self.assertEqual(result["score"], 100)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Replaced scoring.py with strict finite-value and evidence-metadata validation; added nine regression tests.")


# Finalize scoring as fail-closed: no production index until its policy is approved.
scoring_path.write_text(r'''"""Evidence aggregation; score emission is disabled pending policy approval."""
from __future__ import annotations
from dataclasses import dataclass
from math import isfinite
from typing import Iterable


@dataclass(frozen=True)
class Signal:
    source: str
    category: str
    value: float
    weight: float
    confidence: float
    correlation_group: str
    explanation: str


def _finite_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and isfinite(value)


def _validate_signal(signal: Signal) -> None:
    if not isinstance(signal, Signal):
        raise TypeError("every evidence item must be a Signal")
    for field in ("source", "category", "correlation_group", "explanation"):
        value = getattr(signal, field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Signal.{field} must be a non-empty string")
    if not _finite_number(signal.value) or not -2 <= signal.value <= 2:
        raise ValueError("Signal.value must be a finite number from -2 to 2")
    if not _finite_number(signal.weight) or signal.weight < 0:
        raise ValueError("Signal.weight must be finite and non-negative")
    if not _finite_number(signal.confidence) or not 0 <= signal.confidence <= 1:
        raise ValueError("Signal.confidence must be finite and from 0 to 1")


def aggregate(signals: Iterable[Signal], *, category: str,
              policy_approved: bool = False) -> dict:
    if not isinstance(category, str) or not category.strip():
        raise ValueError("category must be a non-empty string")
    items = list(signals)
    for item in items:
        _validate_signal(item)
    relevant = [s for s in items if s.category == category]
    if not relevant:
        return {"category": category, "score": None, "confidence": None,
                "status": "INSUFFICIENT_VERIFIED_EVIDENCE", "signals_used": 0,
                "conflicts": [], "explanations": []}

    # A correlation group is one underlying evidence family. If it contains
    # both favourable and unfavourable signals, preserve the conflict instead
    # of silently choosing whichever has the largest magnitude.
    by_group = {}
    for signal in relevant:
        by_group.setdefault(signal.correlation_group, []).append(signal)
    selected, conflicts = [], []
    for group, group_signals in by_group.items():
        signs = {1 if s.value > 0 else -1 for s in group_signals if s.value != 0}
        if len(signs) > 1:
            conflicts.append({"correlation_group": group,
                              "explanations": [s.explanation for s in group_signals]})
            continue
        selected.append(max(group_signals,
                            key=lambda s: abs(s.value) * s.weight))

    if not selected:
        return {"category": category, "score": None, "confidence": None,
                "status": "CONFLICTING_EVIDENCE", "signals_used": 0,
                "conflicts": conflicts, "explanations": []}

    denom = sum(s.weight for s in selected)
    if denom <= 0:
        return {"category": category, "score": None, "confidence": None,
                "status": "INSUFFICIENT_WEIGHTED_EVIDENCE", "signals_used": 0,
                "conflicts": conflicts, "explanations": []}

    weighted_value = sum(s.value * s.weight for s in selected) / denom
    confidence = sum(s.confidence * s.weight for s in selected) / denom
    base = {"category": category, "score": None, "confidence": round(confidence, 3),
            "signals_used": len(selected), "conflicts": conflicts,
            "explanations": [s.explanation for s in selected]}
    if not policy_approved:
        return {**base, "status": "SCORING_POLICY_NOT_APPROVED",
                "favourability_indicator": ("FAVOURABLE" if weighted_value > 0 else
                                            "UNFAVOURABLE" if weighted_value < 0 else "MIXED_OR_NEUTRAL")}
    score = round(50 + weighted_value * 25)
    return {**base, "score": max(0, min(100, score)),
            "status": "INTERPRETIVE_INDEX_NOT_PROBABILITY"}


def combine_categories(results: list[dict], *, policy_approved: bool = False) -> dict:
    if not isinstance(results, list):
        raise TypeError("results must be a list")
    if not policy_approved:
        return {"overall_score": None, "status": "SCORING_POLICY_NOT_APPROVED"}
    valid = []
    for result in results:
        if not isinstance(result, dict):
            raise TypeError("each category result must be a dictionary")
        score = result.get("score")
        if result.get("status") == "INTERPRETIVE_INDEX_NOT_PROBABILITY":
            if not _finite_number(score) or not 0 <= score <= 100:
                raise ValueError("approved category scores must be finite values from 0 to 100")
            valid.append(score)
    if not valid:
        return {"overall_score": None, "status": "INSUFFICIENT_VERIFIED_EVIDENCE",
                "coverage": f"0/{len(results)} categories"}
    return {"overall_score": round(sum(valid) / len(valid)),
            "coverage": f"{len(valid)}/{len(results)} categories",
            "status": "INTERPRETIVE_INDEX_NOT_PROBABILITY"}
''', encoding="utf-8")

scoring_tests.write_text(r'''"""Regression tests for fail-closed evidence aggregation."""
import math
import unittest

from engine.scoring import Signal, aggregate, combine_categories


def signal(**overrides):
    values = {"source": "fixture-source", "category": "career", "value": 1.0,
              "weight": 1.0, "confidence": 0.8,
              "correlation_group": "bazi-day-master",
              "explanation": "A documented test signal."}
    values.update(overrides)
    return Signal(**values)


class ScoringValidationTests(unittest.TestCase):
    def test_scoring_is_disabled_until_policy_approval(self):
        result = aggregate([signal()], category="career")
        self.assertIsNone(result["score"])
        self.assertEqual(result["status"], "SCORING_POLICY_NOT_APPROVED")
        self.assertEqual(result["favourability_indicator"], "FAVOURABLE")

    def test_approved_test_policy_can_emit_an_interpretive_index(self):
        result = aggregate([signal()], category="career", policy_approved=True)
        self.assertEqual(result["score"], 75)
        self.assertEqual(result["status"], "INTERPRETIVE_INDEX_NOT_PROBABILITY")

    def test_missing_evidence_stays_null(self):
        result = aggregate([], category="career", policy_approved=True)
        self.assertIsNone(result["score"])
        self.assertEqual(result["status"], "INSUFFICIENT_VERIFIED_EVIDENCE")

    def test_boolean_numeric_values_are_rejected(self):
        for field in ("value", "weight", "confidence"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                aggregate([signal(**{field: True})], category="career")

    def test_non_finite_numeric_values_are_rejected(self):
        for field in ("value", "weight", "confidence"):
            for number in (math.nan, math.inf, -math.inf):
                with self.subTest(field=field, number=number), self.assertRaises(ValueError):
                    aggregate([signal(**{field: number})], category="career")

    def test_out_of_range_values_are_rejected(self):
        for field, number in (("value", 2.1), ("value", -2.1), ("weight", -0.1),
                              ("confidence", 1.1), ("confidence", -0.1)):
            with self.subTest(field=field, number=number), self.assertRaises(ValueError):
                aggregate([signal(**{field: number})], category="career")

    def test_blank_provenance_fields_are_rejected(self):
        for field in ("source", "category", "correlation_group", "explanation"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                aggregate([signal(**{field: " "})], category="career")

    def test_non_signal_objects_are_rejected(self):
        with self.assertRaises(TypeError):
            aggregate([{"category": "career", "value": 1}], category="career")

    def test_zero_weight_evidence_does_not_create_a_score(self):
        result = aggregate([signal(weight=0)], category="career", policy_approved=True)
        self.assertIsNone(result["score"])
        self.assertEqual(result["status"], "INSUFFICIENT_WEIGHTED_EVIDENCE")

    def test_correlated_restatements_do_not_multiply_the_vote(self):
        result = aggregate([signal(value=1), signal(value=2)],
                           category="career", policy_approved=True)
        self.assertEqual(result["signals_used"], 1)
        self.assertEqual(result["score"], 100)

    def test_conflicting_correlated_signals_are_preserved_not_hidden(self):
        result = aggregate([signal(value=1), signal(value=-1, explanation="Opposing evidence")],
                           category="career", policy_approved=True)
        self.assertIsNone(result["score"])
        self.assertEqual(result["status"], "CONFLICTING_EVIDENCE")
        self.assertEqual(len(result["conflicts"]), 1)

    def test_overall_score_is_disabled_until_policy_approval(self):
        result = combine_categories([{"score": 80, "status": "INTERPRETIVE_INDEX_NOT_PROBABILITY"}])
        self.assertIsNone(result["overall_score"])
        self.assertEqual(result["status"], "SCORING_POLICY_NOT_APPROVED")

    def test_overall_score_ignores_missing_categories_not_as_zero(self):
        results = [{"score": 80, "status": "INTERPRETIVE_INDEX_NOT_PROBABILITY"},
                   {"score": None, "status": "INSUFFICIENT_VERIFIED_EVIDENCE"}]
        combined = combine_categories(results, policy_approved=True)
        self.assertEqual(combined["overall_score"], 80)
        self.assertEqual(combined["coverage"], "1/2 categories")

    def test_invalid_approved_category_score_is_rejected(self):
        with self.assertRaises(ValueError):
            combine_categories([{"score": math.nan,
                                 "status": "INTERPRETIVE_INDEX_NOT_PROBABILITY"}],
                               policy_approved=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Scoring now fails closed until an explicit policy approval, preserves correlated conflicts, and validates combined scores.")


# Add a consecutive 15-day HKO 2027 daily Ganzhi comparison sample.
hko_2027_day_fixture = root / "tests" / "test_hko_2027_day_pillar_fixtures.py"
hko_2027_day_fixture.write_text(r'''"""Independent Day Pillar fixtures transcribed from HKO Almanac 2027."""
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar

# HKO Almanac 2027 March daily calendar, 1–15 March.
HKO_2027_DAY_PILLARS = (
    (date(2027, 3, 1), "己卯"),
    (date(2027, 3, 2), "庚辰"),
    (date(2027, 3, 3), "辛巳"),
    (date(2027, 3, 4), "壬午"),
    (date(2027, 3, 5), "癸未"),
    (date(2027, 3, 6), "甲申"),
    (date(2027, 3, 7), "乙酉"),
    (date(2027, 3, 8), "丙戌"),
    (date(2027, 3, 9), "丁亥"),
    (date(2027, 3, 10), "戊子"),
    (date(2027, 3, 11), "己丑"),
    (date(2027, 3, 12), "庚寅"),
    (date(2027, 3, 13), "辛卯"),
    (date(2027, 3, 14), "壬辰"),
    (date(2027, 3, 15), "癸巳"),
)


class HKO2027DayPillarReferenceTests(unittest.TestCase):
    def test_day_pillars_match_hko_daily_calendar_labels(self):
        for civil_date, expected in HKO_2027_DAY_PILLARS:
            with self.subTest(civil_date=civil_date):
                self.assertEqual(day_pillar(civil_date, time(12, 0)).chinese, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Created 15 consecutive independent HKO 2027 daily Ganzhi fixtures.")


# Align the legacy scoring test with the deliberately fail-closed production
# default. Numeric output is exercised only by explicit policy-approved tests.
patch_source_file("tests/test_remaining_modules.py", [
    (
        '        self.assertEqual(r[\'score\'],100)\n',
        '        self.assertIsNone(r[\'score\'])\n'
        '        self.assertEqual(r[\'status\'], \'SCORING_POLICY_NOT_APPROVED\')\n',
        "legacy scoring test now verifies disabled-by-default numeric score",
    ),
])


# Harden local backup/restore: full journal export, schema validation, and
# transactional replacement so repeated restores do not duplicate entries.
storage_path = root / "engine" / "storage.py"
storage_path.write_text(r'''"""Local SQLite persistence for profiles and forecast journal entries."""
from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

BACKUP_FORMAT = "my-luck-forecast-backup-v1"
MAX_BACKUP_ENTRIES = 100_000


def _json_text(value, label: str) -> str:
    try:
        return json.dumps(value, ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label} must contain JSON-compatible finite values") from exc


class LocalStore:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._db() as db:
            db.executescript("""
            CREATE TABLE IF NOT EXISTS profile (
                id INTEGER PRIMARY KEY CHECK(id=1),
                payload TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS journal (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                entry_type TEXT NOT NULL,
                payload TEXT NOT NULL
            );
            """)

    def _connect(self):
        db = sqlite3.connect(self.path)
        db.row_factory = sqlite3.Row
        return db

    @contextmanager
    def _db(self):
        db = self._connect()
        try:
            yield db
            db.commit()
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()

    def save_profile(self, profile: dict):
        if not isinstance(profile, dict):
            raise ValueError("profile must be an object")
        payload = _json_text(profile, "profile")
        stamp = datetime.now(timezone.utc).isoformat()
        with self._db() as db:
            db.execute(
                """INSERT INTO profile(id,payload,updated_at) VALUES(1,?,?)
                   ON CONFLICT(id) DO UPDATE SET
                   payload=excluded.payload, updated_at=excluded.updated_at""",
                (payload, stamp),
            )

    def load_profile(self):
        with self._db() as db:
            row = db.execute("SELECT payload FROM profile WHERE id=1").fetchone()
        return json.loads(row["payload"]) if row else None

    def add_journal(self, entry_type: str, payload: dict) -> int:
        if not isinstance(entry_type, str) or not entry_type.strip():
            raise ValueError("entry_type is required")
        if len(entry_type) > 80:
            raise ValueError("entry_type must be at most 80 characters")
        if not isinstance(payload, dict):
            raise ValueError("journal payload must be an object")
        encoded = _json_text(payload, "journal payload")
        stamp = datetime.now(timezone.utc).isoformat()
        with self._db() as db:
            cur = db.execute(
                "INSERT INTO journal(created_at,entry_type,payload) VALUES(?,?,?)",
                (stamp, entry_type.strip(), encoded),
            )
            return int(cur.lastrowid)

    def list_journal(self, limit: int = 100) -> list[dict]:
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= MAX_BACKUP_ENTRIES:
            raise ValueError(f"limit must be between 1 and {MAX_BACKUP_ENTRIES}")
        with self._db() as db:
            rows = db.execute(
                "SELECT id,created_at,entry_type,payload FROM journal ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [{**dict(row), "payload": json.loads(row["payload"])} for row in rows]

    def export_json(self) -> dict:
        # Backups must include the entire journal, not only the UI's recent page.
        return {
            "format": BACKUP_FORMAT,
            "profile": self.load_profile(),
            "journal": self.list_journal(MAX_BACKUP_ENTRIES),
        }

    def import_json(self, data: dict):
        if not isinstance(data, dict) or data.get("format") != BACKUP_FORMAT:
            raise ValueError("Unsupported backup format")
        profile = data.get("profile")
        if profile is not None and not isinstance(profile, dict):
            raise ValueError("backup profile must be an object or null")
        journal = data.get("journal", [])
        if not isinstance(journal, list):
            raise ValueError("backup journal must be a list")
        if len(journal) > MAX_BACKUP_ENTRIES:
            raise ValueError(f"backup exceeds {MAX_BACKUP_ENTRIES} journal entries")

        # Validate and serialize everything before opening the write transaction.
        profile_json = _json_text(profile, "backup profile") if profile is not None else None
        prepared = []
        for index, item in enumerate(journal):
            if not isinstance(item, dict):
                raise ValueError(f"journal item {index} must be an object")
            entry_type = item.get("entry_type")
            payload = item.get("payload")
            created_at = item.get("created_at")
            if not isinstance(entry_type, str) or not entry_type.strip() or len(entry_type) > 80:
                raise ValueError(f"journal item {index} has an invalid entry_type")
            if not isinstance(payload, dict):
                raise ValueError(f"journal item {index} payload must be an object")
            if created_at is None:
                created_at = datetime.now(timezone.utc).isoformat()
            if not isinstance(created_at, str):
                raise ValueError(f"journal item {index} created_at must be an ISO timestamp")
            try:
                parsed = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
            except ValueError as exc:
                raise ValueError(f"journal item {index} has an invalid created_at") from exc
            if parsed.tzinfo is None or parsed.utcoffset() is None:
                raise ValueError(f"journal item {index} created_at must include a timezone")
            prepared.append((created_at, entry_type.strip(), _json_text(payload, f"journal item {index} payload")))

        stamp = datetime.now(timezone.utc).isoformat()
        with self._db() as db:
            # Restore is replacement, not merge: importing the same backup twice
            # must not duplicate history or leave a profile from another backup.
            db.execute("DELETE FROM journal")
            db.execute("DELETE FROM profile")
            if profile_json is not None:
                db.execute(
                    "INSERT INTO profile(id,payload,updated_at) VALUES(1,?,?)",
                    (profile_json, stamp),
                )
            # Backup list is newest-first; insert oldest-first to preserve order.
            for created_at, entry_type, payload_json in reversed(prepared):
                db.execute(
                    "INSERT INTO journal(created_at,entry_type,payload) VALUES(?,?,?)",
                    (created_at, entry_type, payload_json),
                )
''', encoding="utf-8")

# Allow larger local restore payloads while keeping ordinary API requests small.
patch_source_file("engine/local_api.py", [
    (
        "MAX_BODY = 64 * 1024\n",
        "MAX_BODY = 64 * 1024\nMAX_BACKUP_BODY = 16 * 1024 * 1024\n",
        "set a separate restore payload limit",
    ),
    (
        "        if n < 0 or n > MAX_BODY: raise ValueError('Request body too large')\n",
        "        limit = MAX_BACKUP_BODY if urlparse(self.path).path == '/api/restore' else MAX_BODY\n"
        "        if n < 0 or n > limit: raise ValueError('Request body too large')\n",
        "permit bounded larger backup restores",
    ),
])

storage_tests = root / "tests" / "test_supporting_storage.py"
storage_tests.write_text(r'''import tempfile
import unittest
from pathlib import Path
from datetime import date, datetime, timezone

from engine.supporting import numerology_profile, moon_phase, reduce_number
from engine.storage import LocalStore


class SupportingTests(unittest.TestCase):
    def test_master_numbers_preserved(self):
        self.assertEqual(reduce_number(29), 11)

    def test_life_path_deterministic(self):
        self.assertEqual(numerology_profile(date(1990, 1, 1))["life_path"], 3)

    def test_name_number_available(self):
        self.assertIsInstance(numerology_profile(date(1990, 1, 1), "Ada Lovelace")["name_number"], int)

    def test_moon_requires_timezone(self):
        with self.assertRaises(ValueError):
            moon_phase(datetime(2026, 1, 1))

    def test_moon_phase_in_range(self):
        result = moon_phase(datetime(2026, 1, 1, tzinfo=timezone.utc))
        self.assertTrue(0 <= result["illumination_fraction"] <= 1)
        self.assertIn("APPROXIMATE", result["accuracy"])


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = LocalStore(Path(self.tmp.name) / "test.db")

    def tearDown(self):
        self.tmp.cleanup()

    def test_legacy_migration_rejects_duplicate_ids_without_writing(self):
        profile = {'birthDate': '1990-01-01'}
        journal = [
            {'id':'dup','date':'2026-12-20','category':'career','note':'one','createdAt':'2026-12-20T10:00:00+08:00'},
            {'id':'dup','date':'2026-12-21','category':'career','note':'two','createdAt':'2026-12-21T10:00:00+08:00'}]
        with self.assertRaises(ValueError):
            self.store.migrate_browser_data(profile, journal)
        self.assertIsNone(self.store.load_profile())
        self.assertEqual(self.store.list_journal(), [])

    def test_legacy_migration_rejects_unsupported_profile_fields(self):
        with self.assertRaises(ValueError):
            self.store.migrate_browser_data({'birthDate':'1990-01-01','secret':'unexpected'}, [])

    def test_legacy_migration_rejects_timezone_naive_timestamps(self):
        journal = [{'id':'naive','date':'2026-12-20','category':'career','note':'entry','createdAt':'2026-12-20T10:00:00'}]
        with self.assertRaises(ValueError):
            self.store.migrate_browser_data(None, journal)
        self.assertEqual(self.store.list_journal(), [])

    def test_profile_roundtrip(self):
        self.store.save_profile({"birth_date": "1990-01-01", "city": "Singapore"})
        self.assertEqual(self.store.load_profile()["city"], "Singapore")

    def test_journal_roundtrip(self):
        self.store.add_journal("note", {"text": "hello"})
        self.assertEqual(self.store.list_journal()[0]["payload"]["text"], "hello")

    def test_backup_restore(self):
        self.store.save_profile({"name": "Test"})
        self.store.add_journal("note", {"text": "hello"})
        backup = self.store.export_json()
        other = LocalStore(Path(self.tmp.name) / "other.db")
        other.import_json(backup)
        self.assertEqual(other.load_profile()["name"], "Test")
        self.assertEqual(other.list_journal()[0]["payload"]["text"], "hello")

    def test_repeated_restore_does_not_duplicate_journal(self):
        self.store.add_journal("note", {"n": 1})
        self.store.add_journal("note", {"n": 2})
        backup = self.store.export_json()
        other = LocalStore(Path(self.tmp.name) / "other.db")
        other.import_json(backup)
        other.import_json(backup)
        self.assertEqual(len(other.list_journal(10)), 2)

    def test_restore_replaces_existing_profile_and_history(self):
        self.store.save_profile({"name": "Old"})
        self.store.add_journal("note", {"text": "old"})
        backup = {"format": "my-luck-forecast-backup-v1",
                  "profile": {"name": "New"},
                  "journal": [{"created_at": "2026-01-01T00:00:00+00:00",
                               "entry_type": "note", "payload": {"text": "new"}}]}
        self.store.import_json(backup)
        self.assertEqual(self.store.load_profile()["name"], "New")
        self.assertEqual(len(self.store.list_journal(10)), 1)
        self.assertEqual(self.store.list_journal()[0]["payload"]["text"], "new")

    def test_export_includes_more_than_recent_1000_entries(self):
        with self.store._db() as db:
            stamp = "2026-01-01T00:00:00+00:00"
            db.executemany(
                "INSERT INTO journal(created_at,entry_type,payload) VALUES(?,?,?)",
                [(stamp, "note", '{"index":%d}' % i) for i in range(1005)],
            )
        backup = self.store.export_json()
        self.assertEqual(len(backup["journal"]), 1005)

    def test_invalid_backup_rejected(self):
        with self.assertRaises(ValueError):
            self.store.import_json({"format": "wrong"})

    def test_invalid_backup_does_not_partially_replace_existing_data(self):
        self.store.save_profile({"name": "Keep"})
        self.store.add_journal("note", {"text": "Keep"})
        invalid = {"format": "my-luck-forecast-backup-v1", "profile": {"name": "Bad"},
                   "journal": [{"entry_type": "note", "payload": [], "created_at": "bad"}]}
        with self.assertRaises(ValueError):
            self.store.import_json(invalid)
        self.assertEqual(self.store.load_profile()["name"], "Keep")
        self.assertEqual(self.store.list_journal()[0]["payload"]["text"], "Keep")

    def test_non_finite_profile_data_rejected(self):
        with self.assertRaises(ValueError):
            self.store.save_profile({"bad": float("nan")})

    def test_journal_requires_object_payload(self):
        with self.assertRaises(ValueError):
            self.store.add_journal("note", ["not", "an", "object"])

    def test_restore_requires_timezone_aware_timestamps(self):
        backup = {"format": "my-luck-forecast-backup-v1", "profile": None,
                  "journal": [{"created_at": "2026-01-01T00:00:00",
                               "entry_type": "note", "payload": {}}]}
        with self.assertRaises(ValueError):
            self.store.import_json(backup)


if __name__ == "__main__":
    unittest.main()
''', encoding="utf-8")
print("Hardened backup/restore: complete journal export, validated payloads, atomic replacement, timestamp preservation and bounded larger restore requests.")


# Exercise the backup/restore API path, including a payload larger than the
# ordinary 64 KiB request cap.
patch_source_file("tests/test_local_api.py", [
    (
        "if __name__=='__main__': unittest.main()",
        "    def test_backup_restore_api_is_idempotent(self):\n"
        "        self.req('/api/profile', {'profile': {'displayName': 'Backup'}})\n"
        "        self.req('/api/journal', {'entry_type': 'note', 'payload': {'text': 'saved'}})\n"
        "        backup = self.req('/api/backup', {})\n"
        "        self.req('/api/profile', {'profile': {'displayName': 'Different'}})\n"
        "        self.req('/api/restore', backup)\n"
        "        self.req('/api/restore', backup)\n"
        "        self.assertEqual(self.req('/api/profile')['profile']['displayName'], 'Backup')\n"
        "        self.assertEqual(len(self.req('/api/journal')['entries']), 1)\n"
        "\n"
        "    def test_restore_accepts_bounded_payload_larger_than_normal_api_limit(self):\n"
        "        backup = {'format': 'my-luck-forecast-backup-v1', 'profile': None,\n"
        "                  'journal': [{'created_at': '2026-01-01T00:00:00+00:00',\n"
        "                               'entry_type': 'note',\n"
        "                               'payload': {'blob': 'x' * 1200}} for _ in range(100)]}\n"
        "        self.assertGreater(len(json.dumps(backup).encode()), 64 * 1024)\n"
        "        self.assertEqual(self.req('/api/restore', backup)['restored'], True)\n"
        "        self.assertEqual(len(self.req('/api/journal')['entries']), 100)\n"
        "\n"
        "if __name__=='__main__': unittest.main()",
        "add API backup/restore integration and large-payload tests",
    ),
])


# Validate browser-local backup files and make localStorage replacement
# rollback-safe. This is the actual UI backup path used by the PWA/desktop UI.
app_path = root / "app.js"
app = app_path.read_text(encoding="utf-8")
backup_handler = r'''function isPlainRecord(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}
function isValidCalendarDate(value) {
  if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const parsed = new Date(value + "T00:00:00Z");
  return !Number.isNaN(parsed.getTime()) && parsed.toISOString().slice(0, 10) === value;
}
function validateLocalBackup(data) {
  if (!isPlainRecord(data) || data.app !== "My Luck Forecast" ||
      data.backupVersion !== BACKUP_VERSION || !Array.isArray(data.journal)) {
    throw new Error("This is not a supported My Luck Forecast backup.");
  }
  if (data.journal.length > 10000) throw new Error("Backup contains more than 10,000 journal entries.");
  if (data.profile !== null) {
    if (!isPlainRecord(data.profile)) throw new Error("Invalid profile data.");
    const allowed = new Set(["displayName", "birthDate", "birthTime", "timeAccuracy", "birthPlace", "residence", "gender"]);
    for (const [key, value] of Object.entries(data.profile)) {
      if (!allowed.has(key) || typeof value !== "string") throw new Error("Profile contains an unsupported field.");
      if (value.length > 300) throw new Error("A profile field is too long.");
    }
    if (!isValidCalendarDate(data.profile.birthDate)) throw new Error("Profile birth date is missing or invalid.");
    if (data.profile.birthTime && !/^(?:[01]\d|2[0-3]):[0-5]\d$/.test(data.profile.birthTime)) {
      throw new Error("Profile birth time is invalid.");
    }
    if (data.profile.timeAccuracy && !["exact", "approx15", "approx2", "unknown"].includes(data.profile.timeAccuracy)) {
      throw new Error("Profile birth-time accuracy is invalid.");
    }
    if (data.profile.gender && !["unspecified", "male", "female"].includes(data.profile.gender)) {
      throw new Error("Profile gender value is invalid.");
    }
  }
  const ids = new Set();
  const journal = data.journal.map((item, index) => {
    if (!isPlainRecord(item)) throw new Error("Journal entry " + (index + 1) + " is invalid.");
    if (typeof item.id !== "string" || !item.id || item.id.length > 128 || ids.has(item.id)) {
      throw new Error("Journal entry " + (index + 1) + " has a missing or duplicate ID.");
    }
    ids.add(item.id);
    if (!isValidCalendarDate(item.date)) throw new Error("Journal entry " + (index + 1) + " has an invalid date.");
    if (typeof item.note !== "string" || !item.note.trim() || item.note.length > 2000) {
      throw new Error("Journal entry " + (index + 1) + " has an invalid note.");
    }
    const category = item.category ?? "General";
    if (typeof category !== "string" || category.length > 80) {
      throw new Error("Journal entry " + (index + 1) + " has an invalid category.");
    }
    if (typeof item.createdAt !== "string" || !/(?:Z|[+-]\d{2}:\d{2})$/.test(item.createdAt) ||
        !Number.isFinite(Date.parse(item.createdAt))) {
      throw new Error("Journal entry " + (index + 1) + " has an invalid timestamp.");
    }
    return { id: item.id, date: item.date, category, note: item.note, createdAt: item.createdAt };
  });
  return { profile: data.profile, journal };
}
$('importBackup').addEventListener('change', async e => {
  const file = e.target.files?.[0];
  if (!file) return;
  try {
    if (file.size > 16 * 1024 * 1024) throw new Error("Backup file exceeds the 16 MiB safety limit.");
    const data = JSON.parse(await file.text());
    const validated = validateLocalBackup(data);
    if (!confirm("Import this backup? It will replace the profile and journal currently stored on this device.")) return;

    const nextProfile = validated.profile === null ? null : JSON.stringify(validated.profile);
    const nextJournal = JSON.stringify(validated.journal);
    const previousProfile = localStorage.getItem(PROFILE_KEY);
    const previousJournal = localStorage.getItem(JOURNAL_KEY);
    try {
      if (nextProfile === null) localStorage.removeItem(PROFILE_KEY);
      else localStorage.setItem(PROFILE_KEY, nextProfile);
      localStorage.setItem(JOURNAL_KEY, nextJournal);
    } catch (storageError) {
      try {
        if (previousProfile === null) localStorage.removeItem(PROFILE_KEY);
        else localStorage.setItem(PROFILE_KEY, previousProfile);
        if (previousJournal === null) localStorage.removeItem(JOURNAL_KEY);
        else localStorage.setItem(JOURNAL_KEY, previousJournal);
      } catch (rollbackError) {
        console.error("Local backup rollback could not fully restore prior browser storage.", rollbackError);
      }
      throw storageError;
    }

    $('profileForm').reset();
    $('residence').value = 'Singapore (Asia/Singapore)';
    loadProfile();
    renderProfileStatus();
    renderJournal();
    $('backupFeedback').textContent = 'Backup restored on this device.';
  } catch (err) {
    $('backupFeedback').textContent = "Could not import backup: " + err.message;
  } finally {
    e.target.value = '';
  }
});
'''
handler_pattern = re.compile(r"\$\('importBackup'\)\.addEventListener\('change',async e=>\{.*?\}\);\n", re.DOTALL)
replaced, replacement_count = handler_pattern.subn(lambda match: backup_handler + "\n", app, count=1)
if replacement_count != 1:
    raise SystemExit("Could not locate exactly the current browser backup import handler.")
app_path.write_text(replaced, encoding="utf-8")
print("Added validated and rollback-safe browser-local backup import.");


# Add executable Node.js tests for the browser backup validator itself.
frontend_test_path = root / "tests" / "test_frontend_backup.js"
frontend_test_path.write_text(r'''const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

const app = fs.readFileSync("app.js", "utf8");
const start = app.indexOf("function isPlainRecord");
const end = app.indexOf("$('importBackup').addEventListener", start);
assert.ok(start >= 0 && end > start, "backup validator block must exist in app.js");

const sandbox = { BACKUP_VERSION: 1, Date, Number, Set, Error };
vm.runInNewContext(
  app.slice(start, end) + "\nthis.validateLocalBackup = validateLocalBackup;",
  sandbox,
);
const validate = sandbox.validateLocalBackup;

function validBackup() {
  return {
    app: "My Luck Forecast",
    backupVersion: 1,
    profile: {
      displayName: "Test",
      birthDate: "1990-01-01",
      birthTime: "12:30",
      timeAccuracy: "exact",
      birthPlace: "Singapore",
      residence: "Singapore (Asia/Singapore)",
      gender: "unspecified",
    },
    journal: [{
      id: "entry-1",
      date: "2026-12-23",
      category: "Career & Work",
      note: "A valid journal entry.",
      createdAt: "2026-12-23T10:00:00.000Z",
    }],
  };
}

const accepted = validate(validBackup());
assert.equal(accepted.profile.birthDate, "1990-01-01");
assert.equal(accepted.journal.length, 1);
assert.equal(accepted.journal[0].id, "entry-1");

for (const [label, mutate] of [
  ["unsupported backup version", x => { x.backupVersion = 2; }],
  ["array profile", x => { x.profile = []; }],
  ["invalid birth date", x => { x.profile.birthDate = "1990-02-30"; }],
  ["unsupported profile key", x => { x.profile.extra = "unexpected"; }],
  ["invalid birth time", x => { x.profile.birthTime = "25:90"; }],
  ["invalid gender", x => { x.profile.gender = "other"; }],
  ["duplicate journal IDs", x => { x.journal.push({ ...x.journal[0] }); }],
  ["invalid journal date", x => { x.journal[0].date = "2026-13-40"; }],
  ["oversized journal note", x => { x.journal[0].note = "x".repeat(2001); }],
  ["invalid journal timestamp", x => { x.journal[0].createdAt = "not-a-date"; }],
  ["journal list is not an array", x => { x.journal = {}; }],
  ["too many journal entries", x => { x.journal = Array.from({ length: 10001 }, (_, i) => ({ ...x.journal[0], id: "id-" + i })); }],
]) {
  const candidate = validBackup();
  mutate(candidate);
  assert.throws(() => validate(candidate), undefined, label);
}

console.log("Browser backup validation tests passed.");
''', encoding="utf-8")
print("Created Node.js unit tests for browser backup validation.");


# Validate local data before producing an export, so corrupted/stale browser
# storage cannot create a backup that the same app will reject on import.
patch_source_file("app.js", [
    (
        "function downloadBackup(){const payload={app:'My Luck Forecast',backupVersion:BACKUP_VERSION,createdAt:new Date().toISOString(),profile:readJson(PROFILE_KEY,null),journal:getJournal()};const blob=new Blob([JSON.stringify(payload,null,2)],{type:'application/json'});const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download=`my-luck-forecast-backup-${localDate}.json`;a.click();URL.revokeObjectURL(url);$('backupFeedback').textContent='Backup file created. Keep it somewhere private and secure.';}",
        "function downloadBackup(){try{const payload={app:'My Luck Forecast',backupVersion:BACKUP_VERSION,createdAt:new Date().toISOString(),profile:readJson(PROFILE_KEY,null),journal:getJournal()};validateLocalBackup(payload);const blob=new Blob([JSON.stringify(payload,null,2)],{type:'application/json'});const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download=`my-luck-forecast-backup-${localDate}.json`;a.click();URL.revokeObjectURL(url);$('backupFeedback').textContent='Backup file created. Keep it somewhere private and secure.';}catch(err){$('backupFeedback').textContent='Could not create backup: '+err.message;}}",
        "validate browser-local data before exporting a backup",
    ),
])


# Isolate the localStorage replacement operation so its rollback behaviour can
# be tested independently of the browser DOM/event wiring.
patch_source_file("app.js", [
    (
        "    const nextProfile = validated.profile === null ? null : JSON.stringify(validated.profile);\n"
        "    const nextJournal = JSON.stringify(validated.journal);\n"
        "    const previousProfile = localStorage.getItem(PROFILE_KEY);\n"
        "    const previousJournal = localStorage.getItem(JOURNAL_KEY);\n"
        "    try {\n"
        "      if (nextProfile === null) localStorage.removeItem(PROFILE_KEY);\n"
        "      else localStorage.setItem(PROFILE_KEY, nextProfile);\n"
        "      localStorage.setItem(JOURNAL_KEY, nextJournal);\n"
        "    } catch (storageError) {\n"
        "      try {\n"
        "        if (previousProfile === null) localStorage.removeItem(PROFILE_KEY);\n"
        "        else localStorage.setItem(PROFILE_KEY, previousProfile);\n"
        "        if (previousJournal === null) localStorage.removeItem(JOURNAL_KEY);\n"
        "        else localStorage.setItem(JOURNAL_KEY, previousJournal);\n"
        "      } catch (rollbackError) {\n"
        "        console.error(\"Local backup rollback could not fully restore prior browser storage.\", rollbackError);\n"
        "      }\n"
        "      throw storageError;\n"
        "    }",
        "    replaceLocalBackup(validated);",
        "make backup restore storage replacement independently testable",
    ),
    (
        "$('importBackup').addEventListener('change', async e => {",
        "function replaceLocalBackup(validated, storage = localStorage) {\n"
        "  const nextProfile = validated.profile === null ? null : JSON.stringify(validated.profile);\n"
        "  const nextJournal = JSON.stringify(validated.journal);\n"
        "  const previousProfile = storage.getItem(PROFILE_KEY);\n"
        "  const previousJournal = storage.getItem(JOURNAL_KEY);\n"
        "  try {\n"
        "    if (nextProfile === null) storage.removeItem(PROFILE_KEY);\n"
        "    else storage.setItem(PROFILE_KEY, nextProfile);\n"
        "    storage.setItem(JOURNAL_KEY, nextJournal);\n"
        "  } catch (storageError) {\n"
        "    try {\n"
        "      if (previousProfile === null) storage.removeItem(PROFILE_KEY);\n"
        "      else storage.setItem(PROFILE_KEY, previousProfile);\n"
        "      if (previousJournal === null) storage.removeItem(JOURNAL_KEY);\n"
        "      else storage.setItem(JOURNAL_KEY, previousJournal);\n"
        "    } catch (rollbackError) {\n"
        "      console.error(\"Local backup rollback could not fully restore prior browser storage.\", rollbackError);\n"
        "    }\n"
        "    throw storageError;\n"
        "  }\n"
        "}\n"
        "$('importBackup').addEventListener('change', async e => {",
        "extract and expose a testable localStorage restore helper",
    ),
])

# Extend the Node.js tests to exercise successful replacement, profile clearing,
# and rollback after a simulated quota/write failure.
patch_source_file("tests/test_frontend_backup.js", [
    (
        "  app.slice(start, end) + \"\\nthis.validateLocalBackup = validateLocalBackup;\",\n"
        "  sandbox,\n",
        "  app.slice(start, end) + \"\\nthis.validateLocalBackup = validateLocalBackup; this.replaceLocalBackup = replaceLocalBackup;\",\n"
        "  sandbox,\n",
        "expose storage helper to frontend unit tests",
    ),
    (
        "const validate = sandbox.validateLocalBackup;\n",
        "const validate = sandbox.validateLocalBackup;\n"
        "const replace = sandbox.replaceLocalBackup;\n"
        "const PROFILE_KEY = \"myLuckForecast.profile.v1\";\n"
        "const JOURNAL_KEY = \"myLuckForecast.journal.v1\";\n"
        "function fakeStorage(initial = {}) {\n"
        "  const values = new Map(Object.entries(initial));\n"
        "  let failKey = null;\n"
        "  return {\n"
        "    values,\n"
        "    failOnce(key) { failKey = key; },\n"
        "    getItem(key) { return values.has(key) ? values.get(key) : null; },\n"
        "    setItem(key, value) { if (failKey === key) { failKey = null; throw new Error(\"simulated storage quota failure\"); } values.set(key, String(value)); },\n"
        "    removeItem(key) { values.delete(key); },\n"
        "  };\n"
        "}\n",
        "add a controlled localStorage test double",
    ),
    (
        "console.log(\"Browser backup validation tests passed.\");\n",
        "const good = validate(validBackup());\n"
        "const storage = fakeStorage({ [PROFILE_KEY]: '{\"displayName\":\"Old\"}', [JOURNAL_KEY]: '[{\"id\":\"old\"}]' });\n"
        "replace(good, storage);\n"
        "assert.equal(JSON.parse(storage.getItem(PROFILE_KEY)).birthDate, \"1990-01-01\");\n"
        "assert.equal(JSON.parse(storage.getItem(JOURNAL_KEY)).length, 1);\n"
        "\n"
        "const emptyProfile = fakeStorage({ [PROFILE_KEY]: '{\"displayName\":\"Old\"}', [JOURNAL_KEY]: '[]' });\n"
        "replace({ profile: null, journal: [] }, emptyProfile);\n"
        "assert.equal(emptyProfile.getItem(PROFILE_KEY), null);\n"
        "assert.deepEqual(JSON.parse(emptyProfile.getItem(JOURNAL_KEY)), []);\n"
        "\n"
        "const rollback = fakeStorage({ [PROFILE_KEY]: '{\"displayName\":\"Keep\"}', [JOURNAL_KEY]: '[{\"id\":\"keep\"}]' });\n"
        "const oldProfile = rollback.getItem(PROFILE_KEY);\n"
        "const oldJournal = rollback.getItem(JOURNAL_KEY);\n"
        "rollback.failOnce(JOURNAL_KEY);\n"
        "assert.throws(() => replace(good, rollback), /simulated storage quota failure/);\n"
        "assert.equal(rollback.getItem(PROFILE_KEY), oldProfile);\n"
        "assert.equal(rollback.getItem(JOURNAL_KEY), oldJournal);\n"
        "\n"
        "console.log(\"Browser backup validation and restore tests passed.\");\n",
        "test browser backup storage replacement and rollback",
    ),
])


# Ensure the VM context supplies the same storage-key constants used by the
# extracted helper; keep cross-realm assertions primitive where possible.
patch_source_file("tests/test_frontend_backup.js", [
    (
        "const sandbox = { BACKUP_VERSION: 1, Date, Number, Set, Error };",
        "const sandbox = { BACKUP_VERSION: 1, PROFILE_KEY: \"myLuckForecast.profile.v1\", JOURNAL_KEY: \"myLuckForecast.journal.v1\", Date, Number, Set, Error };",
        "provide local storage keys to isolated frontend test context",
    ),
    (
        "assert.deepEqual(JSON.parse(emptyProfile.getItem(JOURNAL_KEY)), []);",
        "assert.equal(JSON.parse(emptyProfile.getItem(JOURNAL_KEY)).length, 0);",
        "avoid cross-realm array prototype assertion",
    ),
])


# Make journal rendering resilient to malformed or partially upgraded local
# storage. Keep valid object entries visible; never assume every timestamp exists.
patch_source_file("app.js", [
    (
        "function getJournal(){return readJson(JOURNAL_KEY,[]).filter(x=>x&&typeof x==='object');}",
        "function safeJournalEntries(value){return Array.isArray(value)?value.filter(x=>x&&typeof x==='object'&&!Array.isArray(x)):[];}\n"
        "function sortJournalEntries(entries){return [...entries].sort((a,b)=>{const ta=Date.parse(a?.createdAt??'');const tb=Date.parse(b?.createdAt??'');return (Number.isFinite(tb)?tb:0)-(Number.isFinite(ta)?ta:0);});}\n"
        "function getJournal(){return safeJournalEntries(readJson(JOURNAL_KEY,[]));}",
        "guard journal reads and ordering against malformed local data",
    ),
    (
        "const entries=getJournal().sort((a,b)=>b.createdAt.localeCompare(a.createdAt));",
        "const entries=sortJournalEntries(getJournal());",
        "use safe journal timestamp ordering",
    ),
])

# Unit-test the local journal guards in the same Node.js frontend test harness.
patch_source_file("tests/test_frontend_backup.js", [
    (
        '''const sandbox = { BACKUP_VERSION: 1, PROFILE_KEY: "myLuckForecast.profile.v1", JOURNAL_KEY: "myLuckForecast.journal.v1", Date, Number, Set, Error };''',
        '''const journalStart = app.indexOf("function safeJournalEntries");
const journalEnd = app.indexOf("function getJournal", journalStart);
assert.ok(journalStart >= 0 && journalEnd > journalStart, "journal guards must exist in app.js");
const sandbox = { BACKUP_VERSION: 1, PROFILE_KEY: "myLuckForecast.profile.v1", JOURNAL_KEY: "myLuckForecast.journal.v1", Date, Number, Set, Error };''',
        "locate journal safety helpers for unit tests",
    ),
    (
        '''app.slice(start, end) + "\\nthis.validateLocalBackup = validateLocalBackup; this.replaceLocalBackup = replaceLocalBackup;",''',
        '''app.slice(start, end) + "\\n" + app.slice(journalStart, journalEnd) + "\\nthis.validateLocalBackup = validateLocalBackup; this.replaceLocalBackup = replaceLocalBackup; this.safeJournalEntries = safeJournalEntries; this.sortJournalEntries = sortJournalEntries;",''',
        "expose journal safety helpers in test VM",
    ),
    (
        '''const replace = sandbox.replaceLocalBackup;
''',
        '''const replace = sandbox.replaceLocalBackup;
const safeEntries = sandbox.safeJournalEntries;
const sortEntries = sandbox.sortJournalEntries;
assert.equal(safeEntries(null).length, 0);
assert.equal(safeEntries({}).length, 0);
assert.equal(safeEntries([null, [], { id: "ok" }]).length, 1);
const mixedTimes = [{ id: "no-time" }, { id: "old", createdAt: "2020-01-01T00:00:00Z" }, { id: "new", createdAt: "2026-01-01T00:00:00Z" }];
assert.equal(sortEntries(mixedTimes)[0].id, "new");
assert.equal(sortEntries(mixedTimes).length, 3);
''',
        "test malformed journal storage and incomplete timestamps",
    ),
])


# Independent 2024 HKO exact-time fixtures for every month-changing Jie term.
# HKO's annual almanac publishes the complete 2024 timestamps in HKT; the
# low-order model's observed residuals on these twelve observations are < 9 min.
hko_2024_fixture = root / "tests" / "test_hko_2024_jie_times.py"
hko_2024_fixture.write_text(r'''"""All-12-Jie 2024 timestamp comparison against HKO's official almanac."""
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

from engine.solar_terms import solar_term_instant

HKT = ZoneInfo("Asia/Hong_Kong")

# Transcribed from the Hong Kong Observatory Almanac 2024, monthly Solar
# Terms panels. All timestamps are Hong Kong Time (UTC+8).
HKO_2024_JIE_TIMES = (
    (285.0, datetime(2024, 1, 6, 4, 49, tzinfo=HKT), "小寒"),
    (315.0, datetime(2024, 2, 4, 16, 27, tzinfo=HKT), "立春"),
    (345.0, datetime(2024, 3, 5, 10, 23, tzinfo=HKT), "驚蟄"),
    (15.0, datetime(2024, 4, 4, 15, 2, tzinfo=HKT), "清明"),
    (45.0, datetime(2024, 5, 5, 8, 10, tzinfo=HKT), "立夏"),
    (75.0, datetime(2024, 6, 5, 12, 10, tzinfo=HKT), "芒種"),
    (105.0, datetime(2024, 7, 6, 22, 20, tzinfo=HKT), "小暑"),
    (135.0, datetime(2024, 8, 7, 8, 9, tzinfo=HKT), "立秋"),
    (165.0, datetime(2024, 9, 7, 11, 11, tzinfo=HKT), "白露"),
    (195.0, datetime(2024, 10, 8, 3, 0, tzinfo=HKT), "寒露"),
    (225.0, datetime(2024, 11, 7, 6, 20, tzinfo=HKT), "立冬"),
    (255.0, datetime(2024, 12, 6, 23, 17, tzinfo=HKT), "大雪"),
)


class HKO2024JieReferenceTests(unittest.TestCase):
    def test_all_12_jie_instants_within_10_minutes_of_hko(self):
        differences = []
        for longitude, expected, name in HKO_2024_JIE_TIMES:
            with self.subTest(jie=name, longitude=longitude):
                actual = solar_term_instant(2024, longitude).astimezone(HKT)
                difference = abs((actual - expected).total_seconds())
                differences.append((difference, name))
                self.assertLessEqual(difference, 10 * 60)
        self.assertLessEqual(max(differences)[0], 10 * 60)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Created all-12-Jie HKO 2024 exact-time reference tests.")


# Check actual month-branch transitions on either side of the published HKO
# timestamps, not only the numerical solar-longitude residuals.
patch_source_file("tests/test_hko_2024_jie_times.py", [
    (
        "from datetime import datetime",
        "from datetime import datetime, timedelta",
        "import timedelta for boundary transition tests",
    ),
    (
        "from engine.solar_terms import solar_term_instant",
        "from engine.solar_terms import solar_term_instant, resolve_bazi_context",
        "import the BaZi month context resolver",
    ),
    (
        '''    def test_all_12_jie_instants_within_10_minutes_of_hko(self):
        differences = []
        for longitude, expected, name in HKO_2024_JIE_TIMES:
            with self.subTest(jie=name, longitude=longitude):
                actual = solar_term_instant(2024, longitude).astimezone(HKT)
                difference = abs((actual - expected).total_seconds())
                differences.append((difference, name))
                self.assertLessEqual(difference, 10 * 60)
        self.assertLessEqual(max(differences)[0], 10 * 60)
''',
        '''    def test_all_12_jie_instants_within_10_minutes_of_hko(self):
        differences = []
        for longitude, expected, name in HKO_2024_JIE_TIMES:
            with self.subTest(jie=name, longitude=longitude):
                actual = solar_term_instant(2024, longitude).astimezone(HKT)
                difference = abs((actual - expected).total_seconds())
                differences.append((difference, name))
                self.assertLessEqual(difference, 10 * 60)
        self.assertLessEqual(max(differences)[0], 10 * 60)

    def test_published_jie_times_bracket_each_month_branch_transition(self):
        expected_branch = {
            285.0: 1, 315.0: 2, 345.0: 3, 15.0: 4,
            45.0: 5, 75.0: 6, 105.0: 7, 135.0: 8,
            165.0: 9, 195.0: 10, 225.0: 11, 255.0: 0,
        }
        for longitude, expected, name in HKO_2024_JIE_TIMES:
            with self.subTest(jie=name, longitude=longitude):
                before = resolve_bazi_context(
                    expected - timedelta(minutes=15), zone_name="Asia/Hong_Kong"
                )
                after = resolve_bazi_context(
                    expected + timedelta(minutes=15), zone_name="Asia/Hong_Kong"
                )
                branch_after = expected_branch[longitude]
                self.assertEqual(before["solar_month_branch_index"], (branch_after - 1) % 12)
                self.assertEqual(after["solar_month_branch_index"], branch_after)
''',
        "test all twelve HKO month-branch transitions",
    ),
])


# Add a 15-day consecutive independent Day Pillar comparison from the HKO
# Almanac 2022 December calendar (17–31 December). Values are transcribed
# directly from the published daily 干支 labels; midday is used so this
# fixture validates the civil-date Day Pillar independently of Zi-hour logic.
hko_2022_day_fixture = root / "tests" / "test_hko_2022_day_pillar_fixtures.py"
hko_2022_day_fixture.write_text(r'''"""Independent Day Pillar fixtures transcribed from HKO Almanac 2022."""
import unittest
from datetime import date, time

from engine.bazi_core import day_pillar

# HKO Almanac 2022 December daily calendar, 17–31 December.
HKO_2022_DAY_PILLARS = (
    (date(2022, 12, 17), "甲辰"),
    (date(2022, 12, 18), "乙巳"),
    (date(2022, 12, 19), "丙午"),
    (date(2022, 12, 20), "丁未"),
    (date(2022, 12, 21), "戊申"),
    (date(2022, 12, 22), "己酉"),
    (date(2022, 12, 23), "庚戌"),
    (date(2022, 12, 24), "辛亥"),
    (date(2022, 12, 25), "壬子"),
    (date(2022, 12, 26), "癸丑"),
    (date(2022, 12, 27), "甲寅"),
    (date(2022, 12, 28), "乙卯"),
    (date(2022, 12, 29), "丙辰"),
    (date(2022, 12, 30), "丁巳"),
    (date(2022, 12, 31), "戊午"),
)


class HKO2022DayPillarReferenceTests(unittest.TestCase):
    def test_day_pillars_match_hko_daily_calendar_labels(self):
        for civil_date, expected in HKO_2022_DAY_PILLARS:
            with self.subTest(civil_date=civil_date):
                self.assertEqual(day_pillar(civil_date, time(12, 0)).chinese, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Created 15 consecutive independent HKO 2022 daily Ganzhi fixtures.")


# Cross-check every hourly forecast pillar against the effective BaZi day.
# This guards all 24 hourly slots, not only the 00:00 and 23:00 edge cases.
patch_source_file("tests/test_forecast_pillars.py", [
    (
        '    def test_zi_start_day_boundary_is_exposed(self):\n',
        '    def test_all_24_hourly_pillars_use_the_effective_bazi_day(self):\n        selected = date(2026, 12, 23)\n        result = build_daily_diagnostic(selected)\n        descriptors = result["hourly_descriptors"]\n        self.assertEqual(len(descriptors), 24)\n        for hour in range(24):\n            with self.subTest(hour=hour):\n                local_time = time(hour, 0)\n                effective_day = day_pillar(selected, local_time)\n                expected_hour = hour_pillar(effective_day.stem_index, local_time)\n                self.assertEqual(descriptors[hour]["day_pillar"]["chinese"], effective_day.chinese)\n                self.assertEqual(descriptors[hour]["hour_pillar"]["chinese"], expected_hour.chinese)\n\n    def test_zi_start_day_boundary_is_exposed(self):\n',
        "validate all 24 hourly pillars against effective BaZi day",
    ),
])
print("Added all-hours effective-day and Hour Pillar regression coverage.")


# Independent all-12-Jie 2023 timestamps from HKO Almanac 2023.
# HKO states almanac times are UTC+8 (Hong Kong Time). Keep the same 20-minute
# manual-review threshold used by the Phase 1 solar-term resolver.
hko_2023_jie_fixture = root / "tests" / "test_hko_2023_jie_times.py"
hko_2023_jie_fixture.write_text(r'''"""All-12-Jie 2023 timestamp comparison against HKO's official almanac."""
import unittest
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from engine.solar_terms import solar_term_instant, resolve_bazi_context

HKT = ZoneInfo("Asia/Hong_Kong")

# Transcribed from the Hong Kong Observatory Almanac 2023 monthly Solar Terms
# panels. All timestamps are Hong Kong Time (UTC+8).
HKO_2023_JIE_TIMES = (
    (285.0, datetime(2023, 1, 5, 23, 5, tzinfo=HKT), "小寒"),
    (315.0, datetime(2023, 2, 4, 10, 43, tzinfo=HKT), "立春"),
    (345.0, datetime(2023, 3, 6, 4, 36, tzinfo=HKT), "驚蟄"),
    (15.0, datetime(2023, 4, 5, 9, 13, tzinfo=HKT), "清明"),
    (45.0, datetime(2023, 5, 6, 2, 19, tzinfo=HKT), "立夏"),
    (75.0, datetime(2023, 6, 6, 6, 18, tzinfo=HKT), "芒種"),
    (105.0, datetime(2023, 7, 7, 16, 31, tzinfo=HKT), "小暑"),
    (135.0, datetime(2023, 8, 8, 2, 23, tzinfo=HKT), "立秋"),
    (165.0, datetime(2023, 9, 8, 5, 27, tzinfo=HKT), "白露"),
    (195.0, datetime(2023, 10, 8, 21, 16, tzinfo=HKT), "寒露"),
    (225.0, datetime(2023, 11, 8, 0, 36, tzinfo=HKT), "立冬"),
    (255.0, datetime(2023, 12, 7, 17, 33, tzinfo=HKT), "大雪"),
)


class HKO2023JieReferenceTests(unittest.TestCase):
    def test_all_12_jie_instants_within_20_minutes_of_hko(self):
        differences = []
        for longitude, expected, name in HKO_2023_JIE_TIMES:
            with self.subTest(jie=name, longitude=longitude):
                actual = solar_term_instant(2023, longitude).astimezone(HKT)
                difference = abs((actual - expected).total_seconds())
                differences.append((difference, name))
                self.assertLessEqual(difference, 20 * 60)
        self.assertLessEqual(max(differences)[0], 20 * 60)

    def test_published_jie_times_bracket_each_month_branch_transition(self):
        expected_branch = {
            285.0: 1, 315.0: 2, 345.0: 3, 15.0: 4,
            45.0: 5, 75.0: 6, 105.0: 7, 135.0: 8,
            165.0: 9, 195.0: 10, 225.0: 11, 255.0: 0,
        }
        for longitude, expected, name in HKO_2023_JIE_TIMES:
            with self.subTest(jie=name, longitude=longitude):
                before = resolve_bazi_context(
                    expected - timedelta(minutes=15), zone_name="Asia/Hong_Kong"
                )
                after = resolve_bazi_context(
                    expected + timedelta(minutes=15), zone_name="Asia/Hong_Kong"
                )
                branch_after = expected_branch[longitude]
                self.assertEqual(before["solar_month_branch_index"], (branch_after - 1) % 12)
                self.assertEqual(after["solar_month_branch_index"], branch_after)


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Created all-12-Jie HKO 2023 timestamp and month-branch transition tests.")


# Activity-specific Tong Shu precedence evaluator.
# It consumes only reviewed, explicit rules; it does not generate traditional data.
precedence_module = root / "engine" / "tongshu_precedence.py"
precedence_module.write_text(r'''"""Deterministic evaluator for independently transcribed Tong Shu activity rules.

This module contains no almanac data. It applies only explicit, source-reviewed
rules and returns a review state whenever evidence cannot be resolved.
"""
from __future__ import annotations

from typing import Any

ALLOWED_EFFECTS = {
    "YI", "JI", "SUPPRESS_YI", "SUPPRESS_JI",
    "UNCLASSIFIED", "SUBSTITUTE_ACTIVITY",
}
ALLOWED_OPERATORS = {"ALL", "ANY"}


class TongShuPrecedenceError(ValueError):
    """Malformed or incomplete source-derived precedence rule."""


def _matches(condition: Any, context: dict) -> bool:
    if not isinstance(condition, dict):
        raise TongShuPrecedenceError("condition must be an object")
    if "all" in condition:
        values = condition["all"]
        if not isinstance(values, list) or not values:
            raise TongShuPrecedenceError("all condition must be a non-empty list")
        return all(_matches(item, context) for item in values)
    if "any" in condition:
        values = condition["any"]
        if not isinstance(values, list) or not values:
            raise TongShuPrecedenceError("any condition must be a non-empty list")
        return any(_matches(item, context) for item in values)
    if "not" in condition:
        return not _matches(condition["not"], context)
    field = condition.get("field")
    if not isinstance(field, str) or not field:
        raise TongShuPrecedenceError("condition.field is required")
    if condition.get("operator") != "eq" or "value" not in condition:
        raise TongShuPrecedenceError("only explicit equality selectors are supported")
    return field in context and context[field] == condition["value"]


def evaluate_activity(rules: list[dict], *, activity_id: str,
                      context: dict) -> dict:
    """Resolve one activity; absence or unresolved conflict is never neutral."""
    if not isinstance(rules, list) or not isinstance(context, dict):
        raise TongShuPrecedenceError("rules and context must be list/object")
    if not isinstance(activity_id, str) or not activity_id.strip():
        raise TongShuPrecedenceError("activity_id is required")

    matched = []
    ids = set()
    for index, rule in enumerate(rules):
        if not isinstance(rule, dict):
            raise TongShuPrecedenceError(f"rules[{index}] must be an object")
        rule_id = rule.get("rule_id")
        source = rule.get("source_reference")
        explanation = rule.get("explanation")
        effect = rule.get("effect")
        if not all(isinstance(v, str) and v.strip()
                   for v in (rule_id, source, explanation)):
            raise TongShuPrecedenceError(f"rules[{index}] needs id, source and explanation")
        if rule_id in ids:
            raise TongShuPrecedenceError(f"duplicate rule_id: {rule_id}")
        ids.add(rule_id)
        if effect not in ALLOWED_EFFECTS:
            raise TongShuPrecedenceError(f"rules[{index}].effect is invalid")
        selector = rule.get("when")
        if not isinstance(selector, dict):
            raise TongShuPrecedenceError(f"rules[{index}].when is required")
        if rule.get("activity_id") == activity_id and _matches(selector, context):
            matched.append(rule)

    direct = [r for r in matched if r["effect"] in {"YI", "JI"}]
    suppressions = [r for r in matched if r["effect"] in {"SUPPRESS_YI", "SUPPRESS_JI"}]
    suppressed = set()
    for suppression in suppressions:
        targets = suppression.get("target_rule_ids")
        if not isinstance(targets, list) or not targets:
            raise TongShuPrecedenceError(
                f"{suppression['rule_id']} must identify exact target_rule_ids"
            )
        for target in targets:
            if not isinstance(target, str) or not target:
                raise TongShuPrecedenceError("suppression target IDs must be non-empty strings")
            suppressed.add(target)

    active = [r for r in direct if r["rule_id"] not in suppressed]
    yi = [r for r in active if r["effect"] == "YI"]
    ji = [r for r in active if r["effect"] == "JI"]
    substitutions = [r for r in matched if r["effect"] == "SUBSTITUTE_ACTIVITY"]
    explicit_unclassified = [r for r in matched if r["effect"] == "UNCLASSIFIED"]

    if yi and ji:
        verdict = "CONFLICT_REVIEW"
    elif yi:
        verdict = "YI"
    elif ji:
        verdict = "JI"
    else:
        verdict = "UNCLASSIFIED"

    if explicit_unclassified and not yi and not ji:
        verdict = "UNCLASSIFIED"

    return {
        "activity_id": activity_id,
        "verdict": verdict,
        "applied_rule_ids": [r["rule_id"] for r in active],
        "suppressed_rule_ids": sorted(suppressed.intersection(r["rule_id"] for r in direct)),
        "suppression_rule_ids": [r["rule_id"] for r in suppressions],
        "substitutions": [
            {"rule_id": r["rule_id"],
             "substitute_activity_id": r.get("substitute_activity_id")}
            for r in substitutions
        ],
        "matched_rule_ids": [r["rule_id"] for r in matched],
        "notice": "No score is calculated; missing evidence remains UNCLASSIFIED.",
    }
''', encoding="utf-8")

precedence_test = root / "tests" / "test_tongshu_precedence.py"
precedence_test.write_text(r'''import unittest

from engine.tongshu_precedence import (
    TongShuPrecedenceError, evaluate_activity,
)


def rule(rule_id, activity, effect, when=None, **extra):
    return {
        "rule_id": rule_id,
        "activity_id": activity,
        "effect": effect,
        "when": when or {"field": "day_branch", "operator": "eq", "value": "巳"},
        "source_reference": "fixture-only; not a historical rule",
        "explanation": "Synthetic test rule only.",
        **extra,
    }


class TongShuPrecedenceTests(unittest.TestCase):
    def test_missing_rule_is_unclassified_not_neutral(self):
        result = evaluate_activity([], activity_id="travel", context={"day_branch": "巳"})
        self.assertEqual(result["verdict"], "UNCLASSIFIED")
        self.assertEqual(result["applied_rule_ids"], [])

    def test_activity_scope_is_exact(self):
        result = evaluate_activity(
            [rule("career-1", "career", "YI")],
            activity_id="travel", context={"day_branch": "巳"})
        self.assertEqual(result["verdict"], "UNCLASSIFIED")

    def test_single_explicit_yi(self):
        result = evaluate_activity(
            [rule("travel-yi", "travel", "YI")],
            activity_id="travel", context={"day_branch": "巳"})
        self.assertEqual(result["verdict"], "YI")

    def test_conflicting_rules_require_review_without_source_precedence(self):
        result = evaluate_activity(
            [rule("travel-yi", "travel", "YI"),
             rule("travel-ji", "travel", "JI")],
            activity_id="travel", context={"day_branch": "巳"})
        self.assertEqual(result["verdict"], "CONFLICT_REVIEW")

    def test_explicit_suppression_targets_only_named_rule(self):
        rules = [
            rule("yi-target", "travel", "YI"),
            rule("yi-other", "travel", "YI", {"field": "day_branch", "operator": "eq", "value": "巳"}),
            rule("suppress-one", "travel", "SUPPRESS_YI",
                 target_rule_ids=["yi-target"]),
        ]
        result = evaluate_activity(
            rules, activity_id="travel", context={"day_branch": "巳"})
        self.assertEqual(result["verdict"], "YI")
        self.assertEqual(result["applied_rule_ids"], ["yi-other"])
        self.assertEqual(result["suppressed_rule_ids"], ["yi-target"])

    def test_compound_all_condition(self):
        condition = {"all": [
            {"field": "day_branch", "operator": "eq", "value": "巳"},
            {"field": "month_branch", "operator": "eq", "value": "午"},
        ]}
        result = evaluate_activity(
            [rule("compound", "travel", "JI", condition)],
            activity_id="travel",
            context={"day_branch": "巳", "month_branch": "午"})
        self.assertEqual(result["verdict"], "JI")

    def test_any_condition(self):
        condition = {"any": [
            {"field": "day_branch", "operator": "eq", "value": "巳"},
            {"field": "day_branch", "operator": "eq", "value": "午"},
        ]}
        result = evaluate_activity(
            [rule("either", "travel", "YI", condition)],
            activity_id="travel", context={"day_branch": "午"})
        self.assertEqual(result["verdict"], "YI")

    def test_missing_selector_does_not_match(self):
        result = evaluate_activity(
            [rule("needs-month", "travel", "YI",
                  {"field": "month_branch", "operator": "eq", "value": "午"})],
            activity_id="travel", context={"day_branch": "巳"})
        self.assertEqual(result["verdict"], "UNCLASSIFIED")

    def test_duplicate_rule_ids_are_rejected(self):
        with self.assertRaises(TongShuPrecedenceError):
            evaluate_activity(
                [rule("same", "travel", "YI"), rule("same", "travel", "JI")],
                activity_id="travel", context={"day_branch": "巳"})

    def test_suppression_requires_explicit_targets(self):
        with self.assertRaises(TongShuPrecedenceError):
            evaluate_activity(
                [rule("suppress", "travel", "SUPPRESS_YI")],
                activity_id="travel", context={"day_branch": "巳"})

    def test_nonmatching_activity_does_not_apply_suppression(self):
        rules = [
            rule("travel-yi", "travel", "YI"),
            rule("career-suppression", "career", "SUPPRESS_YI",
                 target_rule_ids=["travel-yi"]),
        ]
        result = evaluate_activity(
            rules, activity_id="travel", context={"day_branch": "巳"})
        self.assertEqual(result["verdict"], "YI")


if __name__ == "__main__":
    unittest.main(verbosity=2)
''', encoding="utf-8")
print("Created deterministic activity-specific Tong Shu evaluator and 11 synthetic contract tests; no historical rules were added.")


# Tighten exact-target validation and cross-activity suppression semantics.
patch_source_file("engine/tongshu_precedence.py", [
    (
        '        if rule_id in ids:\n            raise TongShuPrecedenceError(f"duplicate rule_id: {rule_id}")\n        ids.add(rule_id)\n        if effect not in ALLOWED_EFFECTS:',
        '        if rule_id in ids:\n            raise TongShuPrecedenceError(f"duplicate rule_id: {rule_id}")\n        ids.add(rule_id)\n        if not isinstance(rule.get("activity_id"), str) or not rule["activity_id"].strip():\n            raise TongShuPrecedenceError(f"rules[{index}].activity_id is required")\n        if effect not in ALLOWED_EFFECTS:',
        "require source activity on each rule",
    ),
    (
        '        if rule.get("activity_id") == activity_id and _matches(selector, context):\n            matched.append(rule)',
        '        if effect in {"SUPPRESS_YI", "SUPPRESS_JI"}:\n            target_activity = rule.get("target_activity_id")\n            if not isinstance(target_activity, str) or not target_activity.strip():\n                raise TongShuPrecedenceError(f"{rule_id} needs target_activity_id")\n            in_scope = target_activity == activity_id\n        else:\n            in_scope = rule["activity_id"] == activity_id\n        if in_scope and _matches(selector, context):\n            matched.append(rule)\n        if effect == "SUBSTITUTE_ACTIVITY":\n            target_activity = rule.get("substitute_activity_id")\n            if not isinstance(target_activity, str) or not target_activity.strip():\n                raise TongShuPrecedenceError(f"{rule_id} needs substitute_activity_id")',
        "support explicitly scoped cross-activity suppressions and validate substitutions",
    ),
    (
        '    direct = [r for r in matched if r["effect"] in {"YI", "JI"}]\n    suppressions = [r for r in matched if r["effect"] in {"SUPPRESS_YI", "SUPPRESS_JI"}]',
        '    all_by_id = {r["rule_id"]: r for r in rules}\n    direct = [r for r in matched if r["effect"] in {"YI", "JI"}]\n    suppressions = [r for r in matched if r["effect"] in {"SUPPRESS_YI", "SUPPRESS_JI"}]',
        "index all source rules for suppression target validation",
    ),
    (
        '            if not isinstance(target, str) or not target:\n                raise TongShuPrecedenceError("suppression target IDs must be non-empty strings")\n            suppressed.add(target)',
        '            if not isinstance(target, str) or not target:\n                raise TongShuPrecedenceError("suppression target IDs must be non-empty strings")\n            target_rule = all_by_id.get(target)\n            if target_rule is None:\n                raise TongShuPrecedenceError(f"suppression target does not exist: {target}")\n            expected_effect = "YI" if suppression["effect"] == "SUPPRESS_YI" else "JI"\n            if target_rule.get("effect") != expected_effect:\n                raise TongShuPrecedenceError(f"suppression target has wrong polarity: {target}")\n            if target_rule.get("activity_id") != suppression.get("target_activity_id"):\n                raise TongShuPrecedenceError(f"suppression target activity mismatch: {target}")\n            suppressed.add(target)',
        "validate exact suppression target existence, polarity and activity",
    ),
])
patch_source_file("tests/test_tongshu_precedence.py", [
    (
        '    def test_compound_all_condition(self):',
        '    def test_cross_activity_suppression_targets_exact_other_activity_rule(self):\n        rules = [\n            rule("career-yi", "career", "YI"),\n            rule("travel-suppresses-career", "travel", "SUPPRESS_YI", target_activity_id="career", target_rule_ids=["career-yi"]),\n        ]\n        result = evaluate_activity(rules, activity_id="career", context={"day_branch": "巳"})\n        self.assertEqual(result["verdict"], "UNCLASSIFIED")\n        self.assertEqual(result["suppressed_rule_ids"], ["career-yi"])\n\n    def test_suppression_target_must_exist(self):\n        with self.assertRaises(TongShuPrecedenceError):\n            evaluate_activity([rule("suppress", "travel", "SUPPRESS_YI", target_activity_id="travel", target_rule_ids=["missing"])], activity_id="travel", context={"day_branch": "巳"})\n\n    def test_compound_all_condition(self):',
        "test cross-activity suppression and exact target validation",
    ),
])


# Update the earlier same-activity synthetic suppression fixtures to supply
# the explicit target_activity_id required by the hardened evaluator.
patch_source_file("tests/test_tongshu_precedence.py", [
    (
        'rule("suppress-one", "travel", "SUPPRESS_YI",\n                 target_rule_ids=["yi-target"]),',
        'rule("suppress-one", "travel", "SUPPRESS_YI",\n                 target_activity_id="travel", target_rule_ids=["yi-target"]),',
        "scope same-activity suppression target explicitly",
    ),
    (
        'rule("career-suppression", "career", "SUPPRESS_YI",\n                 target_rule_ids=["travel-yi"]),',
        'rule("career-suppression", "career", "SUPPRESS_YI",\n                 {"field": "day_branch", "operator": "eq", "value": "午"},\n                 target_activity_id="travel", target_rule_ids=["travel-yi"]),',
        "ensure unrelated source rule does not suppress when selector fails",
    ),
])


# Explicitly model source-declared activities with no positive 宜 list.
# This is distinct from missing/unreviewed data: it never turns absence into YI.
patch_source_file("engine/tongshu_precedence.py", [
    (
        'def evaluate_activity(rules: list[dict], *, activity_id: str,\n                      context: dict) -> dict:',
        'def evaluate_activity(rules: list[dict], *, activity_id: str,\n                      context: dict,\n                      positive_evidence_policy: str = "REQUIRE_YI_MATCH") -> dict:',
        "accept explicit source policy for activities with no positive 宜 list",
    ),
    (
        '    if not isinstance(activity_id, str) or not activity_id.strip():\n        raise TongShuPrecedenceError("activity_id is required")\n\n    matched = []',
        '    if not isinstance(activity_id, str) or not activity_id.strip():\n        raise TongShuPrecedenceError("activity_id is required")\n    if positive_evidence_policy not in {\n        "REQUIRE_YI_MATCH", "SOURCE_HAS_NO_POSITIVE_YI_LIST"\n    }:\n        raise TongShuPrecedenceError("invalid positive_evidence_policy")\n\n    matched = []',
        "validate explicit no-positive-list policy",
    ),
    (
        '    if explicit_unclassified and not yi and not ji:\n        verdict = "UNCLASSIFIED"\n\n    return {',
        '    if explicit_unclassified and not yi and not ji:\n        verdict = "UNCLASSIFIED"\n    elif not yi and not ji and positive_evidence_policy == "SOURCE_HAS_NO_POSITIVE_YI_LIST":\n        verdict = "NOT_LISTED_AS_AVOIDANCE"\n\n    return {',
        "return not-listed-as-avoidance only for explicitly reviewed no-宜 source entries",
    ),
    (
        '        "activity_id": activity_id,\n        "verdict": verdict,',
        '        "activity_id": activity_id,\n        "verdict": verdict,\n        "positive_evidence_policy": positive_evidence_policy,',
        "include the source policy in the result trace",
    ),
    (
        '        "notice": "No score is calculated; missing evidence remains UNCLASSIFIED.",',
        '        "notice": ("No positive 宜 list is declared by the reviewed source; this is not an affirmative 宜 result." if verdict == "NOT_LISTED_AS_AVOIDANCE" else "No score is calculated; missing evidence remains UNCLASSIFIED."),',
        "explain non-avoidance without implying suitability",
    ),
])
patch_source_file("tests/test_tongshu_precedence.py", [
    (
        '    def test_compound_all_condition(self):',
        '    def test_missing_evidence_stays_unclassified_by_default(self):\n        result = evaluate_activity([], activity_id="travel", context={})\n        self.assertEqual(result["verdict"], "UNCLASSIFIED")\n\n    def test_explicit_no_positive_yi_list_is_not_affirmative_yi(self):\n        result = evaluate_activity([], activity_id="long_return", context={},\n                                   positive_evidence_policy="SOURCE_HAS_NO_POSITIVE_YI_LIST")\n        self.assertEqual(result["verdict"], "NOT_LISTED_AS_AVOIDANCE")\n        self.assertNotEqual(result["verdict"], "YI")\n        self.assertIn("not an affirmative 宜", result["notice"])\n\n    def test_explicit_no_positive_yi_list_still_respects_ji(self):\n        result = evaluate_activity([rule("avoid", "long_return", "JI")],\n                                   activity_id="long_return", context={"day_branch": "巳"},\n                                   positive_evidence_policy="SOURCE_HAS_NO_POSITIVE_YI_LIST")\n        self.assertEqual(result["verdict"], "JI")\n\n    def test_invalid_positive_evidence_policy_is_rejected(self):\n        with self.assertRaises(TongShuPrecedenceError):\n            evaluate_activity([], activity_id="travel", context={},\n                              positive_evidence_policy="NEUTRAL")\n\n    def test_compound_all_condition(self):',
        "test explicit source no-宜 semantics without converting missing data to YI",
    ),
])


# Validate and expose source-declared positive-evidence policy at ruleset level.
patch_source_file("engine/tongshu_ruleset.py", [
    (
        '    activity_rules = document.get("activity_rules")\n    hour_rules = document.get("hour_rules")',
        '    activity_policies = document.get("activity_policies", {})\n    if not isinstance(activity_policies, dict):\n        raise TongShuRulesetError("activity_policies must be an object")\n    allowed_activity_policies = {"REQUIRE_YI_MATCH", "SOURCE_HAS_NO_POSITIVE_YI_LIST"}\n    for activity_id, policy in activity_policies.items():\n        if not isinstance(activity_id, str) or not activity_id.strip():\n            raise TongShuRulesetError("activity_policies keys must be non-empty activity IDs")\n        if policy not in allowed_activity_policies:\n            raise TongShuRulesetError(f"invalid positive-evidence policy for {activity_id}")\n\n    activity_rules = document.get("activity_rules")\n    hour_rules = document.get("hour_rules")',
        "validate optional activity-level source evidence policies",
    ),
    (
        '        "activity_rule_count": len(activity_rules),\n        "hour_rule_count": len(hour_rules),',
        '        "activity_rule_count": len(activity_rules),\n        "hour_rule_count": len(hour_rules),\n        "activity_policy_count": len(activity_policies),',
        "report activity policy metadata count",
    ),
])
patch_source_file("tests/test_tongshu_ruleset.py", [
    (
        'if __name__ == "__main__":',
        '    def test_explicit_no_positive_yi_policy_is_validated(self):\n        document = sample_ruleset()\n        document["activity_policies"] = {"travel": "SOURCE_HAS_NO_POSITIVE_YI_LIST"}\n        result = validate_ruleset(document)\n        self.assertEqual(result["activity_policy_count"], 1)\n        self.assertEqual(document.get("activity_policies", {}).get("travel", "REQUIRE_YI_MATCH"), "SOURCE_HAS_NO_POSITIVE_YI_LIST")\n\n    def test_missing_activity_policy_defaults_to_require_yi_match(self):\n        document = sample_ruleset()\n        self.assertEqual(document.get("activity_policies", {}).get("travel", "REQUIRE_YI_MATCH"), "REQUIRE_YI_MATCH")\n\n    def test_invalid_activity_policy_is_rejected(self):\n        document = sample_ruleset()\n        document["activity_policies"] = {"travel": "NEUTRAL"}\n        with self.assertRaises(TongShuRulesetError):\n            validate_ruleset(document)\n\nif __name__ == "__main__":',
        "test ruleset-level source no-positive-Yi metadata and fail-closed default",
    ),
])



# Cross-site calendar-descriptor regression fixture (not a Yi/Ji or hour-rule fixture).
tongshu_external_fixture = root / "tests" / "test_tongshu_external_reference_fixtures.py"
tongshu_external_fixture.write_text(r'''"""Same-date Tong Shu descriptor comparison; external pages are not gold standards.

24 Dec 2026 (UTC+8): Cellarius, Kaucim and TongShuToday publicly display
the 壬申 day, 子 month branch, Success 成 Day Officer and Tiger clash.
This tests only the existing deterministic descriptors. It does not import
their Yi/Ji lists, hour gods, or any third-party rule tables.
"""
import unittest
from datetime import date, time

from engine.tongshu import assess_day, assess_hour, day_officer


class ExternalTongShuDescriptorFixtureTests(unittest.TestCase):
    def test_2026_12_24_day_officer_matches_published_comparison(self):
        result = day_officer("子", "申")
        self.assertEqual(result["name_zh"], "成")
        self.assertEqual(result["index"], 8)
        self.assertEqual(result["status"], "CALENDAR_DESCRIPTOR_ONLY")

    def test_2026_12_24_general_clash_is_tiger(self):
        result = assess_day(
            date(2026, 12, 24), month_branch="子", day_branch="申",
            user_zodiac_branch="寅",
        )
        self.assertTrue(result["personal_zodiac_clash"])
        self.assertEqual(result["activity_suitability"],
                         "NOT_ASSESSED_NO_VERIFIED_TONGSHU_ACTIVITY_DATA")
        self.assertEqual(result["auspicious_hours"],
                         "NOT_ASSESSED_NO_VERIFIED_TONGSHU_HOUR_DATA")

    def test_hour_branch_relation_is_not_an_auspicious_hour_verdict(self):
        result = assess_hour("申", time(9, 0))
        self.assertEqual(result["hour_branch"], "巳")
        self.assertEqual(result["status"], "BRANCH_RELATION_DESCRIPTOR_ONLY")
        self.assertNotIn("auspicious", result)

if __name__ == "__main__":
    unittest.main()
''', encoding="utf-8")


# Public accessor for the per-activity evidence policy; missing metadata stays strict.
patch_source_file("engine/tongshu_ruleset.py", [
    (
        'def matching_hour_rules(document: dict, *, on_date: date, activity_id: str, hour_branch: str) -> list[dict] | None:',
        'def activity_positive_evidence_policy(document: dict, *, activity_id: str) -> str:\n    """Return the source-reviewed policy; absent metadata defaults to requiring 宜 evidence."""\n    validate_ruleset(document)\n    if not isinstance(activity_id, str) or not activity_id.strip():\n        raise TongShuRulesetError("activity_id is required")\n    return document.get("activity_policies", {}).get(activity_id, "REQUIRE_YI_MATCH")\n\n\ndef matching_hour_rules(document: dict, *, on_date: date, activity_id: str, hour_branch: str) -> list[dict] | None:',
        "expose source-reviewed activity positive-evidence policy with strict default",
    ),
])
patch_source_file("tests/test_tongshu_ruleset.py", [
    (
        '    TongShuRulesetError, matching_activity_rules, matching_hour_rules,\n    validate_ruleset,',
        '    TongShuRulesetError, matching_activity_rules, matching_hour_rules,\n    activity_positive_evidence_policy, validate_ruleset,',
        "import activity positive-evidence policy accessor",
    ),
    (
        'self.assertEqual(document.get("activity_policies", {}).get("travel", "REQUIRE_YI_MATCH"), "SOURCE_HAS_NO_POSITIVE_YI_LIST")',
        'self.assertEqual(activity_positive_evidence_policy(document, activity_id="travel"), "SOURCE_HAS_NO_POSITIVE_YI_LIST")',
        "test accessor returns explicit source policy",
    ),
    (
        'self.assertEqual(document.get("activity_policies", {}).get("travel", "REQUIRE_YI_MATCH"), "REQUIRE_YI_MATCH")',
        'self.assertEqual(activity_positive_evidence_policy(document, activity_id="travel"), "REQUIRE_YI_MATCH")',
        "test accessor defaults to fail-closed policy",
    ),
])


# Cross-date Zi-hour continuity: the two civil-date segments share one effective BaZi day.
patch_source_file("tests/test_tongshu_external_reference_fixtures.py", [
    (
        'from engine.tongshu import assess_day, assess_hour, day_officer',
        'from engine.tongshu import assess_day, assess_hour, day_officer\nfrom engine.bazi_core import effective_day',
        "import fixed Zi-hour effective-day resolver for external comparison",
    ),
    (
        '    def test_hour_branch_relation_is_not_an_auspicious_hour_verdict(self):',
        '    def test_zi_hour_segments_across_midnight_share_effective_bazi_day(self):\n        late_zi = effective_day(date(2026, 12, 23), time(23, 0))\n        early_zi = effective_day(date(2026, 12, 24), time(0, 0))\n        self.assertEqual(late_zi, date(2026, 12, 24))\n        self.assertEqual(early_zi, date(2026, 12, 24))\n        self.assertEqual(late_zi, early_zi)\n\n    def test_hour_branch_relation_is_not_an_auspicious_hour_verdict(self):',
        "verify the fixed continuous 23:00-01:00 Zi-hour convention across civil dates",
    ),
])


# Strengthen fixed Zi-hour boundary regression at all four edges and both pillar stems.
patch_source_file("tests/test_tongshu_external_reference_fixtures.py", [
    (
        'from engine.bazi_core import effective_day',
        'from engine.bazi_core import effective_day, day_pillar, hour_pillar',
        "import day/hour pillar helpers for Zi-hour cross-midnight validation",
    ),
    (
        '        self.assertEqual(late_zi, early_zi)\n\n    def test_hour_branch_relation_is_not_an_auspicious_hour_verdict(self):',
        '        self.assertEqual(late_zi, early_zi)\n        self.assertEqual(effective_day(date(2026, 12, 23), time(22, 59)), date(2026, 12, 23))\n        self.assertEqual(effective_day(date(2026, 12, 23), time(23, 59)), date(2026, 12, 24))\n        self.assertEqual(effective_day(date(2026, 12, 24), time(0, 59)), date(2026, 12, 24))\n        self.assertEqual(effective_day(date(2026, 12, 24), time(1, 0)), date(2026, 12, 24))\n        late_day = day_pillar(date(2026, 12, 23), local_time=time(23, 0))\n        early_day = day_pillar(date(2026, 12, 24), local_time=time(0, 0))\n        self.assertEqual(late_day.chinese, early_day.chinese)\n        self.assertEqual(\n            hour_pillar(late_day.stem_index, time(23, 0)).chinese,\n            hour_pillar(early_day.stem_index, time(0, 0)).chinese,\n        )\n\n    def test_hour_branch_relation_is_not_an_auspicious_hour_verdict(self):',
        "assert Zi-hour interval, 23:00 rollover, 01:00 end and matching day/hour pillars across midnight",
    ),
])


# Resolve Tong Shu hour rules using the fixed continuous Zi-hour effective date.
patch_source_file("engine/tongshu_ruleset.py", [
    (
        'from datetime import date\n',
        'from datetime import date, time\n',
        "import local wall-clock time for fixed Zi-hour context resolution",
    ),
    (
        'def activity_positive_evidence_policy(document: dict, *, activity_id: str) -> str:',
        'def resolve_tongshu_hour_context(civil_date: date, local_time: time) -> dict:\n    """Resolve hour branch and effective Tong Shu date under fixed Zi 23:00-01:00.\n\n    23:00-23:59 on civil date D and 00:00-00:59 on D+1 share\n    effective BaZi date D+1. Callers must first convert an instant to the\n    correct local wall time in the ruleset timezone.\n    """\n    if not isinstance(civil_date, date) or not isinstance(local_time, time):\n        raise TongShuRulesetError("civil_date and local_time must be date and time objects")\n    from engine.bazi_core import effective_day\n    branches = "子丑寅卯辰巳午未申酉戌亥"\n    branch_index = ((local_time.hour + 1) // 2) % 12\n    return {"effective_date": effective_day(civil_date, local_time),\n            "hour_branch": branches[branch_index]}\n\n\ndef matching_hour_rules_for_local_time(document: dict, *, civil_date: date,\n                                       local_time: time, activity_id: str) -> dict:\n    """Match hourly rules against the effective date, never the raw civil date."""\n    context = resolve_tongshu_hour_context(civil_date, local_time)\n    rules = matching_hour_rules(document, on_date=context["effective_date"],\n                                activity_id=activity_id,\n                                hour_branch=context["hour_branch"])\n    return {**context, "rules": rules}\n\n\ndef activity_positive_evidence_policy(document: dict, *, activity_id: str) -> str:',
        "add fixed Zi-hour Tong Shu context resolver and effective-date rule matcher",
    ),
])
patch_source_file("tests/test_tongshu_ruleset.py", [
    (
        '    activity_positive_evidence_policy, validate_ruleset,',
        '    activity_positive_evidence_policy, validate_ruleset,\n    resolve_tongshu_hour_context, matching_hour_rules_for_local_time,',
        "import fixed Zi-hour Tong Shu context helpers",
    ),
    (
        '    def test_no_hour_match_returns_none(self):',
        '    def test_tongshu_hour_context_keeps_zi_continuous_across_midnight(self):\n        late = resolve_tongshu_hour_context(date(2026, 12, 23), time(23, 0))\n        early = resolve_tongshu_hour_context(date(2026, 12, 24), time(0, 59))\n        self.assertEqual(late, {"effective_date": date(2026, 12, 24), "hour_branch": "子"})\n        self.assertEqual(early, late)\n        self.assertEqual(resolve_tongshu_hour_context(date(2026, 12, 24), time(1, 0))["hour_branch"], "丑")\n        self.assertEqual(resolve_tongshu_hour_context(date(2026, 12, 23), time(22, 59))["hour_branch"], "亥")\n\n    def test_all_twelve_double_hour_branch_boundaries(self):\n        expected = [\n            (1, "丑"), (3, "寅"), (5, "卯"), (7, "辰"),\n            (9, "巳"), (11, "午"), (13, "未"), (15, "申"),\n            (17, "酉"), (19, "戌"), (21, "亥"), (23, "子"),\n        ]\n        for hour, branch in expected:\n            with self.subTest(hour=hour, branch=branch):\n                result = resolve_tongshu_hour_context(date(2026, 12, 24), time(hour, 0))\n                self.assertEqual(result["hour_branch"], branch)\n                self.assertEqual(result["effective_date"], date(2026, 12, 25) if hour == 23 else date(2026, 12, 24))\n        self.assertEqual(resolve_tongshu_hour_context(date(2026, 12, 24), time(0, 0))["hour_branch"], "子")\n        self.assertEqual(resolve_tongshu_hour_context(date(2026, 12, 24), time(0, 59))["hour_branch"], "子")\n\n    def test_hour_rule_match_uses_effective_date_not_civil_date(self):\n        document = sample_ruleset()\n        document["hour_rules"][0]["hour_branch"] = "子"\n        late = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 23), local_time=time(23, 0), activity_id="travel")\n        early = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 24), local_time=time(0, 0), activity_id="travel")\n        self.assertEqual(late["effective_date"], date(2026, 12, 24))\n        self.assertEqual(early["effective_date"], date(2026, 12, 24))\n        self.assertEqual(late["rules"], early["rules"])\n        self.assertEqual(late["rules"][0]["rule_id"], "hour-1")\n\n    def test_no_matching_hour_rule_returns_none(self):',
        "test Zi-hour continuity and effective-date-based hourly rules",
    ),
])


patch_source_file("tests/test_tongshu_ruleset.py", [
    (
        'import unittest\n\nfrom engine.tongshu_ruleset import (',
        'import unittest\nfrom datetime import date, time\n\nfrom engine.tongshu_ruleset import (',
        "import date and time for fixed Zi-hour ruleset tests",
    ),
])


# Enforce the project's fixed Zi-hour convention in imported Tong Shu data,
# and make date-specific hour selectors match the effective (23:00 rollover) date.
patch_source_file("engine/tongshu_ruleset.py", [
    (
        '    for field in ("ruleset_id", "name", "version", "publisher", "edition",\n                  "license_name", "attribution", "calendar_convention",\n                  "method_notes", "retrieved_on", "coverage_start", "coverage_end",\n                  "timezone"):\n',
        '    for field in ("ruleset_id", "name", "version", "publisher", "edition",\n                  "license_name", "attribution", "calendar_convention",\n                  "method_notes", "retrieved_on", "coverage_start", "coverage_end",\n                  "timezone", "zi_hour_convention"):\n',
        "require explicit Zi-hour convention in every imported hourly ruleset",
    ),
    (
        '    _https_url(license_url, "provenance.license_url")\n',
        '    _https_url(license_url, "provenance.license_url")\n    if provenance["zi_hour_convention"] != "23:00-01:00_continuous_effective_day_rollover_at_23:00":\n        raise TongShuRulesetError("hourly ruleset must use continuous Zi 23:00-01:00 with effective-day rollover at 23:00")\n',
        "reject any hourly source that does not use the fixed continuous Zi-hour convention",
    ),
    (
        '    independently_reviewed = review.get("independent_review") is True\n',
        '    for index, rule in enumerate(hour_rules):\n        if rule.get("effective_date") is not None:\n            where = f"hour_rules[{index}]"\n            rule_date = _iso_date(rule["effective_date"], f"{where}.effective_date")\n            if not start <= rule_date <= end:\n                raise TongShuRulesetError(f"{where}.effective_date is outside ruleset coverage")\n    independently_reviewed = review.get("independent_review") is True\n',
        "validate optional effective-date selector on hourly rules",
    ),
    (
        '    rules = matching_hour_rules(document, on_date=context["effective_date"],\n                                activity_id=activity_id,\n                                hour_branch=context["hour_branch"])',
        '    rules = matching_hour_rules(document, on_date=context["effective_date"],\n                                activity_id=activity_id,\n                                hour_branch=context["hour_branch"])\n    if rules is not None:\n        rules = [rule for rule in rules\n                 if rule.get("effective_date") is None\n                 or rule["effective_date"] == context["effective_date"].isoformat()]',
        "filter hourly rules using the effective date resolved from the fixed Zi-hour convention",
    ),
])
patch_source_file("tests/test_tongshu_ruleset.py", [
    (
        '            "timezone": "Asia/Singapore",\n',
        '            "timezone": "Asia/Singapore",\n            "zi_hour_convention": "23:00-01:00_continuous_effective_day_rollover_at_23:00",\n',
        "declare the fixed Zi-hour convention in test source metadata",
    ),
    (
        '    def test_no_matching_hour_rule_returns_none(self):',
        '    def test_hour_ruleset_rejects_incompatible_zi_convention(self):\n        document = sample_ruleset()\n        document["provenance"]["zi_hour_convention"] = "midnight_rollover"\n        with self.assertRaises(TongShuRulesetError):\n            validate_ruleset(document)\n\n    def test_hour_rules_can_be_selected_by_effective_date(self):\n        document = sample_ruleset()\n        document["hour_rules"][0]["effective_date"] = "2026-12-24"\n        document["hour_rules"][0]["hour_branch"] = "子"\n        before_zi = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 23), local_time=time(22, 59), activity_id="travel")\n        late_start = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 23), local_time=time(23, 0), activity_id="travel")\n        late_end = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 23), local_time=time(23, 59), activity_id="travel")\n        early_start = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 24), local_time=time(0, 0), activity_id="travel")\n        early_end = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 24), local_time=time(0, 59), activity_id="travel")\n        chou_start = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 24), local_time=time(1, 0), activity_id="travel")\n        self.assertEqual(before_zi["rules"], None)\n        for result in (late_start, late_end, early_start, early_end):\n            self.assertEqual(result["effective_date"], date(2026, 12, 24))\n            self.assertEqual(result["hour_branch"], "子")\n            self.assertEqual(result["rules"][0]["rule_id"], "hour-1")\n        self.assertEqual(chou_start["effective_date"], date(2026, 12, 24))\n        self.assertEqual(chou_start["hour_branch"], "丑")\n        self.assertEqual(chou_start["rules"], None)\n\n    def test_no_matching_hour_rule_returns_none(self):',
        "test source conformance gate and effective-date matching across Zi boundary",
    ),
])


# Final build-time integrity guard: the generated Tong Shu importer must keep
# the project's fixed continuous Zi interval and effective-date matching.
tongshu_contract_path = root / "engine" / "tongshu_ruleset.py"
tongshu_contract = tongshu_contract_path.read_text(encoding="utf-8")
for required in (
    '"zi_hour_convention"',
    '23:00-01:00_continuous_effective_day_rollover_at_23:00',
    'def resolve_tongshu_hour_context(',
    'def matching_hour_rules_for_local_time(',
    'context["effective_date"]',
):
    if required not in tongshu_contract:
        raise SystemExit(f"Tong Shu fixed-Zi integrity guard failed: missing {required!r}")

tongshu_contract_tests = (root / "tests" / "test_tongshu_ruleset.py").read_text(encoding="utf-8")
for required in (
    'test_hour_ruleset_rejects_incompatible_zi_convention',
    'test_tongshu_hour_context_keeps_zi_continuous_across_midnight',
    'test_all_twelve_double_hour_branch_boundaries',
    'test_hour_rule_match_uses_effective_date_not_civil_date',
):
    if required not in tongshu_contract_tests:
        raise SystemExit(f"Tong Shu fixed-Zi test guard failed: missing {required!r}")

print("Verified Tong Shu importer's fixed Zi convention and effective-date regression tests.")


# Correct the effective-day grouping of the continuous Zi double-hour.
# The selected BaZi date D begins at 23:00 on D-1. Therefore its 子 period
# consists of 23:00 on D-1 plus 00:00 on D; 23:00 on D belongs to D+1.
patch_source_file("engine/forecast.py", [
    (
        r'''from datetime import date, datetime, time
''',
        r'''from datetime import date, datetime, time, timedelta
''',
        "add previous-day date arithmetic for Zi period",
    ),
    (
        r'''from engine.bazi_core import (day_pillar, BRANCHES, hour_branch_index, hour_pillar,
                              four_pillars_from_resolved_context)
''',
        r'''from engine.bazi_core import (day_pillar, BRANCHES, hour_branch_index, hour_pillar,
                              effective_day, four_pillars_from_resolved_context)
''',
        "import fixed effective-day resolver",
    ),
    (
        r'''def build_traditional_double_hours(hourly_descriptors: list[dict]) -> list[dict]:
    """Group clock-hour descriptors into the 12 traditional two-hour periods.

    Zi is represented as 23:00–01:00 and wraps across midnight. This is a
    presentation grouping only: it does not label any period auspicious.
    """
    by_hour = {int(item["hour"][:2]): item for item in hourly_descriptors}
    if set(by_hour) != set(range(24)):
        raise ValueError("hourly_descriptors must contain exactly one entry per clock hour")
    periods = []
    for branch_index, branch in enumerate(BRANCHES):
        start = (23 + branch_index * 2) % 24
        end = (start + 2) % 24
        hours = [start, (start + 1) % 24]
        periods.append({
            "branch": branch,
            "period": f"{start:02d}:00–{end:02d}:00",
            "crosses_midnight": start == 23,
            "clock_hours": [by_hour[h] for h in hours],
            "status": "TRADITIONAL_TIME_DIVISION_ONLY",
            "notice": "A traditional time division, not an auspiciousness assessment.",
        })
    return periods
''',
        r'''def build_traditional_double_hours(
    hourly_descriptors: list[dict], *,
    zi_previous_day_descriptor: dict | None = None,
    effective_bazi_date: date | None = None,
) -> list[dict]:
    """Group the 24 hours belonging to one effective BaZi day.

    The effective BaZi day D runs from 23:00 on civil date D-1 to 23:00
    on civil date D. Its 子 period is therefore D-1 23:00 plus D 00:00.
    The 23:00 row on D starts the next effective BaZi day and is deliberately
    not grouped with D 00:00. This is a time-division display, not a Tong Shu
    auspiciousness assessment.
    """
    by_hour = {int(item["hour"][:2]): item for item in hourly_descriptors}
    if set(by_hour) != set(range(24)):
        raise ValueError("hourly_descriptors must contain exactly one entry per clock hour")
    if not isinstance(effective_bazi_date, date):
        raise ValueError("effective_bazi_date is required")
    if not isinstance(zi_previous_day_descriptor, dict):
        raise ValueError("the previous civil day's 23:00 Zi descriptor is required")
    expected_date = effective_bazi_date.isoformat()
    if zi_previous_day_descriptor.get("hour") != "23:00":
        raise ValueError("the previous-day Zi descriptor must represent 23:00")
    if zi_previous_day_descriptor.get("effective_bazi_date") != expected_date:
        raise ValueError("the previous-day Zi descriptor has the wrong effective BaZi date")
    if by_hour[0].get("effective_bazi_date") != expected_date:
        raise ValueError("the selected date's 00:00 descriptor has the wrong effective BaZi date")

    periods = []
    for branch_index, branch in enumerate(BRANCHES):
        start = (23 + branch_index * 2) % 24
        end = (start + 2) % 24
        if branch_index == 0:
            period_hours = [zi_previous_day_descriptor, by_hour[0]]
            start_date = zi_previous_day_descriptor["civil_date"]
            end_date = by_hour[0]["civil_date"]
        else:
            period_hours = [by_hour[start], by_hour[(start + 1) % 24]]
            start_date = effective_bazi_date.isoformat()
            end_date = effective_bazi_date.isoformat()
        periods.append({
            "branch": branch,
            "period": f"{start:02d}:00–{end:02d}:00",
            "crosses_midnight": start == 23,
            "effective_bazi_date": expected_date,
            "start_local": f"{start_date}T{start:02d}:00",
            "end_local": f"{end_date}T{end:02d}:00",
            "clock_hours": period_hours,
            "status": "TRADITIONAL_TIME_DIVISION_ONLY",
            "notice": "A traditional time division, not an auspiciousness assessment.",
        })
    return periods
''',
        "group Zi with previous-day 23:00 and selected-day 00:00",
    ),
    (
        r'''        hours.append({"hour": f"{h:02d}:00", "day_pillar": hour_day_pillar.to_dict(),
                      "hour_pillar": hp.to_dict(), "traditional_period": branch, **descriptor})
    category_scores = [aggregate([], category=c) for c in CATEGORIES]
''',
        r'''        hours.append({"hour": f"{h:02d}:00",
                      "civil_date": selected_date.isoformat(),
                      "effective_bazi_date": effective_day(selected_date, t).isoformat(),
                      "day_pillar": hour_day_pillar.to_dict(),
                      "hour_pillar": hp.to_dict(), "traditional_period": branch, **descriptor})

    previous_zi_date = selected_date - timedelta(days=1)
    previous_zi_time = time(23, 0)
    previous_zi_day = day_pillar(previous_zi_date, previous_zi_time)
    previous_zi_hour = hour_pillar(previous_zi_day.stem_index, previous_zi_time)
    previous_zi_descriptor = {
        "hour": "23:00",
        "civil_date": previous_zi_date.isoformat(),
        "effective_bazi_date": effective_day(previous_zi_date, previous_zi_time).isoformat(),
        "day_pillar": previous_zi_day.to_dict(),
        "hour_pillar": previous_zi_hour.to_dict(),
        "traditional_period": "子",
        **assess_hour(day_branch, previous_zi_time),
    }
    category_scores = [aggregate([], category=c) for c in CATEGORIES]
''',
        "attach civil and effective dates and construct prior-day Zi segment",
    ),
    (
        r'''        "hourly_descriptors": hours,
        "traditional_double_hours": build_traditional_double_hours(hours),
''',
        r'''        "hourly_descriptors_basis": "selected_civil_date_clock_hours",
        "hourly_descriptors": hours,
        "traditional_double_hours_basis": "effective_bazi_date",
        "traditional_double_hours": build_traditional_double_hours(
            hours,
            zi_previous_day_descriptor=previous_zi_descriptor,
            effective_bazi_date=selected_date,
        ),
''',
        "label the distinct civil-date and effective-day report bases",
    ),
])

patch_source_file("tests/test_traditional_double_hours.py", [
    (
        r'''        self.assertTrue(periods[0]['crosses_midnight'])
''',
        r'''        self.assertTrue(periods[0]['crosses_midnight'])
        self.assertEqual(periods[0]['effective_bazi_date'], '2026-12-23')
        self.assertEqual(periods[0]['start_local'], '2026-12-22T23:00')
        self.assertEqual(periods[0]['end_local'], '2026-12-23T01:00')
''',
        "assert Zi period date span and effective date",
    ),
    (
        r'''    def test_periods_cover_each_clock_hour_once(self):
''',
        r'''    def test_zi_period_uses_previous_civil_day_23_and_selected_day_00(self):
        selected = date(2026, 12, 23)
        report = build_daily_diagnostic(selected)
        zi = report["traditional_double_hours"][0]
        previous_23, selected_00 = zi["clock_hours"]
        self.assertEqual(previous_23["civil_date"], "2026-12-22")
        self.assertEqual(selected_00["civil_date"], "2026-12-23")
        self.assertEqual(previous_23["effective_bazi_date"], selected.isoformat())
        self.assertEqual(selected_00["effective_bazi_date"], selected.isoformat())
        self.assertEqual(previous_23["day_pillar"]["chinese"], selected_00["day_pillar"]["chinese"])
        self.assertEqual(previous_23["hour_pillar"]["chinese"], selected_00["hour_pillar"]["chinese"])

    def test_selected_date_23_hour_belongs_to_next_effective_day(self):
        selected = date(2026, 12, 23)
        report = build_daily_diagnostic(selected)
        zi = report["traditional_double_hours"][0]
        selected_23 = report["hourly_descriptors"][23]
        self.assertEqual(selected_23["civil_date"], selected.isoformat())
        self.assertEqual(selected_23["effective_bazi_date"], "2026-12-24")
        self.assertNotEqual(selected_23["civil_date"], zi["clock_hours"][0]["civil_date"])
        self.assertEqual(zi["effective_bazi_date"], selected.isoformat())

    def test_periods_cover_each_clock_hour_once(self):
''',
        "add regression tests for continuous Zi effective-day grouping",
    ),
])

# Guard the fixed-Zi grouping after the build-time patch has been applied.
forecast_source = (root / "engine" / "forecast.py").read_text(encoding="utf-8")
for required in (
    '"effective_bazi_date": effective_day(selected_date, t).isoformat()',
    'zi_previous_day_descriptor=previous_zi_descriptor',
    '"traditional_double_hours_basis": "effective_bazi_date"',
):
    if required not in forecast_source:
        raise SystemExit(f"Zi double-hour grouping integrity guard failed: missing {required!r}")
double_hour_tests = (root / "tests" / "test_traditional_double_hours.py").read_text(encoding="utf-8")
for required in (
    "test_zi_period_uses_previous_civil_day_23_and_selected_day_00",
    "test_selected_date_23_hour_belongs_to_next_effective_day",
):
    if required not in double_hour_tests:
        raise SystemExit(f"Zi double-hour regression test guard failed: missing {required!r}")

print("Applied and verified continuous Zi effective-day double-hour grouping.")


# Keep Tong Shu selector-date context separate from the BaZi effective date.
# The historical Volume 9 day-stem/day-branch selector basis is not yet
# established from the selected 1741 edition. Never assume the BaZi 23:00
# rollover is also the Tong Shu selector's date basis.
patch_source_file("engine/tongshu_ruleset.py", [
    (
        r'''                  "timezone", "zi_hour_convention"):
''',
        r'''                  "timezone", "zi_hour_convention", "hour_selector_date_basis"):
''',
        "require an explicit Tong Shu hour-selector date basis",
    ),
    (
        r'''    if provenance["zi_hour_convention"] != "23:00-01:00_continuous_effective_day_rollover_at_23:00":
        raise TongShuRulesetError("hourly ruleset must use continuous Zi 23:00-01:00 with effective-day rollover at 23:00")
''',
        r'''    if provenance["zi_hour_convention"] != "23:00-01:00_continuous":
        raise TongShuRulesetError("hourly ruleset must declare one continuous Zi clock interval from 23:00 to 01:00")
    selector_basis = provenance["hour_selector_date_basis"]
    allowed_selector_bases = {"unresolved", "civil_almanac_date", "bazi_effective_date"}
    if selector_basis not in allowed_selector_bases:
        raise TongShuRulesetError("hour_selector_date_basis must be unresolved, civil_almanac_date, or bazi_effective_date")
    if selector_basis != "unresolved":
        _required_text(provenance, "hour_selector_date_basis_reference", "provenance")
    basis_verified = review.get("hour_selector_date_basis_verified") is True
    if basis_verified and selector_basis == "unresolved":
        raise TongShuRulesetError("an unresolved hour-selector date basis cannot be marked verified")
    if basis_verified and not provenance.get("hour_selector_date_basis_reference"):
        raise TongShuRulesetError("verified hour-selector date basis requires a source reference")
''',
        "separate Zi clock interval from source-defined selector-date basis",
    ),
    (
        r'''        if rule.get("hour_branch") not in BRANCHES:
            raise TongShuRulesetError(f"{where}.hour_branch is invalid")
        if type(rule.get("polarity")) is not int or rule.get("polarity") not in POLARITIES:
''',
        r'''        if rule.get("hour_branch") not in BRANCHES:
            raise TongShuRulesetError(f"{where}.hour_branch is invalid")
        if "effective_date" in rule:
            raise TongShuRulesetError(f"{where}.effective_date is ambiguous; use selector_date under the declared source basis")
        if rule.get("selector_date") is not None:
            _iso_date(rule["selector_date"], f"{where}.selector_date")
        if type(rule.get("polarity")) is not int or rule.get("polarity") not in POLARITIES:
''',
        "replace ambiguous hourly effective_date selectors with selector_date",
    ),
    (
        r'''    for index, rule in enumerate(hour_rules):
        if rule.get("effective_date") is not None:
            where = f"hour_rules[{index}]"
            rule_date = _iso_date(rule["effective_date"], f"{where}.effective_date")
            if not start <= rule_date <= end:
                raise TongShuRulesetError(f"{where}.effective_date is outside ruleset coverage")
    independently_reviewed = review.get("independent_review") is True
    fixtures_passed = review.get("reference_fixtures_passed") is True
    return {
        "ruleset_id": provenance["ruleset_id"],
        "status": "FORECAST_ELIGIBLE" if independently_reviewed and fixtures_passed
                  else "IMPORTABLE_PENDING_INDEPENDENT_REVIEW",
        "forecast_eligible": independently_reviewed and fixtures_passed,
''',
        r'''    for index, rule in enumerate(hour_rules):
        if rule.get("selector_date") is not None:
            where = f"hour_rules[{index}]"
            rule_date = _iso_date(rule["selector_date"], f"{where}.selector_date")
            if not start <= rule_date <= end:
                raise TongShuRulesetError(f"{where}.selector_date is outside ruleset coverage")
    independently_reviewed = review.get("independent_review") is True
    fixtures_passed = review.get("reference_fixtures_passed") is True
    basis_verified = review.get("hour_selector_date_basis_verified") is True
    forecast_eligible = (
        independently_reviewed and fixtures_passed and basis_verified
        and selector_basis != "unresolved"
    )
    return {
        "ruleset_id": provenance["ruleset_id"],
        "status": "FORECAST_ELIGIBLE" if forecast_eligible
                  else "IMPORTABLE_PENDING_INDEPENDENT_REVIEW",
        "forecast_eligible": forecast_eligible,
        "hour_selector_date_basis": selector_basis,
        "hour_selector_date_basis_verified": basis_verified,
''',
        "require verified selector-date basis before forecast eligibility",
    ),
    (
        r'''        "review_evidence": {
            "independent_review": independently_reviewed,
            "reference_fixtures_passed": fixtures_passed,
        },
''',
        r'''        "review_evidence": {
            "independent_review": independently_reviewed,
            "reference_fixtures_passed": fixtures_passed,
            "hour_selector_date_basis_verified": basis_verified,
        },
''',
        "expose source date-basis verification in review evidence",
    ),
    (
        r'''def resolve_tongshu_hour_context(civil_date: date, local_time: time) -> dict:
    """Resolve hour branch and effective Tong Shu date under fixed Zi 23:00-01:00.

    23:00-23:59 on civil date D and 00:00-00:59 on D+1 share
    effective BaZi date D+1. Callers must first convert an instant to the
    correct local wall time in the ruleset timezone.
    """
    if not isinstance(civil_date, date) or not isinstance(local_time, time):
        raise TongShuRulesetError("civil_date and local_time must be date and time objects")
    from engine.bazi_core import effective_day
    branches = "子丑寅卯辰巳午未申酉戌亥"
    branch_index = ((local_time.hour + 1) // 2) % 12
    return {"effective_date": effective_day(civil_date, local_time),
            "hour_branch": branches[branch_index]}


def matching_hour_rules_for_local_time(document: dict, *, civil_date: date,
                                       local_time: time, activity_id: str) -> dict:
    """Match hourly rules against the effective date, never the raw civil date."""
    context = resolve_tongshu_hour_context(civil_date, local_time)
    rules = matching_hour_rules(document, on_date=context["effective_date"],
                                activity_id=activity_id,
                                hour_branch=context["hour_branch"])
    if rules is not None:
        rules = [rule for rule in rules
                 if rule.get("effective_date") is None
                 or rule["effective_date"] == context["effective_date"].isoformat()]
    return {**context, "rules": rules}
''',
        r'''def resolve_tongshu_hour_context(civil_date: date, local_time: time) -> dict:
    """Return separate civil-almanac and BaZi dates plus the continuous hour branch.

    This helper does not choose the date basis for a historical Tong Shu
    day-stem/day-branch selector. That basis must be declared and verified
    from the selected source edition before an hourly rule can be matched.
    """
    if not isinstance(civil_date, date) or not isinstance(local_time, time):
        raise TongShuRulesetError("civil_date and local_time must be date and time objects")
    from engine.bazi_core import effective_day
    branches = "子丑寅卯辰巳午未申酉戌亥"
    branch_index = ((local_time.hour + 1) // 2) % 12
    return {
        "civil_almanac_date": civil_date,
        "bazi_effective_date": effective_day(civil_date, local_time),
        "hour_branch": branches[branch_index],
    }


def matching_hour_rules_for_local_time(document: dict, *, civil_date: date,
                                       local_time: time, activity_id: str) -> dict:
    """Match only when the ruleset's source-defined selector-date basis is verified."""
    validation = validate_ruleset(document)
    context = resolve_tongshu_hour_context(civil_date, local_time)
    selector_basis = validation["hour_selector_date_basis"]
    if (selector_basis == "unresolved"
            or not validation["hour_selector_date_basis_verified"]):
        return {
            **context,
            "selector_date_basis": selector_basis,
            "selector_date": None,
            "rules": None,
            "status": "UNRESOLVED_SOURCE_DATE_BASIS",
        }
    selector_date = (
        context["civil_almanac_date"]
        if selector_basis == "civil_almanac_date"
        else context["bazi_effective_date"]
    )
    rules = matching_hour_rules(
        document, on_date=selector_date, activity_id=activity_id,
        hour_branch=context["hour_branch"],
    )
    return {
        **context,
        "selector_date_basis": selector_basis,
        "selector_date": selector_date,
        "rules": rules,
        "status": "MATCHED" if rules else "NO_MATCH",
    }
''',
        "keep Tong Shu selector date separate and fail closed while unresolved",
    ),
    (
        r'''def matching_hour_rules(document: dict, *, on_date: date, activity_id: str, hour_branch: str) -> list[dict] | None:
    """Return explicit matching hour rules, or None when evidence is absent."""
    validate_ruleset(document)
    if not _date_is_covered(document, on_date):
        return None
    matches = [rule for rule in document["hour_rules"]
               if rule["activity_id"] == activity_id and rule["hour_branch"] == hour_branch]
    return matches or None
''',
        r'''def matching_hour_rules(document: dict, *, on_date: date, activity_id: str, hour_branch: str) -> list[dict] | None:
    """Match on an explicitly supplied source-selector date, only after its basis is verified."""
    validation = validate_ruleset(document)
    if not validation["hour_selector_date_basis_verified"]:
        return None
    if not _date_is_covered(document, on_date):
        return None
    matches = [
        rule for rule in document["hour_rules"]
        if rule["activity_id"] == activity_id
        and rule["hour_branch"] == hour_branch
        and (rule.get("selector_date") is None
             or rule["selector_date"] == on_date.isoformat())
    ]
    return matches or None
''',
        "block direct hourly matches until selector-date basis is verified",
    ),
])

patch_source_file("tests/test_tongshu_ruleset.py", [
    (
        r'''            "zi_hour_convention": "23:00-01:00_continuous_effective_day_rollover_at_23:00",
''',
        r'''            "zi_hour_convention": "23:00-01:00_continuous",
            "hour_selector_date_basis": "unresolved",
''',
        "separate clock interval from unresolved Tong Shu selector-date basis in fixture",
    ),
    (
        r'''        document["review"] = {"independent_review": True, "reference_fixtures_passed": True}
        self.assertTrue(validate_ruleset(document)["forecast_eligible"])
''',
        r'''        document["provenance"]["hour_selector_date_basis"] = "bazi_effective_date"
        document["provenance"]["hour_selector_date_basis_reference"] = "Synthetic contract fixture; not a historical source claim."
        document["review"] = {
            "independent_review": True,
            "reference_fixtures_passed": True,
            "hour_selector_date_basis_verified": True,
        }
        self.assertTrue(validate_ruleset(document)["forecast_eligible"])
''',
        "require explicit date-basis review for forecast eligibility",
    ),
    (
        r'''    def test_tongshu_hour_context_keeps_zi_continuous_across_midnight(self):
        late = resolve_tongshu_hour_context(date(2026, 12, 23), time(23, 0))
        early = resolve_tongshu_hour_context(date(2026, 12, 24), time(0, 59))
        self.assertEqual(late, {"effective_date": date(2026, 12, 24), "hour_branch": "子"})
        self.assertEqual(early, late)
        self.assertEqual(resolve_tongshu_hour_context(date(2026, 12, 24), time(1, 0))["hour_branch"], "丑")
        self.assertEqual(resolve_tongshu_hour_context(date(2026, 12, 23), time(22, 59))["hour_branch"], "亥")
''',
        r'''    def test_tongshu_hour_context_keeps_bazi_zi_day_continuous_but_dates_separate(self):
        late = resolve_tongshu_hour_context(date(2026, 12, 23), time(23, 0))
        early = resolve_tongshu_hour_context(date(2026, 12, 24), time(0, 59))
        self.assertEqual(late["civil_almanac_date"], date(2026, 12, 23))
        self.assertEqual(early["civil_almanac_date"], date(2026, 12, 24))
        self.assertEqual(late["bazi_effective_date"], date(2026, 12, 24))
        self.assertEqual(early["bazi_effective_date"], date(2026, 12, 24))
        self.assertEqual(late["hour_branch"], "子")
        self.assertEqual(early["hour_branch"], "子")
        chou = resolve_tongshu_hour_context(date(2026, 12, 24), time(1, 0))
        self.assertEqual(chou["hour_branch"], "丑")
        self.assertEqual(chou["bazi_effective_date"], date(2026, 12, 24))
        hai = resolve_tongshu_hour_context(date(2026, 12, 23), time(22, 59))
        self.assertEqual(hai["hour_branch"], "亥")
''',
        "test distinct Tong Shu civil date and continuous BaZi effective date",
    ),
    (
        r'''                self.assertEqual(result["effective_date"], date(2026, 12, 25) if hour == 23 else date(2026, 12, 24))
''',
        r'''                self.assertEqual(result["bazi_effective_date"], date(2026, 12, 25) if hour == 23 else date(2026, 12, 24))
                self.assertEqual(result["civil_almanac_date"], date(2026, 12, 24))
''',
        "assert both date contexts at every double-hour boundary",
    ),
    (
        r'''    def test_hour_rule_match_uses_effective_date_not_civil_date(self):
        document = sample_ruleset()
        document["hour_rules"][0]["hour_branch"] = "子"
        late = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 23), local_time=time(23, 0), activity_id="travel")
        early = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 24), local_time=time(0, 0), activity_id="travel")
        self.assertEqual(late["effective_date"], date(2026, 12, 24))
        self.assertEqual(early["effective_date"], date(2026, 12, 24))
        self.assertEqual(late["rules"], early["rules"])
        self.assertEqual(late["rules"][0]["rule_id"], "hour-1")
''',
        r'''    def test_unresolved_selector_date_basis_never_matches_hour_rules(self):
        document = sample_ruleset()
        document["hour_rules"][0]["hour_branch"] = "子"
        late = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 23),
            local_time=time(23, 0), activity_id="travel")
        early = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 24),
            local_time=time(0, 0), activity_id="travel")
        for result in (late, early):
            self.assertIsNone(result["selector_date"])
            self.assertIsNone(result["rules"])
            self.assertEqual(result["status"], "UNRESOLVED_SOURCE_DATE_BASIS")

    def test_hour_rule_match_uses_explicit_verified_bazi_date_basis(self):
        document = sample_ruleset()
        document["provenance"]["hour_selector_date_basis"] = "bazi_effective_date"
        document["provenance"]["hour_selector_date_basis_reference"] = "Synthetic contract fixture; not a historical source claim."
        document["review"]["hour_selector_date_basis_verified"] = True
        document["hour_rules"][0]["selector_date"] = "2026-12-24"
        document["hour_rules"][0]["hour_branch"] = "子"
        late = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 23),
            local_time=time(23, 0), activity_id="travel")
        early = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 24),
            local_time=time(0, 0), activity_id="travel")
        self.assertEqual(late["selector_date"], date(2026, 12, 24))
        self.assertEqual(early["selector_date"], date(2026, 12, 24))
        self.assertEqual(late["rules"], early["rules"])
        self.assertEqual(late["rules"][0]["rule_id"], "hour-1")

    def test_hour_rule_match_can_use_explicit_verified_civil_almanac_basis(self):
        document = sample_ruleset()
        document["provenance"]["hour_selector_date_basis"] = "civil_almanac_date"
        document["provenance"]["hour_selector_date_basis_reference"] = "Synthetic contract fixture; not a historical source claim."
        document["review"]["hour_selector_date_basis_verified"] = True
        document["hour_rules"][0]["selector_date"] = "2026-12-23"
        document["hour_rules"][0]["hour_branch"] = "子"
        late = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 23),
            local_time=time(23, 0), activity_id="travel")
        early = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 24),
            local_time=time(0, 0), activity_id="travel")
        self.assertEqual(late["selector_date"], date(2026, 12, 23))
        self.assertEqual(late["rules"][0]["rule_id"], "hour-1")
        self.assertEqual(early["selector_date"], date(2026, 12, 24))
        self.assertIsNone(early["rules"])
''',
        "replace implicit BaZi-date matching with explicit source-defined basis tests",
    ),
    (
        r'''        document["provenance"]["zi_hour_convention"] = "midnight_rollover"
''',
        r'''        document["provenance"]["zi_hour_convention"] = "split_early_late_zi"
''',
        "reject split Zi clock intervals without conflating selector-date basis",
    ),
    (
        r'''    def test_hour_rules_can_be_selected_by_effective_date(self):
        document = sample_ruleset()
        document["hour_rules"][0]["effective_date"] = "2026-12-24"
        document["hour_rules"][0]["hour_branch"] = "子"
        before_zi = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 23), local_time=time(22, 59), activity_id="travel")
        late_start = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 23), local_time=time(23, 0), activity_id="travel")
        late_end = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 23), local_time=time(23, 59), activity_id="travel")
        early_start = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 24), local_time=time(0, 0), activity_id="travel")
        early_end = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 24), local_time=time(0, 59), activity_id="travel")
        chou_start = matching_hour_rules_for_local_time(document, civil_date=date(2026, 12, 24), local_time=time(1, 0), activity_id="travel")
        self.assertEqual(before_zi["rules"], None)
        for result in (late_start, late_end, early_start, early_end):
            self.assertEqual(result["effective_date"], date(2026, 12, 24))
            self.assertEqual(result["hour_branch"], "子")
            self.assertEqual(result["rules"][0]["rule_id"], "hour-1")
        self.assertEqual(chou_start["effective_date"], date(2026, 12, 24))
        self.assertEqual(chou_start["hour_branch"], "丑")
        self.assertEqual(chou_start["rules"], None)
''',
        r'''    def test_hour_rules_can_be_selected_by_verified_source_date_basis(self):
        document = sample_ruleset()
        document["provenance"]["hour_selector_date_basis"] = "bazi_effective_date"
        document["provenance"]["hour_selector_date_basis_reference"] = "Synthetic contract fixture; not a historical source claim."
        document["review"]["hour_selector_date_basis_verified"] = True
        document["hour_rules"][0]["selector_date"] = "2026-12-24"
        document["hour_rules"][0]["hour_branch"] = "子"
        before_zi = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 23),
            local_time=time(22, 59), activity_id="travel")
        late_start = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 23),
            local_time=time(23, 0), activity_id="travel")
        late_end = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 23),
            local_time=time(23, 59), activity_id="travel")
        early_start = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 24),
            local_time=time(0, 0), activity_id="travel")
        early_end = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 24),
            local_time=time(0, 59), activity_id="travel")
        chou_start = matching_hour_rules_for_local_time(
            document, civil_date=date(2026, 12, 24),
            local_time=time(1, 0), activity_id="travel")
        self.assertIsNone(before_zi["rules"])
        for result in (late_start, late_end, early_start, early_end):
            self.assertEqual(result["selector_date"], date(2026, 12, 24))
            self.assertEqual(result["hour_branch"], "子")
            self.assertEqual(result["rules"][0]["rule_id"], "hour-1")
        self.assertEqual(chou_start["selector_date"], date(2026, 12, 24))
        self.assertEqual(chou_start["hour_branch"], "丑")
        self.assertIsNone(chou_start["rules"])
''',
        "test selector-date matching only after explicit source basis verification",
    ),
    (
        r'''    def test_no_matching_hour_rule_returns_none(self):
''',
        r'''    def test_unverified_basis_blocks_direct_hour_rule_matching(self):
        document = sample_ruleset()
        document["provenance"]["hour_selector_date_basis"] = "bazi_effective_date"
        document["provenance"]["hour_selector_date_basis_reference"] = "Synthetic contract fixture; not a historical source claim."
        document["hour_rules"][0]["hour_branch"] = "子"
        self.assertIsNone(matching_hour_rules(
            document, on_date=date(2026, 12, 24),
            activity_id="travel", hour_branch="子"))

    def test_no_matching_hour_rule_returns_none(self):
''',
        "ensure direct hour-rule matcher also fails closed",
    ),
])

# Final integrity guard: no Tong Shu hour selector may silently inherit the
# BaZi effective date. Both date contexts remain visible and source basis is
# required before any hourly rule can match.
tongshu_ruleset_source = (root / "engine" / "tongshu_ruleset.py").read_text(encoding="utf-8")
for required in (
    '"hour_selector_date_basis"',
    '"civil_almanac_date"',
    '"bazi_effective_date"',
    '"selector_date"',
    '"UNRESOLVED_SOURCE_DATE_BASIS"',
    '"hour_selector_date_basis_verified"',
):
    if required not in tongshu_ruleset_source:
        raise SystemExit(f"Tong Shu date-context integrity guard failed: missing {required!r}")
for forbidden in (
    'return {"effective_date": effective_day(civil_date, local_time)',
    'on_date=context["effective_date"]',
    'rule.get("effective_date")',
):
    if forbidden in tongshu_ruleset_source:
        raise SystemExit(f"Tong Shu date-context integrity guard found an implicit BaZi date assumption: {forbidden!r}")

tongshu_ruleset_tests = (root / "tests" / "test_tongshu_ruleset.py").read_text(encoding="utf-8")
for required in (
    "test_tongshu_hour_context_keeps_bazi_zi_day_continuous_but_dates_separate",
    "test_unresolved_selector_date_basis_never_matches_hour_rules",
    "test_hour_rule_match_uses_explicit_verified_bazi_date_basis",
    "test_hour_rule_match_can_use_explicit_verified_civil_almanac_basis",
    "test_unverified_basis_blocks_direct_hour_rule_matching",
):
    if required not in tongshu_ruleset_tests:
        raise SystemExit(f"Tong Shu date-context regression guard failed: missing {required!r}")

print("Verified separate Tong Shu selector-date and BaZi effective-date contexts.")



# The hourly branch-opposition descriptor must use the Day Branch belonging
# to that hour's effective BaZi day. At 23:00 the effective day has advanced;
# using the selected civil day's noon branch produces a stale descriptor.
patch_source_file("engine/forecast.py", [
    (
        '        descriptor = assess_hour(day_branch, t)\n        # The 23:00 Zi hour begins the next BaZi day, so its hour stem\n        # must be derived from that effective day\'s Day Pillar, not noon\'s.\n        hour_day_pillar = day_pillar(selected_date, t)\n',
        '        # Resolve the effective BaZi day before calculating any\n        # day-branch-dependent hourly descriptor.\n        hour_day_pillar = day_pillar(selected_date, t)\n        descriptor = assess_hour(hour_day_pillar.branch, t)\n',
        "use each hour's effective BaZi day branch for branch-opposition descriptor",
    ),
])

patch_source_file("tests/test_forecast_pillars.py", [
    (
        '    def test_zi_start_day_boundary_is_exposed(self):\n',
        '    def test_23_hour_branch_descriptor_uses_next_effective_day(self):\n        selected = date(2026, 1, 8)  # 壬午; next effective day is 癸未.\n        result = build_daily_diagnostic(selected)\n        selected_23 = result["hourly_descriptors"][23]\n        previous_23 = result["traditional_double_hours"][0]["clock_hours"][0]\n        self.assertEqual(selected_23["day_pillar"]["branch"], "未")\n        self.assertFalse(selected_23["opposes_day_branch"])\n        self.assertEqual(previous_23["day_pillar"]["branch"], "午")\n        self.assertTrue(previous_23["opposes_day_branch"])\n\n    def test_zi_start_day_boundary_is_exposed(self):\n',
        "regress stale day-branch opposition descriptor across Zi rollover",
    ),
])
print("Applied effective-day branch descriptor correction and Zi rollover regression.")


# Widen the manual-review guard to cover both the sampled ephemeris residual
# (up to about 13m54s in 2026) and a 15-minute birth-time offset from the true
# published HKO boundary. A 20-minute guard did not cover their sum.
patch_source_file("engine/solar_terms.py", [
    (
        """boundary_guard_minutes: int = 20""",
        """boundary_guard_minutes: int = 30""",
        "widen estimated solar-term review guard to cover model residual plus 15-minute offset",
    ),
])
patch_source_file("engine/bazi_chart.py", [
    (
        """boundary_guard_minutes: int = 20""",
        """boundary_guard_minutes: int = 30""",
        "align chart review guard with conservative 30-minute resolver guard",
    ),
])
patch_source_file("tests/test_hko_2026_jie_times.py", [
    (
        """self.assertEqual(chart["solar_term_context"]["boundary_guard_minutes"], 20)""",
        """self.assertEqual(chart["solar_term_context"]["boundary_guard_minutes"], 30)""",
        "expect 30-minute chart guard",
    ),
    (
        """self.assertEqual(result["boundary_guard_minutes"], 20)""",
        """self.assertEqual(result["boundary_guard_minutes"], 30)""",
        "expect 30-minute resolver guard",
    ),
    (
        """if __name__ == "__main__":""",
        """    def test_guard_covers_15_minutes_around_all_published_hko_jie_times(self):
        for longitude, expected, name in HKO_2026_JIE_TIMES:
            for offset in (-15, 15):
                with self.subTest(jie=name, offset_minutes=offset):
                    birth = expected + timedelta(minutes=offset)
                    result = resolve_bazi_context(
                        birth, zone_name="Asia/Hong_Kong", boundary_guard_minutes=30
                    )
                    self.assertTrue(result["requires_manual_verification"])

if __name__ == "__main__":""",
        "test published HKO boundaries with both 15-minute sides",
    ),
])

# Pin the 2022 Swiss Ephemeris Li Chun regression to the published HKO date
# and minute, rather than deriving the expected date from the actual result.
patch_source_file("tests/test_solar_terms_swiss.py", [
    (
        """from datetime import timezone""",
        """from datetime import datetime, timezone""",
        "import datetime for fixed HKO reference instant",
    ),
    (
        """        actual = solar_term_instant(2022, 315.0)
        expected = actual.replace(hour=20, minute=50, second=46, microsecond=0)
        self.assertLess(abs((actual - expected).total_seconds()), 3.0)""",
        """        actual = solar_term_instant(2022, 315.0)
        # HKO Almanac 2022: 4 February 04:51 HKT = 3 February 20:51 UTC.
        # HKO publishes minute precision, so allow a 30-second rounding window.
        expected = datetime(2022, 2, 3, 20, 51, tzinfo=timezone.utc)
        self.assertLessEqual(abs((actual - expected).total_seconds()), 30.0)""",
        "pin Swiss Ephemeris Li Chun test to independent HKO date/time",
    ),
])
print("Applied conservative HKO-backed Jie guard and fixed-date Swiss provider reference test.")


# Render actual hourly diagnostic API fields; branch opposition is descriptive
# only and must never be presented as an auspiciousness verdict.
patch_source_file("app.js", [
    (
        """async function loadDailyDiagnostic(){""",
        """function formatHourlyDiagnostic(report){
  const rows=(report.hourly_descriptors||[]).map(x=>{
    const pillar=x.day_pillar||{};
    const relation=x.opposes_day_branch===true?'Opposes the effective day branch':x.opposes_day_branch===false?'Does not oppose the effective day branch':'Branch relation unavailable';
    return '<li><strong>'+escapeHtml(x.hour||'Time unavailable')+'</strong> · '+escapeHtml(x.hour_branch||'Branch unavailable')+'时 · effective BaZi date '+escapeHtml(x.effective_bazi_date||'—')+' · day pillar '+escapeHtml(pillar.chinese||'—')+' · '+escapeHtml(relation)+'</li>';
  }).join('');
  const periods=(report.traditional_double_hours||[]).map(x=>{
    const hours=(x.clock_hours||[]).map(h=>escapeHtml(h.civil_date||'—')+' '+escapeHtml(h.hour||'—')+' ('+escapeHtml(h.effective_bazi_date||'—')+')').join(' + ');
    return '<li><strong>'+escapeHtml(x.branch||'—')+'时 '+escapeHtml(x.period||'')+'</strong> · '+hours+'</li>';
  }).join('');
  return '<h3>24 civil-clock hour descriptors</h3><ul>'+(rows||'<li>No hourly descriptors supplied.</li>')+'</ul><p class="muted">Branch opposition is a calendar relationship only; it is not an auspicious or inauspicious-hour verdict.</p><h3>12 traditional double-hours</h3><ul>'+(periods||'<li>No double-hour grouping supplied.</li>')+'</ul><p class="muted">The 子 hour is one continuous 23:00–01:00 interval. The 23:00 segment belongs to the next effective BaZi date; 00:00 belongs to the selected effective date when its report date is selected.</p>';
}
async function loadDailyDiagnostic(){""",
        "add field-correct hourly diagnostic formatter with effective-day context",
    ),
])

app_path = root / "app.js"
app_source = app_path.read_text(encoding="utf-8")
pattern = r"    const hours=\(report\.hourly_descriptors\|\|\[\]\)\.slice\(0,12\).*?\n    panel\.innerHTML=.*?;\n"
replacement = (
    "    panel.innerHTML='<strong>Calendar diagnostic · '+escapeHtml(report.date||$('forecastDate').value)"
    "+'</strong><p>Day pillar: '+escapeHtml(pillar.stem||'—')+' '+escapeHtml(pillar.branch||'—')"
    "+'</p><p>Solar-term context: '+escapeHtml(facts.solar_context_status||'Not specified')"
    "+'</p><p>'+escapeHtml(report.notice||'Diagnostic only; no personalised fortune score generated.')"
    "+'</p>'+formatHourlyDiagnostic(report);\n"
)
app_source, count = re.subn(pattern, lambda _: replacement, app_source, count=1, flags=re.DOTALL)
if count != 1:
    raise SystemExit("Could not safely replace the old hourly diagnostic renderer.")
app_path.write_text(app_source, encoding="utf-8")
print("Applied full hourly diagnostic rendering.")

patch_source_file("tests/test_frontend_backup.js", [
    (
        """console.log("Browser backup validation and restore tests passed.");""",
        """const hourlyStart = app.indexOf("function formatHourlyDiagnostic");
const hourlyEnd = app.indexOf("async function loadDailyDiagnostic", hourlyStart);
assert.ok(hourlyStart >= 0 && hourlyEnd > hourlyStart, "hourly formatter must exist");
const hourlySandbox = { escapeHtml: value => String(value ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c])) };
vm.runInNewContext(app.slice(hourlyStart, hourlyEnd) + "\\nthis.formatHourlyDiagnostic = formatHourlyDiagnostic;", hourlySandbox);
const sampleHours = Array.from({length:24}, (_, hour) => ({
  hour: String(hour).padStart(2,"0")+":00", hour_branch: hour===23 || hour===0 ? "子" : "丑",
  effective_bazi_date: hour===23 ? "2026-12-24" : "2026-12-23",
  day_pillar: {chinese: hour===23 ? "癸未" : "壬午"},
  opposes_day_branch: hour===23 ? false : hour===0 ? true : null
}));
const hourlyHtml = hourlySandbox.formatHourlyDiagnostic({
  hourly_descriptors: sampleHours,
  traditional_double_hours: [{branch:"子",period:"23:00–01:00",clock_hours:[
    {civil_date:"2026-12-23",hour:"23:00",effective_bazi_date:"2026-12-24"},
    {civil_date:"2026-12-24",hour:"00:00",effective_bazi_date:"2026-12-24"}
  ]}]
});
assert.match(hourlyHtml, /24 civil-clock hour descriptors/);
assert.match(hourlyHtml, /23:00/);
assert.match(hourlyHtml, /00:00/);
assert.match(hourlyHtml, /2026-12-24/);
assert.match(hourlyHtml, /Opposes the effective day branch/);
assert.match(hourlyHtml, /not an auspicious or inauspicious-hour verdict/);
assert.match(hourlyHtml, /12 traditional double-hours/);
assert.doesNotMatch(hourlyHtml, /<script>/);
console.log("Browser backup and hourly diagnostic rendering tests passed.");""",
        "add synthetic UI tests for actual API field mapping and Zi-hour effective date",
    ),
])


# Carry the user's stated birth-time accuracy into the report. The entered time
# remains the calculation input, but uncertain inputs must not be presented as
# equally reliable day/hour pillars. Birthplace is recorded, never geocoded or
# used to silently infer a timezone or longitude.
patch_source_file("engine/bazi_report.py", [
    (
        """                               include_luck_pillars: bool = True) -> dict[str, Any]:""",
        """                               include_luck_pillars: bool = True,
                               time_accuracy: str = "unknown",
                               birth_place: str | None = None) -> dict[str, Any]:""",
        "accept birth-time accuracy and reported birthplace metadata",
    ),
    (
        """    if birth_instant.tzinfo is None or birth_instant.utcoffset() is None:
        raise ValueError("birth_instant must be timezone-aware")
    pillars = chart.get("pillars", chart)""",
        """    if birth_instant.tzinfo is None or birth_instant.utcoffset() is None:
        raise ValueError("birth_instant must be timezone-aware")
    allowed_accuracy = {"exact", "approx15", "approx2", "unknown"}
    if not isinstance(time_accuracy, str) or time_accuracy not in allowed_accuracy:
        raise ValueError("time_accuracy must be exact, approx15, approx2 or unknown")
    if birth_place is not None and (not isinstance(birth_place, str) or len(birth_place) > 300):
        raise ValueError("birth_place must be text no longer than 300 characters")
    pillars = chart.get("pillars", chart)
    local_birth = datetime.fromisoformat(chart["local_birth_time"])
    minute_of_day = local_birth.hour * 60 + local_birth.minute
    hour_boundaries = (60, 180, 300, 420, 540, 660, 780, 900, 1020, 1140, 1260, 1380)
    nearest_hour_boundary = min(min(abs(minute_of_day - boundary), 1440 - abs(minute_of_day - boundary)) for boundary in hour_boundaries)
    zi_boundary_distance = min(abs(minute_of_day - 1380), 1440 - abs(minute_of_day - 1380))
    time_warnings = []
    day_reliability = "HIGH"
    hour_reliability = "HIGH"
    if time_accuracy == "approx15":
        day_reliability = "QUALIFIED" if zi_boundary_distance <= 30 else "HIGH"
        hour_reliability = "QUALIFIED" if nearest_hour_boundary <= 30 else "HIGH"
        if zi_boundary_distance <= 30:
            time_warnings.append("The stated ±15–30 minute uncertainty may cross the fixed 23:00 BaZi day boundary; the Day Pillar may change.")
        if nearest_hour_boundary <= 30:
            time_warnings.append("The stated ±15–30 minute uncertainty may cross a two-hour branch boundary; the Hour Pillar may change.")
    elif time_accuracy == "approx2":
        hour_reliability = "LOW"
        time_warnings.append("With an estimated ±1–2 hour birth time, the Hour Pillar is not reliable and should be treated as provisional.")
        if zi_boundary_distance <= 120:
            day_reliability = "LOW"
            time_warnings.append("The estimate is within two hours of the 23:00 Zi rollover; the Day Pillar may also change.")
    elif time_accuracy == "unknown":
        day_reliability = "UNRELIABLE"
        hour_reliability = "UNRELIABLE"
        time_warnings.append("Birth-time accuracy is unknown. The displayed Day and Hour Pillars are based only on the entered time and must not be treated as confirmed.")
    time_accuracy_context = {
        "reported_accuracy": time_accuracy,
        "reported_birth_place": birth_place or "",
        "timezone_used": chart.get("timezone"),
        "time_basis": "civil local time; birthplace is recorded but is not used to infer historical timezone or longitude",
        "day_pillar_reliability": day_reliability,
        "hour_pillar_reliability": hour_reliability,
        "warnings": time_warnings,
    }""",
        "derive conservative Day/Hour Pillar reliability from reported birth-time uncertainty",
    ),
    (
        """        "source_chart_status": chart.get("calculation_status", "INPUT_CHART_STATUS_NOT_SUPPLIED"),""",
        """        "time_accuracy_context": time_accuracy_context,
        "source_chart_status": chart.get("calculation_status", "INPUT_CHART_STATUS_NOT_SUPPLIED"),""",
        "include birth-time accuracy context in the structured report",
    ),
])

patch_source_file("engine/workbench.py", [
    (
        """                         include_luck_pillars: bool = True) -> dict:""",
        """                         include_luck_pillars: bool = True,
                         time_accuracy: str = "unknown",
                         birth_place: str | None = None) -> dict:""",
        "accept birth-time accuracy and birthplace in workbench API",
    ),
    (
        """        timezone_name=timezone_name, gender_convention=gender_convention,
        include_luck_pillars=include_luck_pillars)""",
        """        timezone_name=timezone_name, gender_convention=gender_convention,
        include_luck_pillars=include_luck_pillars,
        time_accuracy=time_accuracy, birth_place=birth_place)""",
        "forward birth-time accuracy and birthplace to report assembly",
    ),
])

patch_source_file("engine/local_api.py", [
    (
        """return self._send(200, bazi_analysis_report(data['birth_datetime'], timezone_name=data.get('timezone','Asia/Singapore'), solar_time_mode=data.get('solar_time_mode','civil'), longitude_degrees=data.get('longitude_degrees'), gender_convention=data.get('gender_convention'), include_luck_pillars=data.get('include_luck_pillars',True)))""",
        """return self._send(200, bazi_analysis_report(data['birth_datetime'], timezone_name=data.get('timezone','Asia/Singapore'), solar_time_mode=data.get('solar_time_mode','civil'), longitude_degrees=data.get('longitude_degrees'), gender_convention=data.get('gender_convention'), include_luck_pillars=data.get('include_luck_pillars',True), time_accuracy=data.get('time_accuracy','unknown'), birth_place=data.get('birth_place')))""",
        "pass birth-time accuracy and birthplace metadata through local API",
    ),
])

patch_source_file("app.js", [
    (
        """  const audit=r.convention_audit||{};""",
        """  const accuracy=r.time_accuracy_context||{};
  const accuracyLabels={exact:'Exact',approx15:'Approximate (±15–30 minutes)',approx2:'Estimated (±1–2 hours)',unknown:'Unknown'};
  const accuracyHtml='<h3>Birth-time accuracy and assumptions</h3><p>Reported accuracy: '+escapeHtml(accuracyLabels[accuracy.reported_accuracy]||'Unknown')+'. Day Pillar reliability: '+escapeHtml(accuracy.day_pillar_reliability||'Not supplied')+'. Hour Pillar reliability: '+escapeHtml(accuracy.hour_pillar_reliability||'Not supplied')+'.</p><p>Birthplace recorded: '+escapeHtml(accuracy.reported_birth_place||'Not supplied')+'. Timezone used: '+escapeHtml(accuracy.timezone_used||'Not supplied')+'.</p><p class="muted">'+escapeHtml(accuracy.time_basis||'Birthplace/timezone relationship not supplied.')+'</p>'+(accuracy.warnings||[]).map(w=>'<p class="caution">'+escapeHtml(w)+'</p>').join('');
  const audit=r.convention_audit||{};""",
        "render reported birth-time accuracy and reliability warnings",
    ),
    (
        """const auditHtml=""",
        """const auditHtml=accuracyHtml+""",
        "include birth-time uncertainty section in report display",
    ),
    (
        """if(!profile?.birthDate||!profile?.birthTime){feedback.textContent='Please save your date and time of birth in the Birth Profile first.';return;}""",
        """if(!profile?.birthDate||!profile?.birthTime){feedback.textContent='Please enter your best-known birth time. If it is uncertain, select the matching accuracy level; the report will qualify affected pillars.';return;}""",
        "explain that an entered best estimate is required even when accuracy is unknown",
    ),
    (
        """body:JSON.stringify({birth_datetime:birthDatetime,timezone:zone,gender_convention:choice==='none'?null:choice,include_luck_pillars:true})""",
        """body:JSON.stringify({birth_datetime:birthDatetime,timezone:zone,gender_convention:choice==='none'?null:choice,include_luck_pillars:true,time_accuracy:profile.timeAccuracy||'unknown',birth_place:profile.birthPlace||''})""",
        "send saved time accuracy and birthplace as report metadata",
    ),
])

accuracy_test = root / "tests" / "test_bazi_time_accuracy.py"
accuracy_test.write_text('''"""Birth-time uncertainty must be visible in the BaZi report."""\nimport unittest\nfrom engine.workbench import bazi_analysis_report\n\n\nclass BirthTimeAccuracyTests(unittest.TestCase):\n    def build(self, clock, accuracy, place="Kuala Lumpur, Malaysia"):\n        return bazi_analysis_report(\n            "1990-06-15T" + clock + ":00+08:00",\n            timezone_name="Asia/Singapore",\n            include_luck_pillars=False,\n            time_accuracy=accuracy,\n            birth_place=place,\n        )\n\n    def test_exact_time_is_reported_without_uncertainty_warning(self):\n        context = self.build("12:00", "exact")["time_accuracy_context"]\n        self.assertEqual(context["reported_accuracy"], "exact")\n        self.assertEqual(context["day_pillar_reliability"], "HIGH")\n        self.assertEqual(context["hour_pillar_reliability"], "HIGH")\n        self.assertEqual(context["warnings"], [])\n\n    def test_approximate_time_near_zi_rollover_qualifies_day_and_hour(self):\n        context = self.build("22:45", "approx15")["time_accuracy_context"]\n        self.assertEqual(context["day_pillar_reliability"], "QUALIFIED")\n        self.assertEqual(context["hour_pillar_reliability"], "QUALIFIED")\n        self.assertTrue(any("23:00" in warning for warning in context["warnings"]))\n\n    def test_one_to_two_hour_estimate_marks_hour_uncertain(self):\n        context = self.build("22:00", "approx2")["time_accuracy_context"]\n        self.assertEqual(context["hour_pillar_reliability"], "LOW")\n        self.assertEqual(context["day_pillar_reliability"], "LOW")\n\n    def test_unknown_time_marks_day_and_hour_unreliable(self):\n        context = self.build("12:00", "unknown")["time_accuracy_context"]\n        self.assertEqual(context["day_pillar_reliability"], "UNRELIABLE")\n        self.assertEqual(context["hour_pillar_reliability"], "UNRELIABLE")\n\n    def test_birthplace_is_recorded_but_not_used_to_infer_timezone(self):\n        context = self.build("12:00", "exact", "Kuala Lumpur, Malaysia")["time_accuracy_context"]\n        self.assertEqual(context["reported_birth_place"], "Kuala Lumpur, Malaysia")\n        self.assertEqual(context["timezone_used"], "Asia/Singapore")\n        self.assertIn("not used to infer", context["time_basis"])\n\n    def test_invalid_accuracy_is_rejected(self):\n        with self.assertRaises(ValueError):\n            self.build("12:00", "roughly")\n\n\nif __name__ == "__main__":\n    unittest.main()\n''', encoding="utf-8")
print("Added BaZi birth-time accuracy regression tests.")


# Preserve compatibility with callers that assemble a report from a chart
# fixture without the optional local_birth_time metadata.
patch_source_file("engine/bazi_report.py", [
    (
        """from datetime import datetime""",
        """from datetime import datetime
from zoneinfo import ZoneInfo""",
        "import ZoneInfo for chart fixtures without local time metadata",
    ),
    (
        """    local_birth = datetime.fromisoformat(chart["local_birth_time"])""",
        """    local_birth = (datetime.fromisoformat(chart["local_birth_time"])
                   if chart.get("local_birth_time")
                   else birth_instant.astimezone(ZoneInfo(timezone_name)))""",
        "fallback to report timezone for charts without local_birth_time",
    ),
])


# Unknown is the safe default: never silently label an unreviewed birth time exact.
patch_source_file("index.html", [
    (
        """<label for="timeAccuracy">Birth-time accuracy</label><select id="timeAccuracy" name="timeAccuracy"><option value="exact">Exact</option><option value="approx15">Approximate (±15–30 min)</option><option value="approx2">Estimated (±1–2 hours)</option><option value="unknown">Unknown</option></select>""",
        """<label for="timeAccuracy">Birth-time accuracy</label><select id="timeAccuracy" name="timeAccuracy"><option value="unknown">Unknown</option><option value="exact">Exact</option><option value="approx15">Approximate (±15–30 min)</option><option value="approx2">Estimated (±1–2 hours)</option></select>""",
        "make unknown the safe default birth-time accuracy selection",
    ),
])
accuracy_ui_test = root / "tests" / "test_bazi_time_accuracy_ui.py"
accuracy_ui_test.write_text('''"""The UI must not silently assume an exact birth time."""\nfrom pathlib import Path\nimport unittest\n\n\nclass BirthTimeAccuracyUiTests(unittest.TestCase):\n    def test_unknown_is_the_default_accuracy_option(self):\n        html = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")\n        start = html.index('<select id="timeAccuracy"')\n        end = html.index("</select>", start)\n        options = html[start:end]\n        self.assertLess(options.index('value="unknown"'), options.index('value="exact"'))\n\n\nif __name__ == "__main__":\n    unittest.main()\n''', encoding="utf-8")
print("Set unknown as the default birth-time accuracy and added a UI regression test.")


# Backend groundwork for a loss-safe migration from legacy browser localStorage
# to one authoritative local SQLite store. This does not switch the UI yet.
patch_source_file("engine/storage.py", [
    (
        """from datetime import datetime, timezone""",
        """from datetime import date, datetime, timezone""",
        "import date validation for legacy browser journal entries",
    ),
    (
        """            CREATE TABLE IF NOT EXISTS journal (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                entry_type TEXT NOT NULL,
                payload TEXT NOT NULL
            );
            """,
        """            CREATE TABLE IF NOT EXISTS journal (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                entry_type TEXT NOT NULL,
                payload TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS migrations (
                migration_key TEXT PRIMARY KEY,
                completed_at TEXT NOT NULL,
                profile_imported INTEGER NOT NULL,
                journal_imported INTEGER NOT NULL
            );
            """,
        "add idempotent local browser-data migration marker table",
    ),
    (
        """    def export_json(self) -> dict:""",
        """    def clear_profile(self) -> bool:
        with self._db() as db:
            cur = db.execute("DELETE FROM profile WHERE id=1")
            return cur.rowcount > 0

    def delete_journal(self, entry_id: int) -> bool:
        if isinstance(entry_id, bool) or not isinstance(entry_id, int) or entry_id < 1:
            raise ValueError("journal entry ID must be a positive integer")
        with self._db() as db:
            cur = db.execute("DELETE FROM journal WHERE id=?", (entry_id,))
            return cur.rowcount > 0

    def storage_status(self) -> dict:
        with self._db() as db:
            has_profile = db.execute("SELECT 1 FROM profile WHERE id=1").fetchone() is not None
            journal_count = int(db.execute("SELECT COUNT(*) FROM journal").fetchone()[0])
            migration = db.execute(
                "SELECT profile_imported,journal_imported FROM migrations WHERE migration_key=?",
                ("browser-localstorage-v1",),
            ).fetchone()
        return {
            "profile_present": has_profile,
            "journal_count": journal_count,
            "legacy_browser_migration_complete": migration is not None,
        }

    def migrate_browser_data(self, profile, journal) -> dict:
        migration_key = "browser-localstorage-v1"
        if profile is not None and not isinstance(profile, dict):
            raise ValueError("legacy profile must be an object or null")
        profile_json = _json_text(profile, "legacy profile") if profile is not None else None
        if not isinstance(journal, list):
            raise ValueError("legacy journal must be a list")
        if len(journal) > MAX_BACKUP_ENTRIES:
            raise ValueError(f"legacy journal exceeds {MAX_BACKUP_ENTRIES} entries")

        prepared = []
        for index, item in enumerate(journal):
            if not isinstance(item, dict):
                raise ValueError(f"legacy journal item {index} must be an object")
            legacy_id = item.get("id")
            entry_date = item.get("date")
            category = item.get("category")
            note = item.get("note", "")
            created_at = item.get("createdAt")
            if not isinstance(legacy_id, str) or not legacy_id.strip() or len(legacy_id) > 128:
                raise ValueError(f"legacy journal item {index} has an invalid id")
            if not isinstance(entry_date, str):
                raise ValueError(f"legacy journal item {index} has an invalid date")
            try:
                date.fromisoformat(entry_date)
            except ValueError as exc:
                raise ValueError(f"legacy journal item {index} has an invalid date") from exc
            if not isinstance(category, str) or not category.strip() or len(category) > 80:
                raise ValueError(f"legacy journal item {index} has an invalid category")
            if not isinstance(note, str) or len(note) > 10000:
                raise ValueError(f"legacy journal item {index} has an invalid note")
            if created_at is None:
                created_at = datetime.now(timezone.utc).isoformat()
            if not isinstance(created_at, str):
                raise ValueError(f"legacy journal item {index} has an invalid createdAt")
            try:
                parsed = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
            except ValueError as exc:
                raise ValueError(f"legacy journal item {index} has an invalid createdAt") from exc
            if parsed.tzinfo is None or parsed.utcoffset() is None:
                raise ValueError(f"legacy journal item {index} createdAt must include a timezone")
            payload = {
                "legacy_id": legacy_id,
                "date": entry_date,
                "category": category.strip(),
                "note": note,
            }
            prepared.append((created_at, _json_text(payload, f"legacy journal item {index}")))

        stamp = datetime.now(timezone.utc).isoformat()
        with self._db() as db:
            db.execute("BEGIN IMMEDIATE")
            migration = db.execute(
                "SELECT profile_imported,journal_imported FROM migrations WHERE migration_key=?",
                (migration_key,),
            ).fetchone()
            if migration is not None:
                return {
                    "status": "already_migrated",
                    "profile_imported": bool(migration["profile_imported"]),
                    "journal_imported": int(migration["journal_imported"]),
                }
            has_profile = db.execute("SELECT 1 FROM profile WHERE id=1").fetchone() is not None
            journal_count = int(db.execute("SELECT COUNT(*) FROM journal").fetchone()[0])
            if has_profile or journal_count:
                raise StorageConflictError(
                    "SQLite already contains profile or journal data; automatic legacy migration stopped without changing either store"
                )
            if profile_json is not None:
                db.execute(
                    "INSERT INTO profile(id,payload,updated_at) VALUES(1,?,?)",
                    (profile_json, stamp),
                )
            # Browser localStorage appends entries oldest-first; SQLite lists
            # newest-first by descending row ID, so preserve the original order.
            for created_at, payload_json in prepared:
                db.execute(
                    "INSERT INTO journal(created_at,entry_type,payload) VALUES(?,?,?)",
                    (created_at, "reflection", payload_json),
                )
            db.execute(
                "INSERT INTO migrations(migration_key,completed_at,profile_imported,journal_imported) VALUES(?,?,?,?)",
                (migration_key, stamp, int(profile_json is not None), len(prepared)),
            )
        return {
            "status": "migrated",
            "profile_imported": profile_json is not None,
            "journal_imported": len(prepared),
        }

    def export_json(self) -> dict:""",
        "add safe migration, status, profile clear and journal delete methods",
    ),
])


patch_source_file("engine/storage.py", [
    (
        """class LocalStore:""",
        """class StorageConflictError(RuntimeError):
    pass


class LocalStore:""",
        "define explicit non-destructive migration conflict",
    ),
])

patch_source_file("engine/local_api.py", [
    (
        """from engine.storage import LocalStore""",
        """from engine.storage import LocalStore, StorageConflictError""",
        "import local storage migration conflict type",
    ),
    (
        """limit = MAX_BACKUP_BODY if urlparse(self.path).path == '/api/restore' else MAX_BODY""",
        """limit = MAX_BACKUP_BODY if urlparse(self.path).path in {'/api/restore', '/api/migrate-browser-data'} else MAX_BODY""",
        "allow bounded legacy migration payload size",
    ),
    (
        """self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')""",
        """self.send_header('Access-Control-Allow-Methods', 'GET, POST, DELETE, OPTIONS')""",
        "allow same-origin local profile and journal deletion",
    ),
    (
        """        if path == '/api/profile': return self._send(200,{'profile':self.store.load_profile()})""",
        """        if path == '/api/storage/status': return self._send(200,self.store.storage_status())
        if path == '/api/profile': return self._send(200,{'profile':self.store.load_profile()})""",
        "expose local storage and migration status",
    ),
    (
        """            if path == '/api/profile':
                if not isinstance(data.get('profile'),dict): raise ValueError('profile object required')""",
        """            if path == '/api/migrate-browser-data':
                result = self.store.migrate_browser_data(data.get('profile'), data.get('journal', []))
                return self._send(200, result)
            if path == '/api/profile':
                if not isinstance(data.get('profile'),dict): raise ValueError('profile object required')""",
        "expose transactional one-time browser data migration endpoint",
    ),
    (
        """        except (ValueError,KeyError,TypeError,json.JSONDecodeError) as exc:
            return self._send(400,{'error':str(exc)})

def serve""",
        """        except StorageConflictError as exc:
            return self._send(409, {'error': str(exc), 'code': 'STORAGE_CONFLICT'})
        except (ValueError,KeyError,TypeError,json.JSONDecodeError) as exc:
            return self._send(400,{'error':str(exc)})

    def do_DELETE(self):
        if not self._request_is_local():
            return self._send(403, {'error': 'Local requests only'})
        path = urlparse(self.path).path
        if path == '/api/profile':
            deleted = self.store.clear_profile()
            return self._send(200, {'deleted': deleted})
        prefix = '/api/journal/'
        if path.startswith(prefix):
            raw_id = path[len(prefix):]
            if not raw_id.isdigit():
                return self._send(404, {'error': 'Not found'})
            deleted = self.store.delete_journal(int(raw_id))
            return self._send(200, {'deleted': deleted})
        return self._send(404, {'error': 'Not found'})

def serve""",
        "add loopback-only DELETE routes and conflict response",
    ),
])

patch_source_file("tests/test_local_api.py", [
    (
        """    def req(self,path,body=None):
        data=None if body is None else json.dumps(body).encode()
        req=urllib.request.Request(self.base+path,data=data,headers={'Content-Type':'application/json'})
        with urllib.request.urlopen(req) as r: return json.loads(r.read())""",
        """    def req(self,path,body=None):
        data=None if body is None else json.dumps(body).encode()
        req=urllib.request.Request(self.base+path,data=data,headers={'Content-Type':'application/json'})
        with urllib.request.urlopen(req) as r: return json.loads(r.read())
    def delete(self,path):
        req=urllib.request.Request(self.base+path,method='DELETE')
        with urllib.request.urlopen(req) as r: return json.loads(r.read())""",
        "add DELETE helper to local API tests",
    ),
    (
        """'GET, POST, OPTIONS'""",
        """'GET, POST, DELETE, OPTIONS'""",
        "expect explicit local DELETE preflight permission",
    ),
    (
        """if __name__=='__main__': unittest.main()""",
        """    def test_storage_status_and_legacy_migration_are_idempotent(self):
        initial = self.req('/api/storage/status')
        self.assertFalse(initial['profile_present'])
        self.assertEqual(initial['journal_count'], 0)
        legacy = {
            'profile': {'displayName': 'Legacy', 'birthDate': '1990-01-01', 'birthTime': '12:30', 'timeAccuracy': 'exact', 'gender': 'male'},
            'journal': [
                {'id': 'old-2', 'date': '2026-12-21', 'category': 'wealth', 'note': 'second', 'createdAt': '2026-12-21T10:00:00+08:00'},
                {'id': 'old-1', 'date': '2026-12-20', 'category': 'career', 'note': 'first', 'createdAt': '2026-12-20T10:00:00+08:00'},
            ],
        }
        migrated = self.req('/api/migrate-browser-data', legacy)
        self.assertEqual(migrated['status'], 'migrated')
        self.assertTrue(migrated['profile_imported'])
        self.assertEqual(migrated['journal_imported'], 2)
        self.assertEqual(self.req('/api/profile')['profile']['displayName'], 'Legacy')
        entries = self.req('/api/journal')['entries']
        self.assertEqual([x['payload']['legacy_id'] for x in entries], ['old-2', 'old-1'])
        again = self.req('/api/migrate-browser-data', legacy)
        self.assertEqual(again['status'], 'already_migrated')
        self.assertEqual(len(self.req('/api/journal')['entries']), 2)
        self.assertTrue(self.req('/api/storage/status')['legacy_browser_migration_complete'])

    def test_legacy_migration_conflict_does_not_overwrite_existing_data(self):
        self.req('/api/profile', {'profile': {'displayName': 'Existing', 'birthDate': '1990-01-01'}})
        body = {'profile': {'displayName': 'Legacy', 'birthDate': '1990-01-01'}, 'journal': []}
        request = urllib.request.Request(self.base + '/api/migrate-browser-data', data=json.dumps(body).encode(), headers={'Content-Type':'application/json'})
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(request)
        self.assertEqual(ctx.exception.code, 409)
        self.assertEqual(self.req('/api/profile')['profile']['displayName'], 'Existing')

    def test_legacy_migration_rejects_invalid_dates_without_writing(self):
        body = {'profile': {'displayName': 'Legacy', 'birthDate': '1990-01-01'}, 'journal': [{'id':'x','date':'bad','category':'career','note':'n','createdAt':'2026-12-20T10:00:00+08:00'}]}
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.req('/api/migrate-browser-data', body)
        self.assertEqual(ctx.exception.code, 400)
        self.assertIsNone(self.req('/api/profile')['profile'])
        self.assertEqual(self.req('/api/journal')['entries'], [])

    def test_delete_profile_and_journal_routes(self):
        self.req('/api/profile', {'profile': {'displayName': 'Delete me', 'birthDate': '1990-01-01'}})
        entry_id = self.req('/api/journal', {'entry_type': 'note', 'payload': {'text': 'Delete me'}})['id']
        self.assertTrue(self.delete('/api/journal/' + str(entry_id))['deleted'])
        self.assertEqual(self.req('/api/journal')['entries'], [])
        self.assertTrue(self.delete('/api/profile')['deleted'])
        self.assertIsNone(self.req('/api/profile')['profile'])

if __name__=='__main__': unittest.main()""",
        "add local migration/status/conflict/delete API integration tests",
    ),
])


# The store is attached to the request-handler class, not the HTTPServer object.
patch_source_file("engine/local_api.py", [
    (
        """self.server.store""",
        """self.store""",
        "use the configured request-handler store for migration and delete routes",
    ),
])


# Tighten the migration adapter to match the browser's version-1 backup
# contract: strict profile fields, canonical dates, unique IDs and timestamps.
patch_source_file("engine/storage.py", [
    (
        """import json
import sqlite3""",
        """import json
import re
import sqlite3""",
        "use strict regex validation for legacy time and date fields",
    ),
    (
        """        if profile is not None and not isinstance(profile, dict):
            raise ValueError("legacy profile must be an object or null")
        profile_json = _json_text(profile, "legacy profile") if profile is not None else None
        if not isinstance(journal, list):""",
        """        if profile is not None:
            if not isinstance(profile, dict):
                raise ValueError("legacy profile must be an object or null")
            allowed_profile = {"displayName", "birthDate", "birthTime", "timeAccuracy", "birthPlace", "residence", "gender"}
            for key, value in profile.items():
                if key not in allowed_profile or not isinstance(value, str) or len(value) > 300:
                    raise ValueError("legacy profile contains an unsupported or invalid field")
            birth_date = profile.get("birthDate")
            if not isinstance(birth_date, str):
                raise ValueError("legacy profile birthDate is required")
            try:
                if date.fromisoformat(birth_date).isoformat() != birth_date:
                    raise ValueError("legacy profile birthDate must use YYYY-MM-DD")
            except ValueError as exc:
                raise ValueError("legacy profile birthDate is invalid") from exc
            birth_time = profile.get("birthTime", "")
            if birth_time and not re.fullmatch(r"(?:[01]\\d|2[0-3]):[0-5]\\d", birth_time):
                raise ValueError("legacy profile birthTime is invalid")
            accuracy = profile.get("timeAccuracy", "")
            if accuracy and accuracy not in {"exact", "approx15", "approx2", "unknown"}:
                raise ValueError("legacy profile timeAccuracy is invalid")
            gender = profile.get("gender", "")
            if gender and gender not in {"unspecified", "male", "female"}:
                raise ValueError("legacy profile gender is invalid")
        profile_json = _json_text(profile, "legacy profile") if profile is not None else None
        if not isinstance(journal, list):""",
        "validate the full legacy profile schema before migration",
    ),
    (
        """        prepared = []
        for index, item in enumerate(journal):""",
        """        prepared = []
        seen_legacy_ids = set()
        for index, item in enumerate(journal):""",
        "track legacy journal IDs to reject duplicates",
    ),
    (
        """            category = item.get("category")
            note = item.get("note", "")
            created_at = item.get("createdAt")""",
        """            category = item.get("category") or "General"
            note = item.get("note")
            created_at = item.get("createdAt")""",
        "apply browser backup defaults while requiring the note and timestamp",
    ),
    (
        """            if not isinstance(legacy_id, str) or not legacy_id.strip() or len(legacy_id) > 128:
                raise ValueError(f"legacy journal item {index} has an invalid id")
            if not isinstance(entry_date, str):
                raise ValueError(f"legacy journal item {index} has an invalid date")
            try:
                date.fromisoformat(entry_date)
            except ValueError as exc:
                raise ValueError(f"legacy journal item {index} has an invalid date") from exc
            if not isinstance(category, str) or not category.strip() or len(category) > 80:
                raise ValueError(f"legacy journal item {index} has an invalid category")
            if not isinstance(note, str) or len(note) > 10000:
                raise ValueError(f"legacy journal item {index} has an invalid note")
            if created_at is None:
                created_at = datetime.now(timezone.utc).isoformat()
            if not isinstance(created_at, str):""",
        """            if not isinstance(legacy_id, str) or not legacy_id.strip() or len(legacy_id) > 128 or legacy_id in seen_legacy_ids:
                raise ValueError(f"legacy journal item {index} has a missing, invalid or duplicate id")
            seen_legacy_ids.add(legacy_id)
            if not isinstance(entry_date, str):
                raise ValueError(f"legacy journal item {index} has an invalid date")
            try:
                if date.fromisoformat(entry_date).isoformat() != entry_date:
                    raise ValueError("non-canonical date")
            except ValueError as exc:
                raise ValueError(f"legacy journal item {index} has an invalid date") from exc
            if not isinstance(category, str) or not category.strip() or len(category) > 80:
                raise ValueError(f"legacy journal item {index} has an invalid category")
            if not isinstance(note, str) or not note.strip() or len(note) > 2000:
                raise ValueError(f"legacy journal item {index} has an invalid note")
            if not isinstance(created_at, str):""",
        "validate unique IDs, canonical dates, categories, note bounds and required timestamps",
    ),
])


# Add migration regression methods to the existing API test class rather than
# subclassing it (which would execute every inherited test twice).
local_api_tests = root / "tests" / "test_local_api.py"
local_api_test_source = local_api_tests.read_text(encoding="utf-8")
if "def test_storage_status_and_legacy_migration_are_idempotent" not in local_api_test_source:
    migration_tests = """
    def test_storage_status_and_legacy_migration_are_idempotent(self):
        initial = self.req('/api/storage/status')
        self.assertFalse(initial['profile_present'])
        self.assertEqual(initial['journal_count'], 0)
        legacy = {
            'profile': {'displayName': 'Legacy', 'birthDate': '1990-01-01',
                        'birthTime': '12:30', 'timeAccuracy': 'exact', 'gender': 'male'},
            'journal': [
                {'id': 'old-1', 'date': '2026-12-20', 'category': 'career', 'note': 'first', 'createdAt': '2026-12-20T10:00:00+08:00'},
                {'id': 'old-2', 'date': '2026-12-21', 'category': 'wealth', 'note': 'second', 'createdAt': '2026-12-21T10:00:00+08:00'},
            ],
        }
        migrated = self.req('/api/migrate-browser-data', legacy)
        self.assertEqual(migrated['status'], 'migrated')
        self.assertTrue(migrated['profile_imported'])
        self.assertEqual(migrated['journal_imported'], 2)
        self.assertEqual(self.req('/api/profile')['profile']['displayName'], 'Legacy')
        entries = self.req('/api/journal')['entries']
        self.assertEqual([x['payload']['legacy_id'] for x in entries], ['old-2', 'old-1'])
        again = self.req('/api/migrate-browser-data', legacy)
        self.assertEqual(again['status'], 'already_migrated')
        self.assertEqual(len(self.req('/api/journal')['entries']), 2)
        self.assertTrue(self.req('/api/storage/status')['legacy_browser_migration_complete'])

    def test_legacy_migration_conflict_does_not_overwrite_existing_data(self):
        self.req('/api/profile', {'profile': {'displayName': 'Existing', 'birthDate': '1990-01-01'}})
        body = {'profile': {'displayName': 'Legacy', 'birthDate': '1990-01-01'}, 'journal': []}
        request = urllib.request.Request(self.base + '/api/migrate-browser-data',
            data=json.dumps(body).encode(), headers={'Content-Type':'application/json'})
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(request)
        self.assertEqual(ctx.exception.code, 409)
        self.assertEqual(self.req('/api/profile')['profile']['displayName'], 'Existing')

    def test_legacy_migration_rejects_invalid_dates_without_writing(self):
        body = {'profile': {'displayName': 'Legacy', 'birthDate': '1990-01-01'},
            'journal': [{'id':'x','date':'bad','category':'career','note':'n',
                         'createdAt':'2026-12-20T10:00:00+08:00'}]}
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.req('/api/migrate-browser-data', body)
        self.assertEqual(ctx.exception.code, 400)
        self.assertIsNone(self.req('/api/profile')['profile'])
        self.assertEqual(self.req('/api/journal')['entries'], [])

    def test_legacy_migration_rejects_duplicate_ids_without_writing(self):
        body = {'profile': {'birthDate': '1990-01-01'}, 'journal': [
            {'id':'dup','date':'2026-12-20','category':'career','note':'one','createdAt':'2026-12-20T10:00:00+08:00'},
            {'id':'dup','date':'2026-12-21','category':'career','note':'two','createdAt':'2026-12-21T10:00:00+08:00'}]}
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.req('/api/migrate-browser-data', body)
        self.assertEqual(ctx.exception.code, 400)
        self.assertIsNone(self.req('/api/profile')['profile'])
        self.assertEqual(self.req('/api/journal')['entries'], [])

    def test_legacy_migration_rejects_unsupported_profile_fields(self):
        body = {'profile': {'birthDate':'1990-01-01','unexpected':'value'}, 'journal': []}
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.req('/api/migrate-browser-data', body)
        self.assertEqual(ctx.exception.code, 400)

    def test_legacy_migration_rejects_timezone_naive_timestamps(self):
        body = {'profile': None, 'journal': [
            {'id':'naive','date':'2026-12-20','category':'career','note':'entry','createdAt':'2026-12-20T10:00:00'}]}
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.req('/api/migrate-browser-data', body)
        self.assertEqual(ctx.exception.code, 400)
        self.assertEqual(self.req('/api/journal')['entries'], [])

    def test_delete_profile_and_journal_routes(self):
        self.req('/api/profile', {'profile': {'displayName': 'Delete me', 'birthDate': '1990-01-01'}})
        entry_id = self.req('/api/journal', {'entry_type': 'note', 'payload': {'text': 'Delete me'}})['id']
        self.assertTrue(self.delete('/api/journal/' + str(entry_id))['deleted'])
        self.assertEqual(self.req('/api/journal')['entries'], [])
        self.assertTrue(self.delete('/api/profile')['deleted'])
        self.assertIsNone(self.req('/api/profile')['profile'])
"""
    marker = "if __name__=='__main__':"
    if marker not in local_api_test_source:
        marker = 'if __name__ == "__main__":'
    if marker not in local_api_test_source:
        raise SystemExit("Local API test module footer not found.")
    local_api_test_source = local_api_test_source.replace(marker, migration_tests + "\n" + marker, 1)
    local_api_tests.write_text(local_api_test_source, encoding="utf-8")
