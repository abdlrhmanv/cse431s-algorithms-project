"""Task 2 — Domino Tiling.

Technique:
    Brute force with backtracking.

Problem:
    Cover the remaining cells of an n-by-n board with two missing cells
    using non-overlapping 2-by-1 dominoes.

Algorithm:
    Reject odd-sized boards and holes of the same chessboard color. Pick
    the first uncovered cell in row-major order. Try a horizontal domino
    to its right, then a vertical one below it. A failed recursive call
    restores the cells before trying the other orientation. Cells above
    and to the left have already been covered or removed.

Complexity:
    With d = (n^2 - 2) / 2 placements on an even board, the search tree
    has O(2^d) nodes. Scanning at most n^2 cells per node gives a
    conservative O(n^2 * 2^d) time bound. Space is O(n^2) for the board,
    recursion stack, and output.
"""

from typing import List, Tuple

Cell = Tuple[int, int]
Domino = Tuple[Cell, Cell]


def tileDominoes(
    n: int, missing1: Cell, missing2: Cell
) -> Tuple[bool, List[Cell]]:
    """Find one complete domino tiling of the cells that remain.

    Args:
        n: Board dimension, from 2 through 8.
        missing1: Zero-based (row, column) of the first missing cell.
        missing2: Zero-based (row, column) of the second missing cell.

    Returns:
        (possible, dominoes). Coordinates at indices 2*i and 2*i + 1 form
        domino i in the flat list. An impossible tiling returns (False, []).

    Raises:
        ValueError: The board size or either coordinate is out of bounds.
    """
    if not (2 <= n <= 8):
        raise ValueError(f"Board size n must satisfy 2 <= n <= 8, got {n}.")

    r1, c1 = missing1
    r2, c2 = missing2
    for r, c in (missing1, missing2):
        if not (0 <= r < n and 0 <= c < n):
            raise ValueError(f"Missing square {(r, c)} is out of bounds for {n}x{n}.")

    if missing1 == missing2:
        return False, []

    # Opposite colors check (chessboard coloring: (r + c) % 2)
    if (r1 + c1) % 2 == (r2 + c2) % 2:
        return False, []

    # An odd board size leaves an odd number of squares after removing two.
    if n % 2 != 0:
        return False, []

    board = [[False] * n for _ in range(n)]
    board[r1][c1] = True
    board[r2][c2] = True
    dominoes: List[Domino] = []

    def backtrack(idx: int) -> bool:
        """Exhaustively try covering the first uncovered cell from index idx."""
        total = n * n
        while idx < total and board[idx // n][idx % n]:
            idx += 1
        if idx == total:
            return True

        r, c = divmod(idx, n)

        # Choice 1: Place horizontal domino covering (r, c) and (r, c + 1)
        if c + 1 < n and not board[r][c + 1]:
            board[r][c] = board[r][c + 1] = True
            dominoes.append(((r, c), (r, c + 1)))
            if backtrack(idx + 1):
                return True
            dominoes.pop()
            board[r][c] = board[r][c + 1] = False

        # Choice 2: Place vertical domino covering (r, c) and (r + 1, c)
        if r + 1 < n and not board[r + 1][c]:
            board[r][c] = board[r + 1][c] = True
            dominoes.append(((r, c), (r + 1, c)))
            if backtrack(idx + 1):
                return True
            dominoes.pop()
            board[r][c] = board[r + 1][c] = False

        return False

    if backtrack(0):
        return True, [cell for domino in dominoes for cell in domino]
    return False, []
