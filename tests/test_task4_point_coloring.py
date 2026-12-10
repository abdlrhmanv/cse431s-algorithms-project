"""Task 4 — Point Coloring tests (Iterative Improvement).

Each case calls ``colorPoints(n, points)`` for ``n`` distinct 2D integer
coordinates. The solver returns a list of ``n`` characters (``'B'`` or
``'W'``) such that on every horizontal line (constant ``y``) and every
vertical line (constant ``x``), the counts of ``'B'`` and ``'W'`` differ
by at most 1.

Test cases
    Points   Description
    0        Empty input returns an empty coloring
    1        Single point with negative coordinates
    2        Two collinear points on the same vertical line
    6        Six points on a 3 x 3 grid
    11       Eleven points spanning lines with both odd and even counts
    16       Full 4 x 4 grid with negative and positive coordinates
    Mismatch ``n != len(points)`` raises ``ValueError``

Run from the repository root with
    python3 -m unittest -v tests.test_task4_point_coloring
"""

from collections import Counter
from typing import Dict, Sequence
import unittest

from src.task4_point_coloring import Point, colorPoints


class PointColoringTests(unittest.TestCase):
    def assert_valid_coloring(self, n: int, points: Sequence[Point]) -> None:
        """Verify length, color values, and horizontal/vertical balance."""
        colors = colorPoints(n, points)

        self.assertEqual(len(colors), n)
        for color in colors:
            self.assertIn(color, ("B", "W"))

        x_counts: Dict[int, Counter] = {}
        y_counts: Dict[int, Counter] = {}
        for (x, y), color in zip(points, colors):
            x_counts.setdefault(x, Counter())[color] += 1
            y_counts.setdefault(y, Counter())[color] += 1

        for x, counts in x_counts.items():
            self.assertLessEqual(
                abs(counts["B"] - counts["W"]),
                1,
                f"Vertical line x={x} is imbalanced: {counts}",
            )
        for y, counts in y_counts.items():
            self.assertLessEqual(
                abs(counts["B"] - counts["W"]),
                1,
                f"Horizontal line y={y} is imbalanced: {counts}",
            )

    def test_empty_points_returns_empty_list(self) -> None:
        self.assertEqual(colorPoints(0, []), [])

    def test_single_point(self) -> None:
        self.assert_valid_coloring(1, [(3, -4)])

    def test_two_collinear_points(self) -> None:
        self.assert_valid_coloring(2, [(0, 0), (0, 5)])

    def test_six_points_on_3x3_grid(self) -> None:
        points = [(0, 0), (0, 1), (1, 0), (1, 2), (2, 1), (2, 2)]
        self.assert_valid_coloring(len(points), points)

    def test_eleven_points_with_odd_and_even_lines(self) -> None:
        points = [
            (0, 0), (0, 1), (0, 2),
            (1, 0), (1, 1), (1, 3),
            (2, 1), (2, 2), (2, 3),
            (3, 0), (3, 2),
        ]
        self.assert_valid_coloring(len(points), points)

    def test_4x4_grid_with_negative_coordinates(self) -> None:
        points = [(x, y) for x in (-2, -1, 0, 5) for y in (-3, 0, 2, 7)]
        self.assert_valid_coloring(len(points), points)

    def test_mismatched_point_count_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            colorPoints(3, [(0, 0), (1, 1)])
