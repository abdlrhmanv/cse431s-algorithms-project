"""Task 5 — King Arthur's Round Table (Required Technique: Dynamic Programming).

Seat n > 2 knights around a circular table so that every pair of adjacent
knights are friends. Friendship is mutual (symmetric adjacency matrix), and
every knight has at least n/2 friends (Dirac's theorem guarantees a Hamiltonian
cycle always exists).

Dynamic Programming Formulation (Held-Karp Bitmask DP):
    Fix knight 0 as the anchor of the circular seating (eliminating rotational
    symmetry).
    State:
        dp[mask] = bitmask of knights u in 'mask' such that there exists a
                   valid friendship path starting at 0, visiting the exact
                   subset of knights in 'mask', and ending at u.
        parent[(mask, u)] = predecessor knight immediately before u on such a path.
    Base Case:
        dp[1 << 0] = (1 << 0)   (path [0])
    Transition:
        For each mask containing bit 0, and each reachable endpoint u in dp[mask]:
            For each unvisited friend v (friends[u][v] == True and v not in mask):
                next_mask = mask | (1 << v)
                if not (dp[next_mask] & (1 << v)):
                    dp[next_mask] |= (1 << v)
                    parent[(next_mask, v)] = u
    Goal:
        With full_mask = (1 << n) - 1, find any u != 0 in dp[full_mask] such
        that friends[u][0] is True (closing the circular table), and backtrack
        using parent pointers to reconstruct the seating.

Time Complexity:  O(n^2 * 2^n)
Space Complexity: O(n * 2^n)
"""

from typing import Dict, List, Sequence, Tuple


def seatKnights(n: int, friends: Sequence[Sequence[bool]]) -> List[int]:
    """Find a valid circular seating for n knights using Held-Karp Dynamic Programming.

    Args:
        n: Number of knights (n > 2).
        friends: n x n symmetric boolean matrix where friends[i][j] is True iff
                 knight i and knight j are friends.

    Returns:
        A list of n knight indices (0..n-1) in circular seating order such that
        friends[seating[k]][seating[(k + 1) % n]] is True for all 0 <= k < n.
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
