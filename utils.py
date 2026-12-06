"""Small helpers that come up in almost every AoC puzzle."""
import heapq  # noqa: F401
import itertools  # noqa: F401
import math  # noqa: F401
import re
from collections import Counter, defaultdict, deque  # noqa: F401
from functools import cache, reduce  # noqa: F401

DIRS4 = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up as (dr, dc)
DIRS8 = DIRS4 + [(1, 1), (1, -1), (-1, 1), (-1, -1)]


def ints(s: str) -> list[int]:
    """All integers in a string, including negatives: 'x=-3, y=14' -> [-3, 14]."""
    return [int(x) for x in re.findall(r"-?\d+", s)]


def lines(data: str) -> list[str]:
    return data.strip("\n").splitlines()


def blocks(data: str) -> list[str]:
    """Split input into blank-line separated sections."""
    return data.strip("\n").split("\n\n")


def grid(data: str) -> dict[tuple[int, int], str]:
    """Grid as {(row, col): char}. Out-of-bounds check: `p in g`."""
    return {(r, c): ch for r, row in enumerate(lines(data)) for c, ch in enumerate(row)}


def neighbors(p, dirs=DIRS4):
    r, c = p
    for dr, dc in dirs:
        yield r + dr, c + dc
