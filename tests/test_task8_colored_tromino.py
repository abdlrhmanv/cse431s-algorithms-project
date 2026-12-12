"""Task 8 — Colored Tromino tests.

Check three sample boards and all 336 hole positions on 4x4, 8x8, and
16x16 boards. Verify tile shape, coverage, and edge colors.
"""

import sys
import unittest
from pathlib import Path
from typing import List

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.task8_colored_tromino import tileTromino


class ColoredTrominoTests(unittest.TestCase):
    def assert_valid_tiling(self, n: int, missing_row: int, missing_col: int) -> List[List[str]]:
        """Check every tile and return a grid of colors for the demo."""
        size = 1 << n
        tiles = tileTromino(n, missing_row, missing_col)
        self.assertEqual(len(tiles), (size * size - 1) // 3)

        board_id = [[-2] * size for _ in range(size)]
        board_color = [["."] * size for _ in range(size)]
        board_id[missing_row][missing_col] = -1
        board_color[missing_row][missing_col] = "X"

        for index, tile in enumerate(tiles):
            self.assertIn(tile.color, ("R", "G", "B"))
            self.assertEqual(len(tile.cells), 3)
            rows, cols = zip(*tile.cells)
            self.assertEqual(max(rows) - min(rows), 1)
            self.assertEqual(max(cols) - min(cols), 1)
            for row, col in tile.cells:
                self.assertTrue(0 <= row < size and 0 <= col < size)
                self.assertEqual(board_id[row][col], -2, f"Overlap at ({row}, {col})")
                board_id[row][col] = index
                board_color[row][col] = tile.color

        for row in range(size):
            for col in range(size):
                tile_id = board_id[row][col]
                self.assertNotEqual(tile_id, -2, f"Uncovered cell ({row}, {col})")
                if tile_id == -1:
                    continue
                for next_row, next_col in ((row, col + 1), (row + 1, col)):
                    if next_row < size and next_col < size:
                        neighbor = board_id[next_row][next_col]
                        if neighbor >= 0 and neighbor != tile_id:
                            self.assertNotEqual(
                                board_color[row][col],
                                board_color[next_row][next_col],
                                f"Color conflict at ({row}, {col}) and ({next_row}, {next_col})",
                            )
        return board_color

    def test_four_by_four_corner_hole(self) -> None:
        board = self.assert_valid_tiling(2, 0, 0)
        print("Task 8: 4x4 board, hole at (0, 0), 5 trominoes")
        for row in board:
            print("  " + " ".join(row))

    def test_eight_by_eight_interior_hole(self) -> None:
        board = self.assert_valid_tiling(3, 2, 5)
        print("Task 8: 8x8 board, hole at (2, 5), 21 trominoes")
        for row in board:
            print("  " + " ".join(row))

    def test_sixteen_by_sixteen_interior_hole(self) -> None:
        self.assert_valid_tiling(4, 11, 7)
        print("Task 8: 16x16 board, hole at (11, 7), 85 trominoes")

    def test_every_hole_position_for_small_boards(self) -> None:
        tested = 0
        for n in (2, 3, 4):
            size = 1 << n
            for row in range(size):
                for col in range(size):
                    with self.subTest(n=n, hole=(row, col)):
                        self.assert_valid_tiling(n, row, col)
                    tested += 1
        print(f"Task 8: all {tested} hole positions checked")


if __name__ == "__main__":
    unittest.main(verbosity=2)
