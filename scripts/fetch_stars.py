#!/usr/bin/env python3
"""Refresh data/stars.json from the GitHub REST API.

The repository list comes from scripts/build.py PROJECTS (every project whose
url points at github.com/yanstd888), so the cards and this script cannot drift
apart. GITHUB_TOKEN is used when present; the workflow passes its token.
Exits non-zero without touching data/stars.json when any request fails.
"""
import datetime
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build  # noqa: E402

OWNER = "yanstd888"
OUT = ROOT / "data" / "stars.json"
USER_AGENT = "yanstd888-site-stars/1.0"


def repo_names():
    prefix = f"https://github.com/{OWNER}/"
    names = []
    for project in build.PROJECTS:
        url = project.get("url")
        if isinstance(url, str) and url.startswith(prefix):
            name = url[len(prefix):].split("/")[0]
            if name and name not in names:
                names.append(name)
    return names


def fetch_stars(repo, token):
    url = f"https://api.github.com/repos/{OWNER}/{repo}"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER_AGENT}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    last_error = None
    for attempt in range(3):
        request = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                payload = json.loads(response.read().decode("utf-8"))
            stars = payload.get("stargazers_count")
            if not isinstance(stars, int) or isinstance(stars, bool):
                raise ValueError(f"{repo}: stargazers_count missing or not an integer")
            return stars
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as error:
            last_error = error
            if attempt < 2:
                time.sleep(2 ** attempt)
    raise SystemExit(f"fetch_stars: {repo} failed after 3 attempts: {last_error}")


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    names = repo_names()
    if not names:
        raise SystemExit("fetch_stars: no GitHub repositories found in PROJECTS")
    repos = {name: fetch_stars(name, token) for name in names}
    fetched_at = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
    payload = {
        "fetched_at": fetched_at.isoformat().replace("+00:00", "Z"),
        "owner": OWNER,
        "repos": repos,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_name("stars.json.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    os.replace(tmp, OUT)
    for name, stars in repos.items():
        print(f"{name}: {stars}")


if __name__ == "__main__":
    main()
