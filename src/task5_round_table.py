"""Task 5 — King Arthur's Round Table.

Technique:
    Held-Karp bitmask dynamic programming.

Problem:
    Seat n > 2 knights in a circle so all adjacent knights are friends.
    The friendship graph is undirected and has minimum degree at least n/2.

Algorithm:
    Anchor the seating at knight 0. For each subset mask, dp[mask] stores
    the possible endpoints of a friendship path that starts at 0 and
    visits exactly that subset. Extend an endpoint only to an unvisited
    friend and record its predecessor for each new (mask, endpoint).
    At the full mask, select an endpoint that is friends with knight 0
    and reconstruct the seating by following predecessors.

Complexity:
    O(n^2 * 2^n) time to extend the subset paths and O(n * 2^n) space for
    reachable endpoints and their predecessors.
"""

from typing import Dict, List, Sequence, Tuple


def seatKnights(n: int, friends: Sequence[Sequence[bool]]) -> List[int]:
    """Return a valid circular seating that starts at knight zero.

    Args:
        n: Number of knights, greater than two.
        friends: Symmetric n-by-n Boolean adjacency matrix. A true entry
            means the two distinct knights are friends.

    Returns:
        A permutation of the zero-based knight indices. Every consecutive
        pair is friends, including the last and first knights.

    Raises:
        ValueError: n is too small, the matrix shape is invalid, or no seating
            exists for the supplied graph.
    """
    if n <= 2:
        raise ValueError(f"Number of knights n must be > 2, got {n}.")
    if len(friends) != n or any(len(row) != n for row in friends):
        raise ValueError("friends must be an n x n matrix.")

    # Precompute adjacency bitmask for each knight (excluding self-loops)
    adj_mask = [0] * n
    for i in range(n):
        mask = 0
        for j in range(n):
            if i != j and friends[i][j]:
                mask |= 1 << j
        adj_mask[i] = mask

    full_mask = (1 << n) - 1
    dp = [0] * (1 << n)
    parent: Dict[Tuple[int, int], int] = {}

    # Base case: start at knight 0
    dp[1] = 1

    # Bottom-up DP over subsets containing knight 0
    for mask in range(1, full_mask + 1, 2):  # step by 2 ensures bit 0 is always set
        reachable_ends = dp[mask]
        if reachable_ends == 0:
            continue

        unvisited = full_mask ^ mask
        # Iterate over set bits u in reachable_ends
        ends = reachable_ends
        while ends:
            lsb_u = ends & -ends
            u = lsb_u.bit_length() - 1
            ends ^= lsb_u

            # Candidate next knights v: unvisited friends of u
            candidates = adj_mask[u] & unvisited
            while candidates:
                lsb_v = candidates & -candidates
                v = lsb_v.bit_length() - 1
                candidates ^= lsb_v

                next_mask = mask | lsb_v
                if not (dp[next_mask] & lsb_v):
                    dp[next_mask] |= lsb_v
                    parent[(next_mask, v)] = u

    # Find an endpoint u in dp[full_mask] that is also friends with knight 0
    valid_last = dp[full_mask] & adj_mask[0]
    if valid_last == 0:
        raise ValueError("No valid circular seating exists for the given friendship graph.")

    last_knight = (valid_last & -valid_last).bit_length() - 1

    # Backtrack to reconstruct the circular seating
    seating: List[int] = []
    curr_mask = full_mask
    curr = last_knight
    while curr != 0:
        seating.append(curr)
        prev = parent[(curr_mask, curr)]
        curr_mask ^= 1 << curr
        curr = prev
    seating.append(0)
    seating.reverse()
    return seating
