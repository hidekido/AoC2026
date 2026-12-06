import pytest

from .solution import part1, part2

EXAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

# Fill in the expected answers from the puzzle text; None = test is skipped.
PART1 = 6
PART2 = "12,22"
# the example uses its own anchor coordinates and asks for light 7
EXAMPLE_ANCHORS = {1: (11, 20), 2: (10, 22), 3: (12, 20)}


def test_part1():
    if PART1 is None:
        pytest.skip("PART1 expected value not set")
    assert part1(EXAMPLE) == PART1


def test_part2():
    if PART2 is None:
        pytest.skip("PART2 expected value not set")
    assert part2(EXAMPLE, anchors=EXAMPLE_ANCHORS, target=7) == PART2
