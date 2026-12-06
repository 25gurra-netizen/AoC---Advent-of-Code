"""Helpers for locating and loading Advent of Code puzzle inputs.

Inputs live next to each solution as `input.txt` (gitignored). If the file is
missing, `get_input` downloads it using your session cookie, which is read
from the AOC_SESSION environment variable or from a `.aoc_session` file in the
repo root.
"""

from __future__ import annotations

import os
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _session_cookie() -> str:
    cookie = os.environ.get("AOC_SESSION")
    if cookie:
        return cookie.strip()
    cookie_file = REPO_ROOT / ".aoc_session"
    if cookie_file.exists():
        return cookie_file.read_text().strip()
    raise RuntimeError(
        "No session cookie found. Set AOC_SESSION or put it in .aoc_session "
        "(copy the 'session' cookie from adventofcode.com in your browser)."
    )


def day_dir(year: int, day: int) -> Path:
    return REPO_ROOT / str(year) / f"day{day:02d}"


def _download(year: int, day: int) -> str:
    req = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={
            "Cookie": f"session={_session_cookie()}",
            "User-Agent": "github.com/<your-username>/aoc (personal helper script)",
        },
    )
    with urllib.request.urlopen(req) as resp:
        return resp.read().decode()


def get_input(year: int, day: int) -> str:
    """Return the puzzle input, downloading and caching it if needed."""
    path = day_dir(year, day) / "input.txt"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(_download(year, day))
    return path.read_text()


def read_input(year: int, day: int) -> str:
    """Return input.txt without ever hitting the network."""
    return (day_dir(year, day) / "input.txt").read_text()


def read_example(year: int, day: int) -> str:
    """Return example.txt for the given day."""
    return (day_dir(year, day) / "example.txt").read_text()
