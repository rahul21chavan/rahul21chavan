"""Append the profile view counter's total to a daily log.

Usage: log_profile_views.py LOG_DIR [--check]

The counter only counts requests that come through GitHub's image proxy, so
reading it here does not add a view.
"""

import csv
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

COUNTER_URL = "https://komarev.com/ghpvc/?username=rahul21chavan"
IST = timezone(timedelta(hours=5, minutes=30))
FIELDS = ["date", "views", "total"]


def parse_total(svg):
    numbers = re.findall(r"<text[^>]*>\s*(\d[\d,]*)\s*</text>", svg)
    if not numbers:
        raise ValueError(f"No view count in the counter's reply: {svg[:300]!r}")
    return int(numbers[-1].replace(",", ""))


def fetch_total():
    request = urllib.request.Request(COUNTER_URL, headers={"User-Agent": "profile-views-log"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return parse_total(response.read().decode("utf-8"))


def day_for(now):
    """The day a reading belongs to: one taken before noon IST closes the day before."""
    return (now.astimezone(IST) - timedelta(hours=12)).date().isoformat()


def update(rows, day, total):
    """Add the views since the last reading to the given day."""
    if not rows:
        return [{"date": day, "views": 0, "total": total}]
    new_views = total - int(rows[-1]["total"])
    if new_views < 0:  # the counter was reset
        new_views = total
    if rows[-1]["date"] == day:
        last = {"date": day, "views": int(rows[-1]["views"]) + new_views, "total": total}
        return rows[:-1] + [last]
    return rows + [{"date": day, "views": new_views, "total": total}]


def render(rows):
    lines = [
        "# Daily profile views",
        "",
        "Views of [my GitHub profile](https://github.com/rahul21chavan) per day, India time.",
        "Views are page loads, not unique people. The first row is the day counting began.",
        "If a daily reading is missed, its views are added to the next row.",
        "",
        "| Date | Views that day | Total |",
        "|---|---:|---:|",
    ]
    lines += [f"| {r['date']} | {r['views']} | {r['total']} |" for r in reversed(rows)]
    return "\n".join(lines) + "\n"


def main():
    total = fetch_total()
    print(f"Counter total: {total}")
    if "--check" in sys.argv:
        return
    log_dir = Path(sys.argv[1])
    log_file = log_dir / "views.csv"
    rows = []
    if log_file.exists():
        with log_file.open(newline="") as f:
            rows = list(csv.DictReader(f))
    rows = update(rows, day_for(datetime.now(timezone.utc)), total)
    with log_file.open("w", newline="") as f:
        writer = csv.DictWriter(f, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    (log_dir / "README.md").write_text(render(rows))


if __name__ == "__main__":
    main()
