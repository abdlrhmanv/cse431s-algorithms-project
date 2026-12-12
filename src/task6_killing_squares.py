"""Task 6 — Killing Squares.

Technique:
    Top-down bitmask dynamic programming with memoization.

Problem:
    Remove the fewest toothpicks from an n-by-n grid so every axis-aligned
    square, including squares larger than one cell, has a broken perimeter.

Algorithm:
    Enumerate all M = n(n + 1)(2n + 1) / 6 squares and record the squares
    each toothpick breaks. The DP state is a mask of intact squares. Any
    solution must remove a toothpick from the perimeter of the first intact
    square. Try each perimeter toothpick, clear the corresponding bits,
    and memoize the cheapest choice. Use those choices to reconstruct the
    answer. The first five minimum counts are 1, 3, 6, 9, and 14.

Complexity:
    Enumerating all perimeters takes O(n^4) time and space. With K reachable
    masks, the DP takes O(n * K) mask operations and O(K) memo entries.
    The running time grows quickly with n.
"""

from typing import Dict, List, Tuple

Toothpick = Tuple[int, int]


def breakAllSquares(n: int) -> List[Toothpick]:
    """Return a minimum set of toothpicks that breaks every square.

    Args:
        n: Grid dimension, at least one.

    Returns:
        List of removed toothpicks as zero-based coordinates in a (2n + 1)
        lattice. A horizontal toothpick is (2*r, 2*c + 1). A vertical one is
        (2*r + 1, 2*c).

    Raises:
        ValueError: n is less than one.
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
