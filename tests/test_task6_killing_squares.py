"""Task 6 — Killing Squares tests.

Compare with known minimum counts for boards from 1x1 through 5x5 and
verify that every square perimeter includes a removed toothpick.
"""

import sys
import unittest
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.task6_killing_squares import breakAllSquares


class KillingSquaresTests(unittest.TestCase):
    def assert_valid_removals(self, n: int, expected_count: int) -> None:
        """Verify minimum size, unique toothpicks, and broken perimeters."""
        removed = breakAllSquares(n)
        removed_set = set(removed)
        self.assertEqual(len(removed), expected_count)
        self.assertEqual(len(removed_set), len(removed))

        for size in range(1, n + 1):
            for row in range(n - size + 1):
                for col in range(n - size + 1):
                    perimeter = set()
                    for offset in range(size):
                        perimeter.add((2 * row, 2 * (col + offset) + 1))
                        perimeter.add((2 * (row + size), 2 * (col + offset) + 1))
                        perimeter.add((2 * (row + offset) + 1, 2 * col))
                        perimeter.add((2 * (row + offset) + 1, 2 * (col + size)))
                    self.assertTrue(
                        removed_set & perimeter,
                        f"Square size={size} at ({row}, {col}) is still intact",
                    )

        print(f"Task 6: {n}x{n} board, {len(removed)} removals")
        print(f"  Removed toothpicks: {removed}")

    def test_one_by_one_board(self) -> None:
        self.assert_valid_removals(1, 1)

    def test_two_by_two_board(self) -> None:
        self.assert_valid_removals(2, 3)

    def test_three_by_three_board(self) -> None:
        self.assert_valid_removals(3, 6)

    def test_four_by_four_board(self) -> None:
        self.assert_valid_removals(4, 9)

    def test_five_by_five_board(self) -> None:
        self.assert_valid_removals(5, 14)


if __name__ == "__main__":
    unittest.main(verbosity=2)
