# BaZi Solar-Term Ephemeris Candidate Evaluation — Phase 1

**Status:** Candidate assessment only. No provider is approved for production and no current calculation output changes as a result of this document.

## Executive finding

Ephetron is a promising independent implementation candidate for validating MyLuck's current low-order Meeus-style solar-term provider. It is Apache-2.0 licensed, uses public-domain NASA JPL DE440s data by default, exposes an apparent geocentric Sun position in the true ecliptic/equinox of date, and documents comparisons against JPL Horizons and an independent jplephem + pyerfa computation.

This is not yet an adoption recommendation. The project is relatively new (documentation reports v0.2.0), the Python package requires Python 3.11+, and its default DE440s kernel is approximately 32 MB and downloads on first use. MyLuck's Windows product must work offline, so any integration would need a pinned kernel bundled with the installer or a verified offline loading path. A packaged dependency, kernel provenance, licence notices, wheel availability and PyInstaller compatibility must all be tested.

## Candidate facts to verify

- Project: https://github.com/ephetron/ephetron
- Documentation: https://ephetron.org/docs/
- Current docs are built from Ephetron v0.2.0.
- Licence: Apache-2.0; the docs identify ERFA-derived routines under BSD-3-Clause and JPL planetary data as public domain.
- Default kernel: DE440s, coverage 1849–2150, approximately 32 MB, downloaded and SHA-256 checked on first Python use.
- Python: 3.11 or later; documented dependencies are NumPy and truststore.
- Position API: geocentric apparent position; default frame is true ecliptic/equinox of date. The solar longitude can be solved for the 15-degree crossings used for solar terms.
- Time support: UTC, TAI, TT, TDB and UT1 are represented explicitly; the library documents leap-second and ΔT models.
- Published validation: JPL Horizons comparisons and independent jplephem + pyerfa calculations. This is a project claim to reproduce and inspect, not a substitute for MyLuck's own validation.

## Why it is a candidate, not an automatic replacement

1. It is a separate numerical implementation from MyLuck's Meeus-style provider, useful for independent code-path comparison.
2. It uses the same JPL DE440s reference ephemeris that can be audited against HKO published event times; it is not an independent observational authority by itself.
3. Its time-scale, apparent-place and true-ecliptic conventions must be checked against the exact convention expected for BaZi Jie instants.
4. A default first-run network download is unacceptable for the offline Windows release unless the kernel is bundled and checksum-verified.
5. The minimum Python version, native Rust wheel, PyInstaller bundling, installer size and offline behaviour need to be checked against the actual project build environment.
6. The source, data and notices need a complete software bill of materials and redistribution review before inclusion.

## Proposed evaluation protocol

- Pin an exact Ephetron release and source commit; archive package metadata, wheel hashes, LICENSE, NOTICE and dependency licences.
- Obtain the exact DE440s BSP kernel, record its upstream URL, size and SHA-256, and bundle it only in an isolated experimental build.
- Run a standalone prototype that solves apparent geocentric solar longitude crossings at 15-degree intervals, with explicit time-scale conversion and no silent fallback.
- Compare 2023–2026 all 12 Jie instants against HKO published HKT timestamps and record signed residuals in seconds.
- Expand comparisons over 1900–2100 using a second independent reference where rights and access permit; keep the HKO event tables as separate validation fixtures.
- Test the solar-term transition at before/at/after instants and verify MyLuck's year/month pillar boundary mapping independently of the ephemeris.
- Test leap-second/time-scale conversion, date coverage limits, offline startup, missing/corrupt kernel handling and reproducible output.
- Build and run the frozen Windows executable and installer with the kernel present; verify no first-run network access is required.
- Compare against the current production provider and report residual distributions; do not tune the existing provider to force agreement.

## Acceptance gates

- Exact conventions and model versions documented.
- All HKO reference fixtures pass within a tolerance justified by the source's published precision.
- Independent reviewer reproduces a sample of crossings and verifies the time-scale handling.
- No hidden network dependency; missing kernel fails clearly rather than silently substituting another model.
- Windows packaging, offline operation, installer/uninstaller and licence notices pass.
- The project owner records a licensing and redistribution decision.

Until these gates pass, the current provider remains provisional and the existing conservative near-boundary review guard remains in force. This candidate assessment does not authorise personalised scoring or an accuracy claim.


## 30 December 2026 — Ephetron Windows research spike

Draft PR #33 adds a separate Windows workflow to install Ephetron 0.2.0, download/verify DE440s, solve all 12 2026 Jie crossings and compare signed residuals with HKO's published HKT times:
https://github.com/Bobbyteo/MyLuck/pull/33

The first run successfully installed the Windows CPython 3.11 wheel, NumPy and truststore, but the probe failed before calculation because the runner did not have the IANA timezone database for ZoneInfo("Asia/Hong_Kong"). The probe was corrected to use HKO's fixed UTC+8 offset (HKT has no daylight-saving transitions); new Windows research and full-build runs are in progress. No Ephetron calculation result is available yet and no production dependency is approved.
