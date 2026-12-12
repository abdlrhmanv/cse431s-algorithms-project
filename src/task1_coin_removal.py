"""Task 1 — Coin Removal (Required Technique: Greedy).

A line of n coins lies on a table, each showing heads ('H') or tails ('T').
A move removes any heads-up coin and flips its original immediate neighbors
(if still present). Removing a coin does not close the gap.

Greedy Theorem:
    A non-empty line of coins can be completely cleared if and only if it
    contains an ODD number of heads ('H'). (An empty line n == 0 is trivially
    cleared with 0 moves.)

Greedy Strategy:
    Scan left-to-right for the leftmost remaining heads-up coin at index i.
    Every remaining coin to its left in the current segment [left_bound, i - 1]
    must be 'T'. Removing coin i flips coin (i - 1) to 'H' (triggering an
    immediate right-to-left greedy cascade i - 1, i - 2, ..., left_bound) and
    flips coin (i + 1) while preserving the odd-parity invariant on the remaining
    suffix [i + 1, n - 1].

Time Complexity:  O(n)
Space Complexity: O(n)
"""

from typing import List, Sequence, Tuple


def removeCoins(n: int, coins: Sequence[str]) -> Tuple[bool, List[int]]:
    """Determine if a line of coins can be cleared and return a 0-based removal order.

    Args:
        n: Number of coins.
        coins: Sequence of 'H' (heads) and 'T' (tails) of length n.

    Returns:
        A tuple (possible, flips):
            - possible: True if all coins can be removed, False otherwise.
            - flips: List of 0-based coin indices removed in order (empty if impossible).
    """
    if n != len(coins):
        raise ValueError(f"Expected {n} coins, got {len(coins)}.")
    if n == 0:
        return True, []

    state = [c.upper() for c in coins]
    if any(c not in ("H", "T") for c in state):
        raise ValueError("All coins must be 'H' or 'T'.")

    # Necessary and sufficient condition: odd number of heads-up coins
    heads_count = sum(1 for c in state if c == "H")
    if heads_count % 2 == 0:
        return False, []

    flips: List[int] = []
    left_bound = 0  # Leftmost unremoved coin index

    for i in range(n):
        if state[i] == "H":
            # Greedy choice: remove the leftmost 'H' coin
            flips.append(i)
            # Flip right neighbor if within bounds
            if i + 1 < n:
                state[i + 1] = "T" if state[i + 1] == "H" else "H"
            # Left neighbor (i - 1) was 'T' and flips to 'H'; cascade right-to-left
            for j in range(i - 1, left_bound - 1, -1):
                flips.append(j)
            left_bound = i + 1

    if len(flips) != n:
        return False, []
    return True, flips
