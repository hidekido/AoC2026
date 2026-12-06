#!/usr/bin/env python3
"""Advent of Code helper.

  ./aoc new 1          create days/day01 from template + download input
  ./aoc run 1          run part1 and part2 on input.txt (with timing)
  ./aoc run 1 -p 2     run only part 2
  ./aoc test 1         run tests for day 1 (pytest)
  ./aoc test           run all tests
  ./aoc input 1        (re)download input.txt
  ./aoc submit 1 2     run part 2 on the input and submit the answer

Session cookie: put it in .aoc_session (or env AOC_SESSION).
Year: env AOC_YEAR (default 2026).
"""
import argparse
import importlib
import os
import re
import ssl
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DAYS = ROOT / "days"
TEMPLATE = ROOT / "template"
YEAR = int(os.environ.get("AOC_YEAR", "2026"))


def day_dir(day: int) -> Path:
    return DAYS / f"day{day:02d}"


def session() -> str:
    token = os.environ.get("AOC_SESSION")
    f = ROOT / ".aoc_session"
    if not token and f.exists():
        token = f.read_text().strip()
    if not token:
        sys.exit("No session cookie: put it into .aoc_session or set AOC_SESSION")
    return token


def ssl_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    # python.org builds on macOS ship without CA certs -> fall back to the system bundle
    if not ctx.get_ca_certs() and Path("/etc/ssl/cert.pem").exists():
        ctx = ssl.create_default_context(cafile="/etc/ssl/cert.pem")
    return ctx


def request(url: str, data: dict | None = None) -> str:
    body = urllib.parse.urlencode(data).encode() if data else None
    req = urllib.request.Request(url, data=body, headers={
        "Cookie": f"session={session()}",
        "User-Agent": "personal aoc.py helper script",
    })
    with urllib.request.urlopen(req, context=ssl_context()) as r:
        return r.read().decode()


def download_input(day: int, force: bool = False) -> None:
    path = day_dir(day) / "input.txt"
    if path.exists() and path.stat().st_size and not force:
        print(f"input exists: {path.relative_to(ROOT)}")
        return
    try:
        text = request(f"https://adventofcode.com/{YEAR}/day/{day}/input")
    except Exception as e:  # puzzle not unlocked yet, bad cookie, ...
        print(f"could not download input: {e}")
        return
    path.write_text(text)
    print(f"downloaded {path.relative_to(ROOT)} ({len(text.splitlines())} lines)")


def cmd_new(a):
    d = day_dir(a.day)
    d.mkdir(parents=True, exist_ok=True)
    (DAYS / "__init__.py").touch()
    (d / "__init__.py").touch()
    for name in ("solution.py", "test_solution.py"):
        dst = d / name
        if dst.exists():
            print(f"exists, skipped: {dst.relative_to(ROOT)}")
        else:
            dst.write_text((TEMPLATE / name).read_text().replace("{DAY}", str(a.day)))
            print(f"created {dst.relative_to(ROOT)}")
    (d / "input.txt").touch()
    if not a.no_input:
        download_input(a.day)
    print(f"puzzle: https://adventofcode.com/{YEAR}/day/{a.day}")


def load(day: int):
    if not day_dir(day).exists():
        sys.exit(f"day {day} not created yet: ./aoc new {day}")
    return importlib.import_module(f"days.day{day:02d}.solution")


def solve(day: int, part: int):
    mod = load(day)
    data = (day_dir(day) / "input.txt").read_text()
    if not data.strip():
        sys.exit(f"input.txt for day {day} is empty")
    t = time.perf_counter()
    ans = getattr(mod, f"part{part}")(data)
    return ans, time.perf_counter() - t


def cmd_run(a):
    for part in ([a.part] if a.part else [1, 2]):
        ans, dt = solve(a.day, part)
        print(f"part {part}: {ans}    ({dt * 1000:.1f} ms)")


def cmd_test(a):
    target = str(day_dir(a.day)) if a.day else str(DAYS)
    sys.exit(subprocess.call([sys.executable, "-m", "pytest", target, *a.pytest_args], cwd=ROOT))


def cmd_input(a):
    download_input(a.day, force=True)


def cmd_submit(a):
    ans, _ = solve(a.day, a.part)
    if ans is None:
        sys.exit(f"part{a.part} returned None, nothing to submit")
    print(f"submitting day {a.day} part {a.part}: {ans}")
    html = request(f"https://adventofcode.com/{YEAR}/day/{a.day}/answer",
                   {"level": a.part, "answer": ans})
    m = re.search(r"<article><p>(.*?)</p></article>", html, re.S)
    msg = re.sub(r"<[^>]+>", "", m.group(1)) if m else html
    print(msg.strip())


def main():
    sys.path.insert(0, str(ROOT))
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(required=True)

    s = sub.add_parser("new"); s.add_argument("day", type=int)
    s.add_argument("--no-input", action="store_true"); s.set_defaults(f=cmd_new)

    s = sub.add_parser("run"); s.add_argument("day", type=int)
    s.add_argument("-p", "--part", type=int, choices=[1, 2]); s.set_defaults(f=cmd_run)

    s = sub.add_parser("test"); s.add_argument("day", type=int, nargs="?")
    s.add_argument("pytest_args", nargs=argparse.REMAINDER); s.set_defaults(f=cmd_test)

    s = sub.add_parser("input"); s.add_argument("day", type=int); s.set_defaults(f=cmd_input)

    s = sub.add_parser("submit"); s.add_argument("day", type=int)
    s.add_argument("part", type=int, choices=[1, 2]); s.set_defaults(f=cmd_submit)

    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
