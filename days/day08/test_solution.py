import pytest

from .solution import part1, part2

EXAMPLE = """\
Seed: abcde
Password start: 60
Password length: 8
"""

# Fill in the expected answers from the puzzle text; None = test is skipped.
PART1 = "dceacbed"
PART2 = "edebcaac"


def test_part1():
    if PART1 is None:
        pytest.skip("PART1 expected value not set")
    assert part1(EXAMPLE) == PART1


def test_part2():
    if PART2 is None:
        pytest.skip("PART2 expected value not set")
    assert part2(EXAMPLE) == PART2
