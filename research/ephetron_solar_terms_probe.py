"""Research-only Ephetron solar-term comparison against HKO 2026 timestamps.

This does not change the production provider or the Windows application.
The Python package downloads and SHA-256 verifies DE440s on first use.
"""
from __future__ import annotations

import csv
import importlib.util
import math
import sys
from pathlib import Path
from datetime import datetime, timedelta, timezone

import ephetron

# HKO calendar event times are published in fixed Hong Kong Time (UTC+8).
HKT = timezone(timedelta(hours=8), name="HKT")
HKO_2023_JIE = (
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

HKO_2024_JIE = (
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

HKO_2025_JIE = (
    (315.0, datetime(2025, 2, 3, 22, 10, tzinfo=HKT), "立春"),
    (15.0, datetime(2025, 4, 4, 20, 49, tzinfo=HKT), "清明"),
    (135.0, datetime(2025, 8, 7, 13, 52, tzinfo=HKT), "立秋"),
)

HKO_2026_JIE = (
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


def signed_angle_error(longitude_degrees: float, target_degrees: float) -> float:
    return (longitude_degrees - target_degrees + 180.0) % 360.0 - 180.0


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    production_path = Path("my-luck-forecast-v0.8.2/engine/solar_terms.py")
    if not production_path.is_file():
        raise SystemExit(f"Production solar-term provider missing: {production_path}")
    spec = importlib.util.spec_from_file_location("production_solar_terms", production_path)
    production = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = production
    spec.loader.exec_module(production)

    eph = ephetron.Ephemeris()
    scales = eph.time_scales

    def longitude_at(instant: datetime) -> float:
        utc = instant.astimezone(timezone.utc)
        t = scales.utc(
            utc.year, utc.month, utc.day, utc.hour, utc.minute,
            utc.second + utc.microsecond / 1_000_000,
        )
        return math.degrees(eph.position("sun", t).longitude) % 360.0

    print("Ephetron model:", eph.describe())
    print("Target is apparent geocentric solar longitude in true ecliptic/equinox of date.")
    print("HKO times are minute-resolution Hong Kong local times.")
    print("Jie        Ephetron residual_s   Production Meeus residual_s")

    residuals = []
    result_rows = []
    for target, expected_hkt, name in (*HKO_2023_JIE, *HKO_2024_JIE, *HKO_2025_JIE, *HKO_2026_JIE):
        center = expected_hkt.astimezone(timezone.utc)
        lo, hi = center - timedelta(days=2), center + timedelta(days=2)
        flo = signed_angle_error(longitude_at(lo), target)
        fhi = signed_angle_error(longitude_at(hi), target)
        if not (flo < 0 < fhi):
            raise RuntimeError(
                f"Could not bracket {name}: signed longitude errors {flo:.6f}, {fhi:.6f}"
            )

        for _ in range(64):
            mid = lo + (hi - lo) / 2
            fm = signed_angle_error(longitude_at(mid), target)
            if fm < 0:
                lo = mid
            else:
                hi = mid
            if (hi - lo).total_seconds() < 0.05:
                break

        result_utc = lo + (hi - lo) / 2
        residual = (result_utc - center).total_seconds()
        residuals.append((abs(residual), name))
        production_utc = production.solar_term_instant(expected_hkt.year, target)
        production_residual = (production_utc - center).total_seconds()
        result_rows.append((
            name, target, result_utc.isoformat(), expected_hkt.isoformat(),
            round(residual, 2), production_utc.isoformat(), round(production_residual, 2),
        ))
        print(
            f"{name:<4} Ephetron={residual:>+8.2f}s "
            f"Production={production_residual:>+9.2f}s"
        )

    worst_seconds, worst_name = max(residuals)
    result_path = Path(__file__).with_name("ephetron_hko_2023_2026_results.csv")
    with result_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("jie", "longitude_degrees", "ephetron_utc", "hko_published_hkt", "ephetron_residual_seconds", "production_meeus_utc", "production_residual_seconds"))
        writer.writerows(result_rows)
    print(f"Wrote comparison table: {result_path}")
    production_max, production_worst = max((abs(row[6]), row[0]) for row in result_rows)
    print(f"Maximum absolute Ephetron/HKO residual: {worst_seconds:.2f}s ({worst_name})")
    print(f"Maximum absolute production Meeus/HKO residual: {production_max:.2f}s ({production_worst})")
    if worst_seconds > 120:
        raise SystemExit("Ephetron/HKO discrepancy exceeds the 120-second research threshold.")


if __name__ == "__main__":
    main()
