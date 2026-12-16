"""
update_readme.py - refreshes two auto-updated parts of README.md:

  1. "Latest GitHub activity"  (from the public GitHub events API)
  2. "Latest blog posts"       (from the blog's RSS feed)

Each part sits between marker comments in README.md, for example:
  <!--START:activity-->  ...auto content...  <!--END:activity-->

Safety rules this script follows:
  - Uses only Python's standard library (no extra packages).
  - Reads only PUBLIC data. The token is optional and is used only to
    avoid GitHub's low rate limit for anonymous requests.
  - If a source fails, the old content is kept (nothing breaks).

Run locally:   python scripts/update_readme.py
Test offline:  python scripts/update_readme.py --events-file sample.json --rss-file rss.xml
"""
import argparse
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

USER = "satyendraprajapati"
RSS_URL = "https://blog-website-navy-one.vercel.app/rss.xml"
README = Path(__file__).resolve().parent.parent / "README.md"
MAX_ITEMS = 5


def http_get(url, token=None):
    req = urllib.request.Request(url, headers={"User-Agent": f"{USER}-profile-updater"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
        req.add_header("Accept", "application/vnd.github+json")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read()


def ago(iso):
    """'2026-12-16T10:00:00Z' -> '3 days ago' (simple, readable)."""
    dt = datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    days = (datetime.now(timezone.utc) - dt).days
    if days <= 0:
        return "today"
    if days == 1:
        return "yesterday"
    if days < 30:
        return f"{days} days ago"
    return dt.strftime("%d %b %Y")


LABELS = {  # event type -> (emoji, singular, plural)
    "PushEvent": ("⬆️", "push to", "pushes to"),
    "PullRequestEvent": ("🔀", "pull request in", "pull requests in"),
    "IssuesEvent": ("📝", "issue update in", "issue updates in"),
    "ReleaseEvent": ("🏷️", "release in", "releases in"),
    "WatchEvent": ("⭐", "starred", "starred"),
    "ForkEvent": ("🍴", "forked", "forked"),
    "PublicEvent": ("🌍", "made public:", "made public:"),
}


def build_activity(events):
    """Group recent public events by repo + type, newest first.

    GitHub's events API no longer reports commit counts, so we count
    events (pushes) instead of commits - this keeps the numbers honest.
    """
    groups = {}
    for ev in events:
        repo, t = ev["repo"]["name"], ev["type"]
        if repo.lower() == f"{USER}/{USER}".lower():
            continue  # skip the profile repo's own auto-updates
        if t == "CreateEvent" and ev.get("payload", {}).get("ref_type") == "repository":
            t = "CreateRepo"
        elif t not in LABELS:
            continue
        g = groups.setdefault((repo, t), {"count": 0, "latest": ev["created_at"]})
        g["count"] += 1
    lines = []
    for (repo, t), g in list(groups.items())[:MAX_ITEMS]:
        link = f"[{repo.split('/')[-1]}](https://github.com/{repo})"
        if t == "CreateRepo":
            text = f"🆕 Created repository {link}"
        else:
            emoji, one, many = LABELS[t]
            n = g["count"]
            text = f"{emoji} {n} {many} {link}" if t in ("PushEvent", "PullRequestEvent", "IssuesEvent", "ReleaseEvent") and n > 1 \
                else f"{emoji} {one.capitalize() if t in ('WatchEvent', 'ForkEvent', 'PublicEvent') else '1 ' + one} {link}"
        when = ago(g["latest"])
        lines.append(f"- {text} · {'last one ' if g['count'] > 1 else ''}{when}")
    if not lines:
        return "- _No recent public activity._"
    oldest = events[-1]["created_at"][:10] if events else ""
    return "\n".join(lines) + (f"\n\n<sub>Public activity since {oldest}. Updated daily by GitHub Actions.</sub>" if oldest else "")


def build_blog(rss_bytes):
    root = ET.fromstring(rss_bytes)
    items = root.findall("./channel/item")[:MAX_ITEMS]
    lines = []
    for it in items:
        title = (it.findtext("title") or "").strip().replace("[", "(").replace("]", ")")
        link = (it.findtext("link") or "").strip()
        if title and link:
            lines.append(f"- [{title}]({link})")
    if not lines:
        raise ValueError("RSS feed has no items")
    return "\n".join(lines)


def replace_section(text, name, content):
    pattern = re.compile(rf"(<!--START:{name}-->)(.*?)(<!--END:{name}-->)", re.S)
    if not pattern.search(text):
        print(f"! marker '{name}' not found in README - skipped")
        return text
    return pattern.sub(lambda m: f"{m.group(1)}\n{content}\n{m.group(3)}", text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--events-file", help="read events from a local JSON file (testing)")
    ap.add_argument("--rss-file", help="read RSS from a local file (testing)")
    ap.add_argument("--readme", default=str(README))
    args = ap.parse_args()

    readme = Path(args.readme)
    text = original = readme.read_text(encoding="utf-8")
    token = os.environ.get("GITHUB_TOKEN")

    try:
        raw = Path(args.events_file).read_bytes() if args.events_file else \
            http_get(f"https://api.github.com/users/{USER}/events/public?per_page=60", token)
        text = replace_section(text, "activity", build_activity(json.loads(raw)))
        print("✓ activity updated")
    except Exception as e:  # keep old content on any failure
        print(f"! activity not updated: {e}")

    try:
        raw = Path(args.rss_file).read_bytes() if args.rss_file else http_get(RSS_URL)
        text = replace_section(text, "blog", build_blog(raw))
        print("✓ blog posts updated")
    except Exception as e:
        print(f"! blog posts not updated: {e}")

    if text != original:
        readme.write_text(text, encoding="utf-8")
        print("README.md changed")
    else:
        print("README.md unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
