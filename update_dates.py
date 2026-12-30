import re
from datetime import datetime, timezone
from pathlib import Path

now = datetime.now(timezone.utc)

upload = now.strftime("%Y-%m-%dT%H:%M:%SZ")
start = upload
end = now.replace(hour=23, minute=59, second=55, microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ")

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

    updated, start_count = re.subn(
        r'("startDate"\s*:\s*")[^"]+(")',
        lambda m: m.group(1) + start + m.group(2),
        updated
    )

    updated, end_count = re.subn(
        r'("endDate"\s*:\s*")[^"]+(")',
        lambda m: m.group(1) + end + m.group(2),
        updated
    )

    if count or start_count or end_count:
        path.write_text(updated, encoding="utf-8")
        print(f"Updated: {path} -> uploadDate: {upload}, startDate: {start}, endDate: {end}")
    else:
        print(f"Dates not found: {path}")
