import pytest

from .solution import part1, part2

EXAMPLE = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""

# Fill in the expected answers from the puzzle text; None = test is skipped.
PART1 = 4268
PART2 = 35332647


def test_part1():
    if PART1 is None:
        pytest.skip("PART1 expected value not set")
    assert part1(EXAMPLE) == PART1


def test_part2():
    if PART2 is None:
        pytest.skip("PART2 expected value not set")
    assert part2(EXAMPLE) == PART2
