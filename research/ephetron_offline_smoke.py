"""Minimal PyInstaller entry point for an offline Ephetron kernel smoke test."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import ephetron

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")

base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
kernel = base / "de440s-sun-1900-2100.bsp"
if not kernel.is_file():
    raise SystemExit(f"Bundled kernel missing: {kernel}")

def forbidden_download(*args, **kwargs):
    raise AssertionError("Offline frozen executable attempted a network download")

ephetron.download = forbidden_download
eph = ephetron.Ephemeris(kernel)
t = eph.time_scales.utc(2026, 2, 4, 4, 2)
longitude = math.degrees(eph.position("sun", t).longitude) % 360.0
if not 300.0 < longitude < 330.0:
    raise SystemExit(f"Unexpected solar longitude: {longitude}")
print(f"OFFLINE_EPHEMERON_OK longitude={longitude:.9f}")
