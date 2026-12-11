import pytest

from .solution import part1, part2

EXAMPLE = """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

# Fill in the expected answers from the puzzle text; None = test is skipped.
PART1 = 3545
PART2 = 40


def test_part1():
    if PART1 is None:
        pytest.skip("PART1 expected value not set")
    assert part1(EXAMPLE) == PART1


def test_part2():
    if PART2 is None:
        pytest.skip("PART2 expected value not set")
    assert part2(EXAMPLE) == PART2
