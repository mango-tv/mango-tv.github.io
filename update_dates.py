import re
from datetime import datetime, timezone
from pathlib import Path

upload = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

for path in Path(".").rglob("*"):
    if path.suffix.lower() not in (".html", ".htm"):
        continue

    try:
        content = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue

    if not re.search(r'"@type"\s*:\s*"VideoObject"', content):
        continue

    updated, count = re.subn(
        r'("uploadDate"\s*:\s*")[^"]+(")',
        lambda m: m.group(1) + upload + m.group(2),
        content
    )

    if count:
        path.write_text(updated, encoding="utf-8")
        print(f"Updated: {path} -> {upload}")
    else:
        print(f"uploadDate not found: {path}")
