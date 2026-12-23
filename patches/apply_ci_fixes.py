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
