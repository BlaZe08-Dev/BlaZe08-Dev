#!/usr/bin/env python3
"""Detect the user's active GitHub project and update the profile README + hero."""
import base64
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

OWNER = "BlaZe08-Dev"
USERNAME = "BlaZe08-Dev"
IST = ZoneInfo("Asia/Kolkata")
API = "https://api.github.com"
TOKEN = os.environ.get("REPOSITORY_DISCOVERY_TOKEN") or os.environ["GITHUB_TOKEN"]
OVERRIDE_INPUT = os.environ.get("PROJECT_OVERRIDE", "").strip()

PROJECTS = {
    "MiniCloud": {
        "repo": "BlaZe08-Dev/MiniCloud",
        "url": "https://github.com/BlaZe08-Dev/MiniCloud",
        "subtitle": "Distributed job execution · Go · PostgreSQL",
    },
    "Harmoniq": {
        "repo": "BlaZe08-Dev/Harmoniq",
        "url": "https://github.com/BlaZe08-Dev/Harmoniq",
        "subtitle": "Music discovery · Flask · JavaScript",
    },
    "Kavach Pay": {
        "repo": "raunaksahahere/kavachPay",
        "url": "https://github.com/raunaksahahere/kavachPay",
        "subtitle": "Payment risk analysis · Next.js · PostgreSQL",
    },
    "WebThreatDetection": {
        "repo": "raunaksahahere/webThreatDetection",
        "url": "https://github.com/raunaksahahere/webThreatDetection",
        "subtitle": "Evidence-based web threat investigation",
    },
    "RogueSignal": {
        "repo": "raunaksahahere/RogueSignal",
        "url": "https://github.com/raunaksahahere/RogueSignal",
        "subtitle": "Multiplayer social deduction · Game systems",
    },
    "LoopSpill": {
        "repo": "raunaksahahere/LoopSpill",
        "url": "https://github.com/raunaksahahere/LoopSpill",
        "subtitle": "Satellite oil-spill detection · AIS attribution",
    },
    "LoopSatellite": {
        "repo": "raunaksahahere/LoopSatellite",
        "url": "https://github.com/raunaksahahere/LoopSatellite",
        "subtitle": "Wetland monitoring · Earth observation",
    },
}
# JOCKY is intentionally excluded: it is private and belongs to another owner.
# A profile-repository GITHUB_TOKEN cannot read another user's private repository.

DISPLAY_DESCRIPTIONS = {
    "BlaZe08-Dev/flakeprint-frontend": "React 19 + TypeScript frontend for Flakeprint, with a landing page, CI dashboard, project views and an interactive GitHub Actions quickstart.",
}

DISPLAY_NAMES = {
    "BlaZe08-Dev/MiniCloud": "MiniCloud",
    "BlaZe08-Dev/Harmoniq": "Harmoniq",
    "BlaZe08-Dev/MigrationX": "MigrationX",
    "BlaZe08-Dev/Crime-Intel": "CrimeIntel",
    "BlaZe08-Dev/vista": "Vista.js",
    "BlaZe08-Dev/TBA-Business-Auditor": "Business Auditor",
    "BlaZe08-Dev/Smart-AI-expense-Categorizer": "Smart Expense Analyzer",
    "BlaZe08-Dev/cafe-website": "Amara Café",
    "BlaZe08-Dev/salon-demo": "Salon Website Template",
    "BlaZe08-Dev/flakeprint-frontend": "Flakeprint Frontend",
    "raunaksahahere/flakeprint": "Flakeprint",
    "raunaksahahere/kavachPay": "Kavach Pay",
    "raunaksahahere/webThreatDetection": "WebThreatDetection",
    "raunaksahahere/LoopSatellite": "LoopSatellite",
}

def extract_readme_summary(markdown):
    """Extract the first meaningful prose paragraph from a repository README."""
    if not markdown:
        return ""
    paragraphs = []
    current = []
    in_code = False
    for raw in markdown.splitlines():
        line = raw.strip()
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if not line:
            if current:
                paragraphs.append(" ".join(current))
                current = []
            continue
        if line.startswith("#") or line.startswith(">") or line.startswith("|"):
            continue
        if line.startswith("![") or line.startswith("<") or line.startswith("---"):
            continue
        if line.startswith("🔗") or "Live site:" in line or "Live demo:" in line:
            continue
        if re.match(r"^[-*+]\s+\[!\[", line):
            continue
        line = re.sub(r"!\[[^]]*\]\([^)]*\)", "", line)
        line = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", line)
        line = re.sub(r"`([^`]*)`", r"\1", line)
        line = re.sub(r"<[^>]+>", "", line)
        line = re.sub(r"[*_~]", "", line)
        line = re.sub(r"\s+", " ", line).strip(" -•")
        if line:
            current.append(line)
    if current:
        paragraphs.append(" ".join(current))

    summary = next((p for p in paragraphs if len(p) >= 45), "")
    if len(summary) > 200:
        summary = summary[:197].rsplit(" ", 1)[0] + "..."
    return summary

def read_repository_summary(full_name, fallback=""):
    try:
        document = api_get(f"{API}/repos/{full_name}/readme")
        if not isinstance(document, dict):
            return fallback or "README not available yet"
        encoded = document.get("content", "")
        if encoded:
            markdown = base64.b64decode(encoded).decode("utf-8", errors="replace")
            summary = extract_readme_summary(markdown)
            if summary:
                return summary
    except Exception as error:
        print(f"README summary unavailable for {full_name}: {error}")
    return fallback or "README not available yet"

def discover_repositories():
    if not os.environ.get("REPOSITORY_DISCOVERY_TOKEN", "").strip():
        raise SystemExit("Add REPOSITORY_DISCOVERY_TOKEN as a repository Actions secret to discover owned and collaborative repositories.")
    discovered = []
    page = 1
    while True:
        repos = api_get(f"{API}/user/repos?" + urllib.parse.urlencode({
            "affiliation": "owner,collaborator,organization_member",
            "visibility": "all",
            "sort": "updated",
            "per_page": 100,
            "page": page,
        }))
        if not repos:
            break
        for repo in repos:
            full_name = repo.get("full_name", "")
            if repo.get("private"):
                continue  # Never expose private repository names in a public profile README.
            if not full_name or full_name.lower() == f"{OWNER}/{OWNER}".lower():
                continue
            owner_login = (repo.get("owner") or {}).get("login", "")
            kind = "PERSONAL" if owner_login.lower() == USERNAME.lower() else "COLLABORATIVE"
            name = repo.get("name") or full_name
            display_name = DISPLAY_NAMES.get(full_name, name)
            fallback = DISPLAY_DESCRIPTIONS.get(full_name) or repo.get("description") or ""
            summary = read_repository_summary(full_name, fallback)
            discovered.append({
                "key": display_name, "name": display_name, "full_name": full_name,
                "url": repo.get("html_url") or f"https://github.com/{full_name}",
                "owner": owner_login, "kind": kind,
                "private": bool(repo.get("private")), "archived": bool(repo.get("archived")),
                "description": summary, "updated_at": repo.get("pushed_at") or repo.get("updated_at") or "",
            })
        if len(repos) < 100:
            break
        page += 1

    # The same live repository inventory powers both the public directory and
    # the private current-project detector. New public repositories are not
    # dependent on a manually maintained PROJECTS dictionary.
    PROJECTS.clear()
    for item in discovered:
        PROJECTS[item["key"]] = {
            "repo": item["full_name"],
            "url": item["url"],
            "subtitle": item["description"],
        }
    print(f"Read project summaries from {len(discovered)} public repositories.")
    return discovered

def repository_commit_count(full_name):
    url = f"{API}/repos/{full_name}/commits?per_page=1"
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {TOKEN}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "BlaZe08-Dev-repository-index",
    })
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            link = response.headers.get("Link", "")
            match = re.search(r'[?&]page=(\d+)>; rel="last"', link)
            if match:
                return int(match.group(1))
            return len(json.loads(response.read().decode("utf-8")))
    except urllib.error.HTTPError as error:
        if error.code in (403, 404):
            print(f"Commit count unavailable ({error.code}): {full_name}")
            return None
        raise

def render_repository_directory(repositories):
    rows = []
    for item in repositories:
        try:
            item["commit_count"] = repository_commit_count(item["full_name"])
        except Exception as error:
            print(f"Commit count unavailable for {item['full_name']}: {error}")
            item["commit_count"] = None

    for kind, heading in (("PERSONAL", "Independent projects"), ("COLLABORATIVE", "Collaborative projects")):
        group = [r for r in repositories if r["kind"] == kind]
        group.sort(key=lambda r: (r["commit_count"] if r["commit_count"] is not None else -1, r["updated_at"]), reverse=True)
        rows.append(f"### {heading}\n")
        if not group:
            rows.append("_No accessible repositories found in this category._\n")
            continue
        rows.append("| Repository | Description | Commits | Status |\n|---|---|---:|---|")
        for item in group:
            count = f"{item['commit_count']:,}" if item["commit_count"] is not None else "Unavailable"
            status = "Archived" if item["archived"] else ("Private" if item["private"] else "Active")
            label = item["name"].replace("|", "\\|")
            description = (item["description"] or "Project repository").replace("|", "\\|").replace("\n", " ")
            rows.append(f"| [{label}]({item['url']}) | {description} | {count} | {status} |")
        rows.append("")
    return "\n".join(rows).strip()

def update_readme_directory(repositories):
    readme_path = Path("README.md")
    readme = readme_path.read_text()
    start = "<!-- AUTO-REPOSITORY-DIRECTORY:START -->"
    end = "<!-- AUTO-REPOSITORY-DIRECTORY:END -->"
    if start not in readme or end not in readme:
        raise SystemExit("README is missing the automatic repository directory markers.")
    generated = render_repository_directory(repositories)
    section = f"{start}\n{generated}\n{end}"
    pattern = re.escape(start) + r"[\s\S]*?" + re.escape(end)
    updated = re.sub(pattern, lambda _: section, readme, count=1)
    if updated != readme:
        readme_path.write_text(updated)
        print(f"Updated README repository directory with {len(repositories)} repositories.")
    else:
        print("README repository directory is already up to date.")

def api_get(url):
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {TOKEN}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "BlaZe08-Dev-current-project-detector",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        if error.code in (403, 404):
            print(f"Skipping inaccessible repository ({error.code}): {url}")
            return []
        raise

def parse_dt(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

def collect_activity(now):
    since = (now - timedelta(days=8)).astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
    activity = {}
    for name, config in PROJECTS.items():
        daily = 0
        weekly = 0
        latest = None
        for page in range(1, 11):
            query = urllib.parse.urlencode({
                "author": USERNAME,
                "since": since,
                "per_page": 100,
                "page": page,
            })
            commits = api_get(f"{API}/repos/{config['repo']}/commits?{query}")
            if not commits:
                break
            for item in commits:
                author = (item.get("author") or {}).get("login", "")
                parents = item.get("parents") or []
                if author.lower() != USERNAME.lower() or len(parents) > 1:
                    continue
                commit_data = item.get("commit") or {}
                author_data = commit_data.get("author") or {}
                date_text = author_data.get("date")
                if not date_text:
                    continue
                committed_at = parse_dt(date_text).astimezone(IST)
                if committed_at > now:
                    continue
                if committed_at >= now - timedelta(days=7):
                    weekly += 1
                    if latest is None or committed_at > latest:
                        latest = committed_at
                if committed_at.date() == now.date():
                    daily += 1
            if len(commits) < 100:
                break
        activity[name] = {
            "today": daily,
            "seven_days": weekly,
            "latest": latest,
        }
        print(f"{name}: {daily} today, {weekly} in rolling 7 days")
    return activity

def main():
    now = datetime.now(IST)
    state_path = Path(".automation-state/current-project-state.json")
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state = json.loads(state_path.read_text()) if state_path.exists() else {
        "current_project": None, "manual_override": None
    }

    # Manual workflow_dispatch selection persists until the user chooses "auto".
    if OVERRIDE_INPUT:
        if OVERRIDE_INPUT == "auto":
            state["manual_override"] = None
        elif OVERRIDE_INPUT in PROJECTS:
            state["manual_override"] = OVERRIDE_INPUT
        else:
            raise SystemExit(f"Unknown manual project selection: {OVERRIDE_INPUT}")

    repositories = discover_repositories()
    print("Curated README mode: automatic repository directory generation is disabled.")
    activity = collect_activity(now)
    eligible = [
        name for name, values in activity.items()
        if values["today"] >= 10
    ]
    eligible.sort(
        key=lambda name: (
            activity[name]["today"],
            activity[name]["seven_days"],
            activity[name]["latest"] or datetime.min.replace(tzinfo=IST),
        ),
        reverse=True,
    )

    if state.get("manual_override") in PROJECTS:
        current = state["manual_override"]
        mode = "MANUAL OVERRIDE"
    elif eligible:
        current = eligible[0]
        mode = "AUTO DETECTED"
    else:
        current = state.get("current_project") if state.get("current_project") in PROJECTS else None
        mode = "RETAINED" if current else "WAITING FOR SIGNAL"

    if current:
        values = activity[current]
        latest = values["latest"].strftime("%d %b %Y, %I:%M %p IST") if values["latest"] else "No recent commit"
        config = PROJECTS[current]
        project_label = current
        project_url = config["url"]
        today_label = f"{values['today']} COMMITS TODAY"
        week_label = f"{values['seven_days']} IN 7 DAYS"
        status_label = mode
        subtitle = config["subtitle"]
        hero_badge = "MANUAL" if mode == "MANUAL OVERRIDE" else "AUTO"
        hero_badge_color = "#eda231" if mode == "MANUAL OVERRIDE" else "#8da697"
    else:
        values = {"today": 0, "seven_days": 0, "latest": None}
        project_label = "AWAITING ACTIVITY SIGNAL"
        project_url = f"https://github.com/{OWNER}"
        today_label = "10 COMMITS TO ACTIVATE"
        week_label = "CHECKED EVERY 30 MINUTES"
        status_label = "AUTOMATIC DETECTION"
        latest = "No project has reached the daily threshold yet"
        subtitle = "10 qualifying commits in one India-local day"
        hero_badge = "WAITING"
        hero_badge_color = "#eda231"

    signature = json.dumps({
        "current_project": current,
        "mode": mode,
        "today": values["today"],
        "seven_days": values["seven_days"],
        "latest": values["latest"].isoformat() if values["latest"] else None,
    }, sort_keys=True)
    if state.get("published_signature") != signature:
        state["current_project"] = current
        state["daily_threshold"] = 10
        state["published_signature"] = signature
        state["last_published_at"] = now.isoformat(timespec="minutes")
        state_path.write_text(json.dumps(state, indent=2) + chr(10))
    published_at = state.get("last_published_at", now.isoformat(timespec="minutes"))

    # Detection remains private to the workflow cache; nothing is published to the profile.
    print(f"Internal current-project detection: {current or 'none'} ({mode})")

if __name__ == "__main__":
    main()
