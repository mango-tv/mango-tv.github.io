import re
from datetime import datetime, timezone
from pathlib import Path

# Текущее время UTC в формате Twitch
upload = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

for path in Path(".").rglob("*"):
    if path.suffix.lower() not in (".html", ".htm"):
        continue

    content = path.read_text(encoding="utf-8")

    if '"@type":"VideoObject"' not in content and '"@type": "VideoObject"' not in content:
        continue

    updated, count = re.subn(
        r'("uploadDate"\s*:\s*")[^"]+(")',
        lambda m: m.group(1) + upload + m.group(2),
        content
    )

    if count:
        path.write_text(updated, encoding="utf-8")
        print("Updated:", path, upload)
