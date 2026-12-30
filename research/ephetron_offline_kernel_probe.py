"""Create a compact, offline DE440s kernel for the BaZi solar-term prototype."""
from __future__ import annotations

import hashlib
from pathlib import Path

import ephetron
from ephetron.kernels import subset

HERE = Path(__file__).resolve().parent
source = ephetron.download()
output = HERE / "de440s-sun-1900-2100.bsp"
subset(
    source,
    output,
    bodies=["sun"],
    start=ephetron.Time.from_calendar(1899, 1, 1, scale="tdb"),
    end=ephetron.Time.from_calendar(2101, 1, 1, scale="tdb"),
)
digest = hashlib.sha256(output.read_bytes()).hexdigest()
print(f"Offline Sun-only kernel: {output}")
print(f"Size bytes: {output.stat().st_size}")
print(f"SHA-256: {digest}")

# Opening an explicit local path must not invoke the downloader.
def forbidden_download(*args, **kwargs):
    raise AssertionError("Offline explicit-path mode attempted a network download")

ephetron.download = forbidden_download
eph = ephetron.Ephemeris(output)
t = eph.time_scales.utc(2026, 2, 4, 4, 2)
sun = eph.position("sun", t)
print(f"Offline test longitude (degrees): {sun.longitude * 180.0 / 3.141592653589793:.9f}")
