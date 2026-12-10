"""Task 2 — Domino Tiling (Required Technique: Brute Force).

Consider an n x n chessboard (2 <= n <= 8) with two missing squares of
opposite colors (0-based row and column indices). Determine whether the
remaining squares can be covered completely by non-overlapping 2 x 1 dominoes
using Brute Force exhaustive search.

Representation:
    Each domino in the returned list is represented as a pair of adjacent
    (row, col) coordinates: ((r1, c1), (r2, c2)).

Time Complexity:  O(2^(n^2 / 2)) worst-case exhaustive search over domino orientations.
Space Complexity: O(n^2) for the board and recursion stack.
"""

from typing import List, Tuple

Cell = Tuple[int, int]
Domino = Tuple[Cell, Cell]


def tileDominoes(
    n: int, missing1: Cell, missing2: Cell
) -> Tuple[bool, List[Domino]]:
    """Exhaustively search for a valid 2 x 1 domino tiling of an n x n board.

    Args:
        n: Board dimension (2 <= n <= 8).
        missing1: 0-based (row, col) of first missing square.
        missing2: 0-based (row, col) of second missing square.

    Returns:
        A tuple (possible, dominoes):
            - possible: True if a complete tiling exists, False otherwise.
            - dominoes: List of placed dominoes [((r1, c1), (r2, c2)), ...] if possible,
              else empty list [].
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

    # Odd n leaves n^2 - 2 (odd) squares, which cannot be partitioned into pairs.
    # For small odd n (n == 3), we still let brute force verify directly if desired,
    # while for larger odd n parity guarantees impossibility immediately.
    if n > 3 and (n * n - 2) % 2 != 0:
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
        return True, dominoes
    return False, []
