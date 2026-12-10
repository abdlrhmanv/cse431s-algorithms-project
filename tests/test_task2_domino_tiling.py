"""Task 2 — Domino Tiling tests (Brute Force).

Each case calls ``tileDominoes(n, missing1, missing2)`` with zero-based
``(row, column)`` coordinates for two distinct missing squares.

Test cases
    Board   Missing squares   Expected result
    2 x 2   (0, 0), (0, 1)   Possible, 1 domino (smallest allowed board)
    4 x 4   (0, 1), (3, 1)   Possible, 7 dominoes
    8 x 8   (0, 0), (7, 6)   Possible, 31 dominoes (largest allowed board)
    3 x 3   (0, 0), (0, 1)   Impossible, empty domino list
    4 x 4   (0, 0), (1, 1)   Impossible, same-color missing squares

The successful cases check that the flat list has two coordinates per domino
and that each consecutive pair covers orthogonally adjacent squares. Every
remaining square must appear exactly once. Both negative cases return
``(False, [])``.

Run from the repository root with
    python3 -m unittest -v tests.test_task2_domino_tiling
"""

import unittest

from src.task2_domino_tiling import Cell, tileDominoes


class DominoTilingTests(unittest.TestCase):
    def assert_valid_tiling(
        self, n: int, missing1: Cell, missing2: Cell, expected_count: int
    ) -> None:
        """Check the count, adjacency, and coverage of a returned tiling."""
        possible, dominoes = tileDominoes(n, missing1, missing2)

        self.assertTrue(possible)
        self.assertEqual(len(dominoes), 2 * expected_count)
        uncovered = {(row, col) for row in range(n) for col in range(n)}
        uncovered.difference_update((missing1, missing2))

        for first, second in zip(dominoes[::2], dominoes[1::2]):
            r1, c1 = first
            r2, c2 = second
            self.assertEqual(abs(r1 - r2) + abs(c1 - c2), 1)
            self.assertIn(first, uncovered)
            uncovered.remove(first)
            self.assertIn(second, uncovered)
            uncovered.remove(second)

        self.assertEqual(uncovered, set())

    def test_2x2_board_needs_one_domino(self) -> None:
        self.assert_valid_tiling(2, (0, 0), (0, 1), expected_count=1)

    def test_4x4_board_needs_seven_dominoes(self) -> None:
        self.assert_valid_tiling(4, (0, 1), (3, 1), expected_count=7)

    def test_8x8_board_needs_thirty_one_dominoes(self) -> None:
        self.assert_valid_tiling(8, (0, 0), (7, 6), expected_count=31)

    def test_3x3_board_cannot_be_tiled(self) -> None:
        self.assertEqual(tileDominoes(3, (0, 0), (0, 1)), (False, []))

    def test_same_color_missing_squares_cannot_be_tiled(self) -> None:
        self.assertEqual(tileDominoes(4, (0, 0), (1, 1)), (False, []))
