"""
Task 5 - King Arthur's Round Table: test file.
Place this file inside the repo's tests/ folder, then run from the repo root:
    py tests/test_task5.py
"""
import os
import sys
from typing import List, Sequence, Tuple

# Make the repo root importable (this file lives in tests/)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.task5_round_table import seatKnights


def make_friendship_matrix(n: int, edges: Sequence[Tuple[int, int]]) -> List[List[bool]]:
    f = [[False] * n for _ in range(n)]
    for u, v in edges:
        f[u][v] = f[v][u] = True
    return f


def min_degree(f: Sequence[Sequence[bool]]) -> int:
    return min(sum(row) for row in f)


def verify_round_table(n: int, friends: Sequence[Sequence[bool]], seating: List[int]) -> None:
    assert len(seating) == n
    assert sorted(seating) == list(range(n)), "Seating must be a permutation of 0..n-1"
    for i in range(n):
        u, v = seating[i], seating[(i + 1) % n]
        assert friends[u][v] and friends[v][u], f"Adjacent knights {u} and {v} are not friends"


# Case 1: n=3, complete graph K3
edges3 = [(0, 1), (1, 2), (2, 0)]

# Case 2: n=6, every knight has exactly 3 friends
edges6 = [(0, 1), (0, 2), (0, 5), (1, 2), (1, 3), (2, 4), (3, 4), (3, 5), (4, 5)]

# Case 3: n=10, every knight has exactly 5 friends (FIXED: no "if i < j",
# a set removes duplicate edges instead, so wrap-around friendships are kept)
edge_set = set()
for i in range(10):
    for step in (1, 2, 5):
        j = (i + step) % 10
        edge_set.add((min(i, j), max(i, j)))
edges10 = sorted(edge_set)

cases = [
    ("Case 1 (Base: n=3 knights, K3)", 3, make_friendship_matrix(3, edges3)),
    ("Case 2 (Standard: n=6 knights, min deg=3)", 6, make_friendship_matrix(6, edges6)),
    ("Case 3 (Complex: n=10 knights, min deg=5)", 10, make_friendship_matrix(10, edges10)),
]

print("=" * 70)
print("  TASK 5 - King Arthur's Round Table (Dynamic Programming)")
print("=" * 70)
for label, n, fmat in cases:
    # The graph itself must satisfy Dirac's condition: every knight has >= n/2 friends
    assert 2 * min_degree(fmat) >= n, f"{label}: graph does not satisfy min degree >= n/2"
    seating = seatKnights(n, fmat)
    verify_round_table(n, fmat, seating)
    print(f"  {label}")
    print(f"    Input : n={n}, friendships={sum(map(sum, fmat)) // 2}, min degree={min_degree(fmat)}")
    print(f"    Output: seating={seating} (circular: {seating + [seating[0]]})  [PASS]")
print("=" * 70)
print("  ALL 3 TASK 5 CASES PASSED")
print("=" * 70)
