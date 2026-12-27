"""Render the README widget and pass verified build IDs to GitHub Actions."""

import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from http.client import HTTPException
from pathlib import Path
from urllib.request import urlopen

APP = "933110"
BASELINE = Path(__file__).with_name("steam-build.txt")


def build_id(value):
    if not re.fullmatch(r"[1-9][0-9]{0,11}", str(value)):
        raise ValueError("Invalid Steam build ID")
    return str(value)


def latest_build():
    with urlopen(f"https://api.steamcmd.net/v1/info/{APP}", timeout=20) as response:
        info = json.load(response)
    if info["status"] != "success":
        raise ValueError("SteamCMD lookup failed")
    branches = info["data"][APP]["depots"]["branches"]
    return build_id(branches["public"]["buildid"])


def widget(mod, steam, checked):
    if steam is None:
        label, color = "Check unavailable", "#c6cfdd"
    elif mod == steam:
        label, color = "Builds match", "#69e2b2"
    else:
        label, color = "Builds differ", "#ffbd69"

    current = steam or "Unknown"
    title = f"{label}. Mod build {mod}. Steam public build {current}. Checked {checked}."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 76" width="640" height="76" role="img" aria-labelledby="title">
  <title id="title">{title}</title>
  <rect x="0.5" y="0.5" width="639" height="75" rx="10" fill="#0b203c" stroke="#334966"/>
  <g font-family="Arial, sans-serif" fill="#fff8e8">
    <circle cx="22" cy="28" r="5" fill="{color}"/>
    <text x="36" y="34" font-size="18" font-weight="bold" fill="{color}">{label}</text>
    <text x="18" y="56" fill="#bdcce1" font-size="12">Checked {checked}</text>
    <path d="M248 16V60 M445 16V60" stroke="#405670"/>
    <g text-anchor="middle">
      <g font-size="12" letter-spacing="1.5" font-weight="bold" fill="#f6ce80">
        <text x="346" y="27">MOD BUILD</text>
        <text x="542" y="27">STEAM PUBLIC</text>
      </g>
      <g font-size="22" font-weight="bold">
        <text x="346" y="55">{mod}</text>
        <text x="542" y="55">{current}</text>
      </g>
    </g>
  </g>
</svg>
"""


def main():
    mod = build_id(BASELINE.read_text(encoding="utf-8").strip())
    steam = None
    for delay in (0, 3, 10):
        time.sleep(delay)
        try:
            steam = latest_build()
            break
        except (OSError, HTTPException, ValueError, KeyError, TypeError) as error:
            print(f"Could not read Steam public build ({type(error).__name__})", file=sys.stderr)

    checked = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    Path(sys.argv[1]).write_text(widget(mod, steam, checked), encoding="utf-8")
    print(f"Mod build {mod}, Steam public build {steam or 'unknown'}, checked {checked}")
    if steam is not None and os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            print(f"mod={mod}\nsteam={steam}", file=output)
    return 1 if steam is None else 0


if __name__ == "__main__":
    sys.exit(main())
