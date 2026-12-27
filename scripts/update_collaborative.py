#!/usr/bin/env python3
"""List team projects in the README, but only the ones I really contributed to.

A repository is listed when all of these hold:
  - I own it or was added to it as a collaborator, and it is public, not a fork, not archived
  - somebody else has at least 2 commits in it, or it belongs to somebody else
  - I have at least 3 commits on its main branch, or at least 1 merged pull request
  - it has a description, so a visitor can tell what it is
Client work and anything else named under "exclude" in projects.json is left out.
"""
from profile_data import (EXCLUDED, KNOWN, USERNAME, cell, commit_counts, description, display_name,
                          is_team, merged_at, my_pull_requests, my_repositories, repo_of,
                          write_section)

MIN_COMMITS = 3


def check(repo, merged):
    """Return (commits, merged pull requests) if the repository qualifies, else None."""
    name = repo["full_name"]
    if name.lower() in EXCLUDED or repo["fork"] or repo["archived"]:
        return None
    commits, others = commit_counts(name)
    mine = repo["owner"]["login"].lower() == USERNAME.lower()
    if mine and not is_team(others):
        return None  # a solo project; the showcase looks at those
    reason = None
    if commits < MIN_COMMITS and not merged:
        reason = f"only {commits} commits and no merged pull request from me"
    elif not description(repo):
        reason = "no description"
    if reason:
        print(f"Left out {name}: {reason}")
        return None
    return commits, merged


def render(rows):
    if not rows:
        return "_No team projects to show yet._"
    rows = sorted(rows, key=lambda row: (row[1] + 5 * row[2], row[0]["full_name"]), reverse=True)
    lines = ["| Project | What it does | My part |", "|:---|:---|:---|"]
    for repo, commits, merged in rows:
        live = KNOWN.get(repo["full_name"].lower(), {}).get("live")
        link = f" · [Live]({live})" if live else ""
        part = []
        if commits:
            part.append(f"{commits}&nbsp;commit{'s' * (commits != 1)}")
        if merged:
            part.append(f"{merged}&nbsp;merged&nbsp;PR{'s' * (merged != 1)}")
        lines.append(f"| **[{cell(display_name(repo))}]({repo['html_url']})**{link} "
                     f"| {cell(description(repo))} | {'<br/>'.join(part)} |")
    return "\n".join(lines)


def main():
    merged = {}
    for pull in my_pull_requests():
        if merged_at(pull):
            merged[repo_of(pull).lower()] = merged.get(repo_of(pull).lower(), 0) + 1
    rows = []
    for repo in my_repositories():
        result = check(repo, merged.get(repo["full_name"].lower(), 0))
        if result:
            rows.append((repo, *result))
    write_section("collaborative", render(rows))
    print(f"Listed {len(rows)} team projects")


if __name__ == "__main__":
    main()
