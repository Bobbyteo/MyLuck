"""BaZi effective-date helper for MyLuck's fixed continuous Zi-hour rule.

Civil almanac date must be stored separately by callers. This helper only
returns the effective BaZi date used for BaZi day/hour selector keys.
"""
from datetime import date, datetime, time, timedelta

def effective_bazi_date(civil_datetime: datetime) -> date:
    """BaZi day changes at 23:00; Zi hour is one continuous 23:00–01:00 period."""
    if civil_datetime.time() >= time(23, 0):
        return civil_datetime.date() + timedelta(days=1)
    return civil_datetime.date()

def tongshu_selector_date(civil_datetime: datetime) -> date:
    """Approved Option A: Volume 9 day-stem/day-branch selectors key on BaZi date."""
    return effective_bazi_date(civil_datetime)
