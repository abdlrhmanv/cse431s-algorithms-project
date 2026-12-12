"""Task 1 — Coin Removal.

Technique:
    Greedy.

Problem:
    Remove heads-up coins until the row is empty. Each removal flips any
    original neighbor still present. A removed coin leaves a gap.

Algorithm:
    A nonempty row is solvable exactly when its initial head count is odd.
    Scan left to right and remove the first head in the remaining segment.
    The coins skipped on its left are tails and become heads one at a time,
    so remove them from right to left. The flip on the right leaves a
    nonempty remaining suffix with an odd head count. Repeat on that suffix.

Complexity:
    O(n) time and O(n) space. Each index is visited a constant number of
    times, and the algorithm stores the coin states and removal order.
"""

from typing import List, Sequence, Tuple


def removeCoins(n: int, coins: Sequence[str]) -> Tuple[bool, List[int]]:
    """Find whether the whole coin row can be cleared.

    Args:
        n: Number of coins.
        coins: Sequence of n characters, H for heads and T for tails.
            Lowercase letters are also accepted.

    Returns:
        (possible, flips), where flips is the legal sequence of zero-based
        removal indices, or an empty list if the row is impossible to clear.
        The empty row returns (True, []).

    Raises:
        ValueError: The length differs from n or a coin has an invalid face.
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
