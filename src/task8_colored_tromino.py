"""Task 8 — Colored Tromino Tiling.

Technique:
    Divide and conquer with a three-color assignment.

Problem:
    Cover a 2^n-by-2^n board with one missing cell using L-trominoes.
    Trominoes that share an edge must have different colors.

Algorithm:
    The base case fills the three available cells of a 2-by-2 block.
    In a larger board, place a red tromino on the three inner corners
    outside the quadrant with the missing cell. Treat the three covered
    corners as missing and recurse on the four quadrants.

    Each central tromino lies in a 2-by-2 region around its split point.
    Split points at the same recursion level differ by at least four cells
    in one coordinate. At different non-leaf levels, their coordinates
    differ by at least two in both directions. Thus central trominoes share
    no edge. Each remaining tromino lies within one 2-by-2 block. Color
    those blocks green or blue by checkerboard parity.

Complexity:
    Theta(4^n) time and output space for (4^n - 1) / 3 trominoes,
    with O(n) additional recursion stack space.
"""

from dataclasses import dataclass
from typing import List, Tuple

Cell = Tuple[int, int]


@dataclass(frozen=True)
class Tromino:
    """Represents a placed colored L-tromino covering 3 board cells."""

    cells: Tuple[Cell, Cell, Cell]
    color: str  # 'R', 'G', or 'B'


def tileTromino(n: int, missingRow: int, missingCol: int) -> List[Tromino]:
    """Tile the board and return the three cells and color of each piece.

    Args:
        n: Board-size exponent, greater than one.
        missingRow: Zero-based row of the missing cell.
        missingCol: Zero-based column of the missing cell.

    Returns:
        A list of Tromino instances, each with three (row, column) coordinates
        and a color from 'R', 'G', and 'B'.

    Raises:
        ValueError: n is too small or the missing cell is out of bounds.
    """
    if n <= 1:
        raise ValueError(f"Board exponent n must satisfy n > 1, got {n}.")
    board_size = 1 << n
    if not (0 <= missingRow < board_size and 0 <= missingCol < board_size):
        raise ValueError(
            f"Missing cell ({missingRow}, {missingCol}) out of bounds for "
            f"{board_size}x{board_size} board."
        )

    tiles: List[Tromino] = []

    def divide_and_conquer(
        size: int, top: int, left: int, miss_r: int, miss_c: int
    ) -> None:
        if size == 2:
            # Base case: leaf tromino inside 2x2 block (top // 2, left // 2)
            cells = tuple(
                (top + dr, left + dc)
                for dr in range(2)
                for dc in range(2)
                if (top + dr, left + dc) != (miss_r, miss_c)
            )
            block_r, block_c = top // 2, left // 2
            color = "G" if (block_r + block_c) % 2 == 0 else "B"
            tiles.append(Tromino(cells=cells, color=color))  # type: ignore[arg-type]
            return

        half = size // 2
        mid_r, mid_c = top + half, left + half

        # Four quadrants: (quad_top, quad_left, inner_corner_r, inner_corner_c)
        quads = [
            (top, left, mid_r - 1, mid_c - 1),      # 0: Top-Left
            (top, mid_c, mid_r - 1, mid_c),         # 1: Top-Right
            (mid_r, left, mid_r, mid_c - 1),        # 2: Bottom-Left
            (mid_r, mid_c, mid_r, mid_c),           # 3: Bottom-Right
        ]

        # Identify which quadrant contains the missing cell
        missing_quad = (0 if miss_r < mid_r else 2) + (0 if miss_c < mid_c else 1)

        # Place central tromino covering inner corners of the other 3 quadrants; always color 'R'
        center_cells = tuple(
            (cr, cc) for idx, (_, _, cr, cc) in enumerate(quads) if idx != missing_quad
        )
        tiles.append(Tromino(cells=center_cells, color="R"))  # type: ignore[arg-type]

        # Conquer all 4 quadrants recursively
        for idx, (qt, ql, cr, cc) in enumerate(quads):
            if idx == missing_quad:
                divide_and_conquer(half, qt, ql, miss_r, miss_c)
            else:
                divide_and_conquer(half, qt, ql, cr, cc)

    divide_and_conquer(board_size, 0, 0, missingRow, missingCol)
    return tiles
