#!/usr/bin/env python3
"""List my open source contributions in the README.

A pull request is listed when all of these hold:
  - the repository is not mine, and I am not a collaborator on it (that is team work)
  - the repository is public and has a licence, so it really is open source
  - it was merged, or is open and ready for review; closed and draft ones are left out
  - it is not a "make your first pull request" practice repository
"""
import re

from profile_data import (EXCLUDED, cell, day, description, display_name, get, merged_at,
                          my_pull_requests, my_repositories, repo_of, write_section)

PRACTICE = re.compile(r"first[-_]?contribution|hello[-_]?world|hacktoberfest|practice[-_]?pr", re.I)
SHOWN = 12  # newest rows in view; older ones fold away


def title(pull):
    """Drop commit-style prefixes and issue numbers: 'fix(ui): x (#80)' becomes 'X'."""
    text = re.sub(r"^\w+(\([^)]*\))?!?:\s*", "", pull["title"])
    text = re.sub(r"\s*(\(#\d+\)|[—-]\s*issue #\d+.*)$", "", text).strip() or pull["title"]
    return text[0].upper() + text[1:]


def select(pulls, team_repos):
    """Return [(pull, repository)] for the pull requests that pass every rule."""
    repositories, chosen = {}, []
    for pull in pulls:
        name = repo_of(pull)
        if name.lower() in team_repos | EXCLUDED or PRACTICE.search(name):
            continue
        if not merged_at(pull) and (pull["state"] != "open" or pull.get("draft")):
            continue
        if name not in repositories:
            repositories[name] = get(f"repos/{name}")
        repo = repositories[name]
        if repo and not repo["private"] and repo.get("license"):
            chosen.append((pull, repo))
    return chosen


def render(chosen):
    if not chosen:
        return "_My first open source pull requests will show up here._"
    chosen = sorted(chosen, key=lambda pair: merged_at(pair[0]) or pair[0]["created_at"], reverse=True)
    merged = [pair for pair in chosen if merged_at(pair[0])]
    projects = len({repo["full_name"] for _, repo in merged})
    waiting = len(chosen) - len(merged)
    summary = f"**{len(merged)} merged** across {projects} project{'s' * (projects != 1)}"
    if waiting:
        summary += f" · {waiting} in review"

    header = "| Project | What I contributed | Status |\n|:---|:---|:---|"
    rows = []
    for pull, repo in chosen:
        about = description(repo, 80)
        about = f"<br/><sub>{cell(about)}</sub>" if about else ""
        status = f"Merged<br/><sub>{day(merged_at(pull))}</sub>" if merged_at(pull) else "In review"
        rows.append(f"| **[{cell(display_name(repo))}]({repo['html_url']})**{about} "
                    f"| [{cell(title(pull))}]({pull['html_url']}) | {status} |")
    body = f"{summary}\n\n{header}\n" + "\n".join(rows[:SHOWN])
    if rows[SHOWN:]:
        body += (f"\n\n<details>\n<summary>{len(rows) - SHOWN} earlier contributions</summary>\n\n"
                 f"{header}\n" + "\n".join(rows[SHOWN:]) + "\n\n</details>")
    return body


def main():
    team = {repo["full_name"].lower() for repo in my_repositories()}
    chosen = select(my_pull_requests(), team)
    write_section("open-source", render(chosen))
    print(f"Listed {len(chosen)} open source pull requests")


if __name__ == "__main__":
    main()
