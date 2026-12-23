from pathlib import Path

root = Path("my-luck-forecast-v0.8.2")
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
