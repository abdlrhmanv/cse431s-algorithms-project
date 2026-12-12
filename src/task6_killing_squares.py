"""Task 6 — Killing Squares (Required Technique: Dynamic Programming).

An n x n grid is formed from 2*n*(n + 1) toothpicks outlining all unit squares.
Find a minimum-size set of toothpicks to remove so that the perimeter of every
axis-aligned square of every size (1x1 up to nxn) is broken.

Coordinate Convention for Toothpicks (row, col):
    We embed the n x n grid into a (2n + 1) x (2n + 1) coordinate lattice:
      - (2r, 2c)     : grid vertices (0 <= r <= n, 0 <= c <= n)
      - (2r, 2c + 1) : horizontal toothpick on row r, col c (0 <= r <= n, 0 <= c < n)
      - (2r + 1, 2c) : vertical toothpick on row r, col c   (0 <= r < n, 0 <= c <= n)
      - (2r + 1, 2c + 1): center of unit square (r, c)
    Every toothpick therefore has a unique 0-based (row, col) coordinate pair.

Dynamic Programming Formulation (Top-Down Bitmask DP with Memoization):
    Let S be the list of all M = n(n + 1)(2n + 1) / 6 squares in the n x n grid,
    ordered by size (1x1 first, then 2x2, ..., nxn).
    For each toothpick t, precompute covers[t] = bitmask of all squares whose
    perimeter contains toothpick t.

    State:
        mask = bitmask of squares whose perimeters are still completely intact.
    Recurrence:
        dp(0) = 0
        For mask > 0, let s be the lowest-indexed unbroken square in mask.
        Any valid solution must remove at least one toothpick t on perimeter(s):
            dp(mask) = 1 + min_{t in perimeter(s)} dp(mask & ~covers[t])
    Memoization caches each reachable 'mask' along with its optimal toothpick
    choice, guaranteeing exact optimality (OEIS A072905: 1, 3, 6, 9, 12, ...).

Time Complexity:  O(K * 4n) where K is the number of reachable bitmask states
                  (bounded above by O(n * 2^M), M = n(n+1)(2n+1)/6; in practice
                  K << 2^M: K = 2, 10, 123, 3598 for n = 1, 2, 3, 4).
Space Complexity: O(K) for the memoization table.
"""

from typing import Dict, List, Tuple

Toothpick = Tuple[int, int]


def breakAllSquares(n: int) -> List[Toothpick]:
    """Return a minimum-size set of toothpicks (row, col) breaking all squares.

    Args:
        n: Grid dimension (n >= 1).

    Returns:
        List of (row, col) coordinates in the (2n + 1) x (2n + 1) lattice
        representing the minimum set of toothpicks to remove.
    """
    if n < 1:
        raise ValueError(f"Grid size n must be >= 1, got {n}.")

    # Enumerate all horizontal and vertical toothpicks in (2n+1)x(2n+1) coordinates
    toothpicks: List[Toothpick] = []
    tp_to_id: Dict[Toothpick, int] = {}

    for r in range(n + 1):
        for c in range(n):
            coord = (2 * r, 2 * c + 1)
            tp_to_id[coord] = len(toothpicks)
            toothpicks.append(coord)

    for r in range(n):
        for c in range(n + 1):
            coord = (2 * r + 1, 2 * c)
            tp_to_id[coord] = len(toothpicks)
            toothpicks.append(coord)

    # Enumerate all squares of sizes 1..n and their perimeter toothpick IDs
    squares: List[List[int]] = []
    for size in range(1, n + 1):
        for r in range(n - size + 1):
            for c in range(n - size + 1):
                perim: List[int] = []
                for k in range(size):
                    perim.append(tp_to_id[(2 * r, 2 * (c + k) + 1)])            # top edge
                    perim.append(tp_to_id[(2 * (r + size), 2 * (c + k) + 1)])   # bottom edge
                    perim.append(tp_to_id[(2 * (r + k) + 1, 2 * c)])            # left edge
                    perim.append(tp_to_id[(2 * (r + k) + 1, 2 * (c + size))])   # right edge
                squares.append(perim)

    # Bitmask of squares broken by each toothpick
    covers: List[int] = [0] * len(toothpicks)
    for si, perim in enumerate(squares):
        bit = 1 << si
        for t in perim:
            covers[t] |= bit

    full_mask = (1 << len(squares)) - 1
    # memo[mask] = (min_removals, chosen_toothpick_id)
    memo: Dict[int, Tuple[int, int]] = {0: (0, -1)}

    def dp(mask: int) -> int:
        if mask in memo:
            return memo[mask][0]

        # Select the smallest-indexed unbroken square (always a 1x1 square while any remain)
        lsb = mask & -mask
        si = lsb.bit_length() - 1

        best_cost = 10**9
        best_tp = -1
        for t in squares[si]:
            next_mask = mask & ~covers[t]
            cost = 1 + dp(next_mask)
            if cost < best_cost:
                best_cost = cost
                best_tp = t

        memo[mask] = (best_cost, best_tp)
        return best_cost

    dp(full_mask)

    # Reconstruct the optimal toothpick set from the DP table
    removed: List[Toothpick] = []
    curr_mask = full_mask
    while curr_mask:
        _, chosen_tp = memo[curr_mask]
        removed.append(toothpicks[chosen_tp])
        curr_mask &= ~covers[chosen_tp]

    return removed
