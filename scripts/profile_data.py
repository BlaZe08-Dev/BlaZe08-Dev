"""Shared by the three list automations: GitHub requests, settings and README sections.

Any request that fails, other than "not found", stops the script, so a GitHub
outage leaves the published lists as they were instead of emptying them.
"""
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from html import escape
from pathlib import Path

USERNAME = "BlaZe08-Dev"
API = "https://api.github.com"
README = Path("README.md")

SETTINGS = json.loads(Path("projects.json").read_text(encoding="utf-8"))
KNOWN = {item["repo"].lower(): item for item in SETTINGS["projects"]}
EXCLUDED = {name.lower() for name in SETTINGS["exclude"]} | {f"{USERNAME}/{USERNAME}".lower()}
# Accounts that commit but are not teammates.
NOT_PEOPLE = {"claude", "copilot", "cursoragent", "devin-ai-integration", "web-flow"}


def get(path, **params):
    """Return GitHub's JSON answer, or None when the thing does not exist."""
    url = f"{API}/{path}" + (f"?{urllib.parse.urlencode(params)}" if params else "")
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
        "User-Agent": f"{USERNAME}-profile-lists",
    })
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read()
            return json.loads(body) if body else None  # an empty repository has no body
    except urllib.error.HTTPError as error:
        if error.code in (404, 409):
            return None
        raise SystemExit(f"GitHub answered {error.code} for {path}; lists left unchanged") from error


def my_repositories():
    """Public repositories I own or was added to as a collaborator."""
    found, page = [], 1
    while True:
        batch = get("user/repos", affiliation="owner,collaborator", visibility="public",
                    per_page=100, page=page) or []
        found += batch
        if len(batch) < 100:
            break
        page += 1
    if not found:
        raise SystemExit("GitHub returned no repositories; lists left unchanged")
    return [repo for repo in found if not repo["private"]]


def my_pull_requests():
    """Every public pull request I opened outside my own account, newest first."""
    found, page = [], 1
    while True:
        answer = get("search/issues", q=f"type:pr is:public author:{USERNAME} -user:{USERNAME}",
                     sort="created", order="desc", per_page=100, page=page)
        if not answer or answer["incomplete_results"]:
            raise SystemExit("GitHub's search was incomplete; lists left unchanged")
        found += answer["items"]
        if len(answer["items"]) < 100 or page == 10:
            return found
        page += 1


def repo_of(pull):
    return pull["repository_url"].split("/repos/")[1]


def merged_at(pull):
    return pull["pull_request"].get("merged_at")


def commit_counts(repo):
    """Return (my commits, {teammate: commits}), leaving out bots and AI tools."""
    mine, others = 0, {}
    for person in get(f"repos/{repo}/contributors", per_page=100) or []:
        login = person.get("login", "")
        if login.lower() == USERNAME.lower():
            mine = person["contributions"]
        elif person.get("type") == "User" and login.lower() not in NOT_PEOPLE:
            others[login] = person["contributions"]
    return mine, others


def is_team(others):
    """One stray commit from somebody else does not make a team project."""
    return any(count >= 2 for count in others.values())


def display_name(repo):
    item = KNOWN.get(repo["full_name"].lower(), {})
    return item.get("name") or repo["name"]


def description(repo, limit=110):
    text = KNOWN.get(repo["full_name"].lower(), {}).get("text") or repo.get("description") or ""
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0].rstrip(".,;:") + "…"


def cell(text):
    """Make text from GitHub safe inside a Markdown table: no markup, links or mentions."""
    text = escape(" ".join(str(text).split()), quote=False)
    text = re.sub(r"([\\`*_\[\]|~])", r"\\\1", text)
    return text.replace("@", "@<!-- -->").replace("://", ":<!-- -->//")


def day(timestamp):
    when = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    return f"{when.day}&nbsp;{when:%b}&nbsp;{when.year}"


def write_section(name, body):
    """Replace what sits between <!-- name:start --> and <!-- name:end --> in the README."""
    text = README.read_text(encoding="utf-8")
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise SystemExit(f"README needs exactly one {start} and one {end}")
    before, rest = text.split(start)
    after = rest.split(end)[1]
    README.write_text(f"{before}{start}\n{body.strip()}\n{end}{after}", encoding="utf-8")
