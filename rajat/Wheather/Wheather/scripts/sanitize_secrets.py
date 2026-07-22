import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXCLUDE_DIRS = {'venv', '.git'}
TARGET_EXTS = {'.ipynb', '.py', '.md', '.tf', '.txt'}

REPLACEMENTS = {
    'REDACTED_OPENWEATHER_API_KEY': 'REDACTED_OPENWEATHER_API_KEY',
    'REDACTED_EMAIL': 'REDACTED_EMAIL',
    'recipient@example.com': 'recipient@example.com',
    'REDACTED_EMAIL_PASSWORD': 'REDACTED_EMAIL_PASSWORD'
}

changed_files = []

for path in ROOT.rglob('*'):
    if any(p in path.parts for p in EXCLUDE_DIRS):
        continue
    if path.suffix.lower() not in TARGET_EXTS:
        continue
    try:
        text = path.read_text(encoding='utf-8')
    except Exception:
        continue
    new_text = text
    for old, new in REPLACEMENTS.items():
        if old in new_text:
            new_text = new_text.replace(old, new)
    if new_text != text:
        path.write_text(new_text, encoding='utf-8')
        changed_files.append(str(path.relative_to(ROOT)))

print('Sanitization complete. Files changed:')
for f in changed_files:
    print('- ' + f)
