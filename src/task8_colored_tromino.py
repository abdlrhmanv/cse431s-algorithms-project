"""Task 8 — Colored Tromino Tiling (Required Technique: Divide and Conquer).

Given a 2^n x 2^n board (n > 1) with one missing cell (missingRow, missingCol),
tile every remaining square with non-overlapping L-shaped trominoes using ONLY
3 colors ('R', 'G', 'B') such that no two edge-adjacent trominoes share a color.

Divide and Conquer Tiling + 3-Coloring Theorem:
    1. Tiling (Classic Divide and Conquer):
       - Base case (2 x 2): Place 1 leaf tromino covering the 3 non-missing cells.
       - Recursive step (size 2^k x 2^k, k >= 2):
         Divide into 4 quadrants of size 2^(k-1) x 2^(k-1). Place 1 central
         tromino covering the 3 inner corners of the quadrants that do NOT
         contain the missing cell, then recursively tile all 4 quadrants.

    2. Exact 3-Coloring Proof (Zero Conflicts Guaranteed):
       - Color EVERY central (non-leaf, level k >= 2) tromino 'R'.
         Proof that no two central trominoes share an edge:
           A central tromino at level k >= 2 sits around center (a, b) where
           a, b are odd multiples of 2^(k-1), occupying a subset of
           {a - 1, a} x {b - 1, b}.
           * If two central trominoes are at the same level k, their centers
             differ by at least 2^k >= 4 in row or column -> Manhattan distance >= 3.
           * If they are at different levels j != k, their centers have
             different 2-adic valuations in BOTH coordinates, so |a - c| >= 2
             and |b - d| >= 2 -> Manhattan distance >= 2 (at most corner-touching).
           Hence NO two central trominoes EVER share an edge!
       - Every remaining tromino is a leaf tromino living completely inside a
         single 2 x 2 block (br, bc) = (top // 2, left // 2).
       - Color each leaf tromino by checkerboard parity of its 2 x 2 block:
           'G' if (br + bc) % 2 == 0, else 'B'.
       - Since same-parity 2 x 2 blocks never share an edge, and central
         trominoes use 'R' (distinct from 'G' and 'B'), NO two edge-adjacent
         trominoes EVER share a color!

Time Complexity:  Theta(4^n) = Theta(N^2) where N = 2^n (optimal, linear in board cells).
Space Complexity: Theta(4^n) for the output list of (4^n - 1) / 3 trominoes (O(n) stack).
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
    """Tile a 2^n x 2^n board with 1 missing cell using 3-colored L-trominoes.

    Args:
        n: Exponent determining board size 2^n x 2^n (n > 1).
        missingRow: 0-based row of the missing square (0 <= missingRow < 2^n).
        missingCol: 0-based column of the missing square (0 <= missingCol < 2^n).

    Returns:
        List of Tromino objects (each containing 3 (row, col) cells and a color
        in {'R', 'G', 'B'}) forming a valid 3-colored tiling.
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
