#!/usr/bin/env python3
"""Work out which project is active and show it in the profile hero.

Projects come from projects.json. The hero holds only a name, a subtitle and a
status word, so it changes (and is committed) when the project changes, not on
every commit.
"""
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo

USERNAME = "BlaZe08-Dev"
API = "https://api.github.com"
IST = ZoneInfo("Asia/Kolkata")
DAILY_THRESHOLD = 10  # commits in one India-local day that switch the project at once

HERO = Path("assets/profile-hero.svg")
STATE = Path(".automation-state/current-project-state.json")


def fetch_commits(repo, since, token):
    """Yield the user's commits in one repository since a moment, newest first."""
    for page in range(1, 11):
        query = urllib.parse.urlencode(
            {"author": USERNAME, "since": since, "per_page": 100, "page": page})
        request = urllib.request.Request(f"{API}/repos/{repo}/commits?{query}", headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "User-Agent": "BlaZe08-Dev-current-project",
        })
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                commits = json.load(response)
        except urllib.error.HTTPError as error:
            if error.code in (404, 409):  # renamed, made private, or empty
                print(f"Skipping {repo} ({error.code})")
                return
            raise
        yield from commits
        if len(commits) < 100:
            return


def count_activity(commits, now):
    """Count non-merge commits today and in the last seven days, India time."""
    today = week = 0
    for item in commits:
        if len(item.get("parents") or []) > 1:
            continue
        when = datetime.fromisoformat(
            item["commit"]["author"]["date"].replace("Z", "+00:00")).astimezone(IST)
        if now - timedelta(days=7) <= when <= now:
            week += 1
            today += when.date() == now.date()
    return {"today": today, "week": week}


def choose_project(activity, pinned, previous, default):
    """Return (project, status). A project is always chosen, so the hero is never empty."""
    if pinned in activity:
        return pinned, "PINNED"
    busiest = max(activity, key=lambda name: (activity[name]["today"], activity[name]["week"]))
    if activity[busiest]["today"] >= DAILY_THRESHOLD:
        return busiest, "ACTIVE THIS WEEK"
    if activity.get(previous, {}).get("week"):
        return previous, "ACTIVE THIS WEEK"
    busiest = max(activity, key=lambda name: activity[name]["week"])
    if activity[busiest]["week"]:
        return busiest, "ACTIVE THIS WEEK"
    return (previous if previous in activity else default), "LATEST PROJECT"


def update_hero(svg, name, subtitle, status):
    for element, value in (("project-name", name.upper()), ("project-subtitle", subtitle),
                           ("project-status", status)):
        svg, count = re.subn(rf'(<text id="{element}"[^>]*>)[^<]*(</text>)',
                             lambda m: m[1] + escape(value, quote=False) + m[2], svg)
        if count != 1:
            raise SystemExit(f"Expected one #{element} in {HERO}, found {count}")
    return svg


def main():
    token = os.environ["GITHUB_TOKEN"]
    config = json.loads(Path("projects.json").read_text(encoding="utf-8"))
    projects = {item["name"]: item for item in config["projects"]}
    default = next(name for name, item in projects.items() if item["repo"] == config["featured"])

    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    choice = os.environ.get("PROJECT_OVERRIDE", "").strip()
    if choice == "auto":
        state["manual_override"] = None
    elif choice in projects:
        state["manual_override"] = choice
    elif choice:
        raise SystemExit(f"{choice!r} is not in projects.json")

    now = datetime.now(IST)
    since = (now - timedelta(days=8)).isoformat(timespec="seconds")
    activity = {}
    for name, item in projects.items():
        activity[name] = count_activity(fetch_commits(item["repo"], since, token), now)
        print(f"{name}: {activity[name]['today']} today, {activity[name]['week']} in 7 days")

    current, status = choose_project(
        activity, state.get("manual_override"), state.get("current_project"), default)
    state["current_project"] = current
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2) + "\n")

    svg = HERO.read_text(encoding="utf-8")
    HERO.write_text(update_hero(svg, current, projects[current]["subtitle"], status), encoding="utf-8")
    print(f"Hero shows {current} ({status})")


if __name__ == "__main__":
    main()
