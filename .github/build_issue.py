"""Open one compatibility issue per distinct pair of mismatched builds."""

import json
import os
import subprocess

from steam_build import APP, build_id


def main():
    mod = build_id(os.environ["MOD_BUILD"])
    steam = build_id(os.environ["STEAM_BUILD"])
    if mod == steam:
        return

    repo = os.environ["GITHUB_REPOSITORY"]
    endpoint = f"repos/{repo}/issues"
    marker = f"<!-- aoe3-build-mismatch:{mod}:{steam} -->"
    # Check closed issues too, and tolerate title edits. A failed listing must
    # stop the check before a duplicate can be created.
    pages = json.loads(subprocess.check_output([
        "gh", "api", "--paginate", "--slurp", f"{endpoint}?state=all&per_page=100"
    ]))
    for page in pages:
        for issue in page:
            author = issue.get("user") or {}
            if "pull_request" in issue or author.get("login") != "github-actions[bot]":
                continue
            if marker in (issue.get("body") or ""):
                print(f"Already tracked in issue #{issue['number']}")
                return

    base = f"https://github.com/{repo}"
    title = f"Check AoE3 Multi Mod against Steam build {steam} (mod build {mod})"
    body = f"""{marker}
The mod was last checked against Steam build **{mod}**. The public AoE3 DE build is now **{steam}**.
The mod may still work. Please check the game data before updating the recorded build.

- [ ] Review the [SteamDB patch notes](https://steamdb.info/app/{APP}/patchnotes/).
- [ ] Run the [mod checks]({base}#quick-check) against build `{steam}`.
- [ ] Once verified, update [the checked build ID]({base}/blob/main/.github/steam-build.txt) to `{steam}`.

[Build check run]({base}/actions/runs/{os.environ['GITHUB_RUN_ID']})
"""
    subprocess.run([
        "gh", "api", "--method", "POST", endpoint,
        "-f", f"title={title}", "-f", f"body={body}", "--jq", ".html_url"
    ], check=True)


if __name__ == "__main__":
    main()
