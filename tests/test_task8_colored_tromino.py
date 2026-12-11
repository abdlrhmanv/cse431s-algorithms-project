"""Standalone Test Suite & Live Demo Runner for Task 8 — Colored Tromino Tiling (Divide and Conquer).

Run directly:
    python tests/test_task8_colored_tromino.py
"""

import os
import sys
from typing import List

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.task8_colored_tromino import Tromino, tileTromino


def verify_tromino_tiling(n: int, mr: int, mc: int, tiles: List[Tromino]) -> List[List[str]]:
    """Independently verify full coverage, L-shapes, 3 colors, and 0 edge-adjacent conflicts."""
    size = 1 << n
    expected_tiles = (size * size - 1) // 3
    assert len(tiles) == expected_tiles, f"Expected {expected_tiles} tiles, got {len(tiles)}"

    board_id = [[-2] * size for _ in range(size)]
    board_col = [["."] * size for _ in range(size)]
    board_id[mr][mc] = -1
    board_col[mr][mc] = "X"

    for tid, tile in enumerate(tiles):
        assert tile.color in ("R", "G", "B"), f"Invalid color {tile.color}"
        assert len(tile.cells) == 3, f"Tromino must cover 3 cells, got {len(tile.cells)}"
        rs = [r for r, _ in tile.cells]
        cs = [c for _, c in tile.cells]
        assert max(rs) - min(rs) == 1 and max(cs) - min(cs) == 1, (
            f"Cells {tile.cells} do not form an L-tromino"
        )
        for r, c in tile.cells:
            assert 0 <= r < size and 0 <= c < size, f"Cell {(r, c)} out of bounds"
            assert board_id[r][c] == -2, f"Overlap at cell {(r, c)}"
            board_id[r][c] = tid
            board_col[r][c] = tile.color

    # Verify every cell is covered and no two edge-adjacent trominoes share a color
    for r in range(size):
        for c in range(size):
            assert board_id[r][c] != -2, f"Uncovered cell {(r, c)}"
            if board_id[r][c] == -1:
                continue
            for dr, dc in ((0, 1), (1, 0)):
                nr, nc = r + dr, c + dc
                if nr < size and nc < size and board_id[nr][nc] != -1:
                    if board_id[nr][nc] != board_id[r][c]:
                        assert board_col[nr][nc] != board_col[r][c], (
                            f"Edge-adjacent color conflict at {(r, c)} and {(nr, nc)}: {board_col[r][c]}"
                        )
    return board_col


def run_case(label: str, n: int, mr: int, mc: int, show_grid: bool = False) -> None:
    size = 1 << n
    tiles = tileTromino(n, mr, mc)
    board_col = verify_tromino_tiling(n, mr, mc, tiles)

    r_cnt = sum(1 for t in tiles if t.color == "R")
    g_cnt = sum(1 for t in tiles if t.color == "G")
    b_cnt = sum(1 for t in tiles if t.color == "B")

    print(f"  {label}")
    print(f"    Input : n={n} ({size}x{size}), missing=({mr}, {mc})")
    print(
        f"    Output: total_trominoes={len(tiles)} "
        f"(R={r_cnt} central, G={g_cnt} leaf, B={b_cnt} leaf), conflicts=0  [PASS]"
    )
    if show_grid:
        print("    Visual Color Grid (X = missing):")
        for row in board_col:
            print("      " + " ".join(row))
    print()


def main() -> None:
    print("=" * 74)
    print("  TASK 8 — Colored Tromino Tiling (Divide and Conquer) — Automated Tests")
    print("=" * 74 + "\n")

    run_case("Case 1 (Base: n=2 -> 4x4 board, corner missing)", 2, 0, 0, show_grid=True)
    run_case("Case 2 (Standard: n=3 -> 8x8 board, Slide 17 example)", 3, 2, 5, show_grid=True)
    run_case("Case 3 (Complex: n=4 -> 16x16 board)", 4, 11, 7, show_grid=False)

    # Case 4: Exhaustive verification across ALL missing-cell positions for n = 2, 3, 4
    total_checked = 0
    for n in (2, 3, 4):
        size = 1 << n
        for r in range(size):
            for c in range(size):
                verify_tromino_tiling(n, r, c, tileTromino(n, r, c))
                total_checked += 1

    print("  Case 4 (Exhaustive Stress Check: ALL missing-cell positions for n=2, 3, 4)")
    print(f"    Verified: {total_checked}/{total_checked} boards (16 + 64 + 256) with 0 conflicts  [PASS]\n")

    print("=" * 74)
    print("  ALL TASK 8 TESTS PASSED!")
    print("=" * 74)


if __name__ == "__main__":
    main()
