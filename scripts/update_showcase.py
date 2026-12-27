#!/usr/bin/env python3
"""Pick my best solo projects and draw their cards in the README.

To be considered, a repository must be public, mine alone, not a fork or
archived, have 10 or more commits from me and a README of 600 bytes or more.
It then earns points, needs 4 to be shown, and the top 4 are:

  3  has a release            2  has automated tests
  2  has a licence            2  runs checks in GitHub Actions
  2  has a live site          1  per 15 commits, up to 3
  1  per star, up to 3

The "featured" project in projects.json has its own section, so it is skipped.
"""
import re
from html import escape
from pathlib import Path

from profile_data import (EXCLUDED, KNOWN, SETTINGS, USERNAME, commit_counts, description,
                          display_name, get, is_team, my_repositories, write_section)
from project_card import build

CARDS = Path("assets/projects")
RAW = f"https://raw.githubusercontent.com/{USERNAME}/{USERNAME}/main"
SHOWN, MIN_SCORE, MIN_COMMITS, MIN_README = 4, 4, 10, 600
TESTS = re.compile(r"(^|/)(tests?|__tests__|spec)/|_test\.\w+$|\.(test|spec)\.\w+$|(^|/)test_[^/]+\.py$")
VENDORED = re.compile(r"(^|/)(node_modules|\.?venv|site-packages|vendor|dist|build)/")


def live_site(repo):
    return KNOWN.get(repo["full_name"].lower(), {}).get("live") or repo.get("homepage")


def score(repo):
    """Return the repository's points, or None when it may not be shown at all."""
    name = repo["full_name"]
    if (name.lower() in EXCLUDED | {SETTINGS["featured"].lower()} or repo["fork"] or repo["archived"]
            or repo["owner"]["login"].lower() != USERNAME.lower()):
        return None
    commits, others = commit_counts(name)
    readme = get(f"repos/{name}/readme")
    if (is_team(others) or commits < MIN_COMMITS or not readme or readme["size"] < MIN_README
            or not description(repo)):
        return None
    tree = get(f"repos/{name}/git/trees/{repo['default_branch']}", recursive=1) or {"tree": []}
    files = [item["path"] for item in tree["tree"] if not VENDORED.search(item["path"])]
    return (3 * bool(get(f"repos/{name}/releases", per_page=1))
            + 2 * any(TESTS.search(path) for path in files)
            + 2 * bool(repo.get("license"))
            + 2 * any(path.startswith(".github/workflows/") for path in files)
            + 2 * bool(live_site(repo))
            + min(commits // 15, 3) + min(repo["stargazers_count"], 3))


def stack(repo):
    known = KNOWN.get(repo["full_name"].lower(), {}).get("stack")
    return known or " · ".join(list(get(f"repos/{repo['full_name']}/languages") or {})[:3])


def main():
    ranked = []
    for repo in my_repositories():
        points = score(repo)
        if points is not None:
            print(f"{repo['full_name']}: {points} points")
            if points >= MIN_SCORE:
                ranked.append((points, repo["pushed_at"], repo))
    best = [repo for _, _, repo in sorted(ranked, key=lambda row: row[:2], reverse=True)[:SHOWN]]

    CARDS.mkdir(parents=True, exist_ok=True)
    drawn, tags, live = set(), [], []
    for repo in best:
        name, text = display_name(repo), description(repo, 170)
        path = CARDS / f"{repo['name'].lower()}.svg"
        path.write_text(build(name, text, stack(repo),
                              KNOWN.get(repo["full_name"].lower(), {}).get("scene", "default")), encoding="utf-8")
        drawn.add(path)
        tags.append(f'<a href="{escape(repo["html_url"])}"><img src="{RAW}/{path}" width="410" '
                    f'alt="{escape(name)}: {escape(text)}" /></a>')
        if live_site(repo):
            live.append(f'<a href="{escape(live_site(repo))}">{escape(name)} ↗</a>')
    for old in set(CARDS.glob("*.svg")) - drawn:
        old.unlink()

    body = '<div align="center">\n\n' + "\n".join(tags)
    if live:
        body += f"\n\n<sub>TRY IT LIVE: {' · '.join(live)}</sub>"
    write_section("showcase", body + "\n\n</div>" if best else "_New projects are on the way._")
    print(f"Showing {', '.join(repo['name'] for repo in best) or 'nothing'}")


if __name__ == "__main__":
    main()
