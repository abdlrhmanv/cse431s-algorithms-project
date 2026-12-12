"""Task 5 — Round Table tests.

Check the seating on three connected friendship graphs, including the
friendship between the last knight and the first knight.
"""

import sys
import unittest
from pathlib import Path
from typing import List, Sequence, Tuple

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.task5_round_table import seatKnights


def make_friendship_matrix(n: int, edges: Sequence[Tuple[int, int]]) -> List[List[bool]]:
    """Build a symmetric adjacency matrix from undirected friendships."""
    friends = [[False] * n for _ in range(n)]
    for first, second in edges:
        friends[first][second] = friends[second][first] = True
    return friends


class RoundTableTests(unittest.TestCase):
    def assert_valid_seating(self, n: int, edges: Sequence[Tuple[int, int]]) -> None:
        """Check the input guarantee and replay the circular seating."""
        friends = make_friendship_matrix(n, edges)
        min_degree = min(sum(row) for row in friends)
        self.assertGreaterEqual(2 * min_degree, n)

        seating = seatKnights(n, friends)
        self.assertEqual(sorted(seating), list(range(n)))
        closed_seating = seating + [seating[0]]
        for first, second in zip(closed_seating, closed_seating[1:]):
            self.assertTrue(friends[first][second] and friends[second][first])

        print(f"Task 5: n={n}, friendships={len(edges)}, min degree={min_degree}")
        print(f"  Seating: {closed_seating}")

    def test_three_fully_connected_knights(self) -> None:
        self.assert_valid_seating(3, [(0, 1), (1, 2), (2, 0)])

    def test_six_knights_with_three_friends_each(self) -> None:
        edges = [(0, 1), (0, 2), (0, 5), (1, 2), (1, 3), (2, 4), (3, 4), (3, 5), (4, 5)]
        self.assert_valid_seating(6, edges)

    def test_ten_knights_with_five_friends_each(self) -> None:
        n = 10
        edges = {
            tuple(sorted((knight, (knight + offset) % n)))
            for knight in range(n)
            for offset in (1, 2, 5)
        }
        self.assert_valid_seating(n, sorted(edges))


if __name__ == "__main__":
    unittest.main(verbosity=2)
