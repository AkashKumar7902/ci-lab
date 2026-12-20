"""Write the countdown page to site/index.html."""

from datetime import datetime, timezone
from pathlib import Path

from countdown import message

now = datetime.now(timezone.utc)
page = f"""<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GSoC 2027 countdown</title>
<h1>{message(now)}</h1>
<p>Built {now:%d %B %Y, %H:%M} UTC.</p>
"""

Path("site").mkdir(exist_ok=True)
Path("site/index.html").write_text(page, encoding="utf-8")
