#!/usr/bin/env python3
"""Refresh the profile SVG using GitHub's authenticated contribution data."""
import json, os, re, urllib.error, urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "BlaZe08-Dev"
SVG_PATH = Path("assets/commit-telemetry.svg")
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
if not TOKEN:
    raise SystemExit("GITHUB_TOKEN is required; refusing to publish a stale or guessed count.")

now = datetime.now(timezone.utc)
query = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
    }
  }
}
"""

def graphql(from_iso, to_iso):
    payload = json.dumps({"query": query, "variables": {"login": USERNAME, "from": from_iso, "to": to_iso}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=payload, headers={
        "Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json",
        "Accept": "application/vnd.github+json", "User-Agent": "BlaZe08-Dev-telemetry"
    }, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.load(response)
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"GitHub GraphQL failed ({exc.code}): {exc.read().decode('utf-8','replace')}") from exc
    if data.get("errors"):
        raise SystemExit("GraphQL errors: " + json.dumps(data["errors"]))
    user = data.get("data", {}).get("user")
    if not user:
        raise SystemExit(f"GitHub user {USERNAME!r} not returned.")
    return int(user["contributionsCollection"]["totalCommitContributions"])

total = 0
for year in range(2008, now.year + 1):
    start = f"{year}-01-01T00:00:00Z"
    end = f"{year}-12-31T23:59:59Z"
    if year == now.year:
        end = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    value = graphql(start, end)
    total += value
    print(f"{year}: {value} commit contributions")

svg = SVG_PATH.read_text(encoding="utf-8")
updated, n1 = re.subn(r'(<title id="t">)\d+ all-time GitHub commits(</title>)',
                      rf"\g<1>{total} all-time GitHub commits\g<2>", svg, count=1)
updated, n2 = re.subn(r'(<text x="43" y="181"[^>]*>)[\d,]+(</text>)',
                      rf"\g<1>{total:,}\g<2>", updated, count=1)
if n1 != 1 or n2 != 1:
    raise SystemExit("Expected SVG title/count not found exactly once; refusing to alter artwork.")
if updated == svg:
    print(f"Telemetry already current: {total:,}")
else:
    SVG_PATH.write_text(updated, encoding="utf-8")
    print(f"Updated telemetry to {total:,} GitHub-counted commit contributions.")
