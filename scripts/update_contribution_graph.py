#!/usr/bin/env python3
"""Draw the last 30 days of GitHub contributions as assets/contribution-graph.svg.

The commit figure is the all-time total. It is read from the counter that
update_commit_telemetry.py has just refreshed, so the two always agree.
"""
import json
import math
import os
import re
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

USERNAME = "BlaZe08-Dev"
OUTPUT = Path("assets/contribution-graph.svg")
COUNTER = Path("assets/commit-telemetry.svg")
DAYS = 30

QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""

# Plot area inside the 1000x400 picture.
LEFT, RIGHT, TOP, BOTTOM = 64, 968, 142, 344


def fetch(token):
    """Return [(date, contributions)] for the last DAYS days, today included."""
    now = datetime.now(timezone.utc)
    first = now.date() - timedelta(days=DAYS - 1)
    body = json.dumps({"query": QUERY, "variables": {
        "login": USERNAME, "from": f"{first}T00:00:00Z",
        "to": now.strftime("%Y-%m-%dT%H:%M:%SZ")}}).encode()
    request = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": f"Bearer {token}", "Content-Type": "application/json",
        "User-Agent": "BlaZe08-Dev-contribution-graph"})
    with urllib.request.urlopen(request, timeout=30) as response:
        answer = json.load(response)
    if answer.get("errors") or not (answer.get("data") or {}).get("user"):
        raise SystemExit(f"GitHub did not return contributions: {answer.get('errors')}")
    found = answer["data"]["user"]["contributionsCollection"]
    days = sorted(
        (date.fromisoformat(day["date"]), day["contributionCount"])
        for week in found["contributionCalendar"]["weeks"] for day in week["contributionDays"]
        if date.fromisoformat(day["date"]) >= first)
    return days


def total_commits():
    found = re.search(r"<title[^>]*>(\d+) all-time GitHub commits", COUNTER.read_text(encoding="utf-8"))
    if not found:
        raise SystemExit(f"No commit total in {COUNTER}")
    return int(found[1])


def axis_step(peak):
    """Smallest round step that covers the peak in four gridlines."""
    raw = max(peak, 4) / 4
    size = 10 ** math.floor(math.log10(raw))
    return next(int(n * size) for n in (1, 2, 2.5, 5, 10)
                if n * size >= raw and float(n * size).is_integer())


def smooth_path(points):
    """Monotone cubic curve: smooth, but never dips below zero or overshoots a day."""
    slopes = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(points, points[1:])]
    tangents = [slopes[0]]
    for before, after in zip(slopes, slopes[1:]):
        tangents.append(0 if before * after <= 0 else 2 * before * after / (before + after))
    tangents.append(slopes[-1])
    path = f"M{points[0][0]:.1f} {points[0][1]:.1f}"
    for i, (a, b) in enumerate(zip(points, points[1:])):
        third = (b[0] - a[0]) / 3
        path += (f"C{a[0] + third:.1f} {a[1] + tangents[i] * third:.1f} "
                 f"{b[0] - third:.1f} {b[1] - tangents[i + 1] * third:.1f} {b[0]:.1f} {b[1]:.1f}")
    return path


def render(days, commits):
    counts = [count for _, count in days]
    peak = max(counts)
    step = axis_step(peak)
    top_value = step * 4
    points = [(LEFT + i * (RIGHT - LEFT) / (len(days) - 1),
               BOTTOM - count / top_value * (BOTTOM - TOP)) for i, count in enumerate(counts)]
    line = smooth_path(points)
    label = lambda day: f"{day:%b} {day.day}"

    stats = [(f"{commits:,}", "total commits"), (f"{sum(counts):,}", "contributions"),
             (f"{sum(c > 0 for c in counts)}/{len(days)}", "active days"),
             (f"{peak:,}", "best day")]

    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="400" viewBox="0 0 1000 400" role="img" aria-labelledby="t d">
<title id="t">{sum(counts):,} contributions in the last {len(days)} days</title>
<desc id="d">Line graph of daily GitHub contributions from {label(days[0][0])} to {label(days[-1][0])}. The best day had {peak:,}.</desc>
<defs><linearGradient id="fill" x2="0" y2="1"><stop stop-color="#8da697" stop-opacity=".42"/><stop offset="1" stop-color="#8da697" stop-opacity="0"/></linearGradient>
<style>text{{font-family:-apple-system,"Segoe UI",Inter,Arial,sans-serif;fill:#aaa99f;font-size:15px}}.big{{fill:#fafaf9;font-size:34px;font-weight:800;letter-spacing:-1px}}.title{{fill:#fafaf9;font-size:18px;font-weight:700}}
.line{{stroke-dasharray:1;animation:draw 2.4s ease-out both}}.area{{animation:show 1.2s 1.4s ease-out both}}@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}@keyframes show{{from{{opacity:0}}}}@media(prefers-reduced-motion:reduce){{.line,.area{{animation:none}}}}</style></defs>
<rect x="1" y="1" width="998" height="398" rx="17" fill="#10100f" stroke="#4e4d44" stroke-width="2"/>
<text x="32" y="46" class="title">My contributions</text><text x="32" y="70">Last {len(days)} days</text>''']
    for i, (value, name) in enumerate(reversed(stats)):
        x = 968 - i * 148
        out.append(f'<text x="{x}" y="56" class="big" text-anchor="end">{value}</text>'
                   f'<text x="{x}" y="80" text-anchor="end">{name}</text>')
    for i in range(5):
        y = BOTTOM - i * (BOTTOM - TOP) / 4
        out.append(f'<path d="M{LEFT} {y:.1f}H{RIGHT}" stroke="#383731"{"" if i == 0 else " stroke-dasharray=" + chr(34) + "3 6" + chr(34)}/>'
                   f'<text x="{LEFT - 14}" y="{y + 5:.1f}" text-anchor="end">{i * step:,}</text>')
    for i in range(len(days) - 1, -1, -5):
        anchor = "end" if i == len(days) - 1 else "middle"
        out.append(f'<text x="{points[i][0]:.1f}" y="372" text-anchor="{anchor}">{label(days[i][0])}</text>')
    out.append(f'<path class="area" d="{line}V{BOTTOM}H{LEFT}Z" fill="url(#fill)"/>')
    out.append(f'<path class="line" pathLength="1" d="{line}" fill="none" stroke="#8da697" stroke-width="3" stroke-linejoin="round"/>')
    if peak:
        best = counts.index(peak)
        x, y = points[best]
        anchor = "start" if x < 160 else "end" if x > 870 else "middle"
        out += [f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="#fafaf9"/>' for px, py in points]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#eda231"/>'
                   f'<text x="{x:.1f}" y="{y - 14:.1f}" text-anchor="{anchor}" style="fill:#eda231;font-weight:700">'
                   f'{peak:,} on {label(days[best][0])}</text>')
    return "\n".join(out) + "\n</svg>\n"


def main():
    days, commits = fetch(os.environ["GITHUB_TOKEN"]), total_commits()
    OUTPUT.write_text(render(days, commits), encoding="utf-8")
    print(f"{sum(count for _, count in days):,} contributions in {DAYS} days, {commits:,} commits in total")


if __name__ == "__main__":
    main()
