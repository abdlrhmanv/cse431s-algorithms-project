"""Test Runner for Task 6 — Killing Squares (Dynamic Programming).

Executes test cases for breakAllSquares, validates every output with an
independent verifier, and prints formatted results.
"""

import os
import sys
from typing import List, Tuple

# Ensure project root is on sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src import breakAllSquares


# ---------------------------------------------------------------------------
# Independent Verifier for Task 6
# ---------------------------------------------------------------------------

def verify_killing_squares(n: int, removed: List[Tuple[int, int]], expected_opt: int) -> None:
    assert len(removed) == expected_opt, f"Expected optimal {expected_opt}, got {len(removed)}"
    removed_set = set(removed)
    assert len(removed_set) == len(removed), "Duplicate toothpicks in output"
    # Verify every square of every size 1..n has at least one removed perimeter toothpick
    for size in range(1, n + 1):
        for r in range(n - size + 1):
            for c in range(n - size + 1):
                perim = []
                for k in range(size):
                    perim.append((2 * r, 2 * (c + k) + 1))
                    perim.append((2 * (r + size), 2 * (c + k) + 1))
                    perim.append((2 * (r + k) + 1, 2 * c))
                    perim.append((2 * (r + k) + 1, 2 * (c + size)))
                assert any(tp in removed_set for tp in perim), (
                    f"Square size={size} at ({r},{c}) is still intact!"
                )


# ---------------------------------------------------------------------------
# Main Test Runner for Task 6
# ---------------------------------------------------------------------------

def banner(title: str) -> None:
    print("\n" + "=" * 78)
    print(f"  {title}")
    print("=" * 78)


def run_task6() -> None:
    passed = 0

    banner("TASK 6 — Killing Squares (Dynamic Programming)")
    t6_cases = [
        ("Case 1 (Base: 1x1 grid)", 1, 1),
        ("Case 2 (Standard: 2x2 grid)", 2, 3),
        ("Case 3 (Standard: 3x3 grid)", 3, 6),
        ("Case 4 (Complex/Boundary: 4x4 grid)", 4, 9),
    ]
    for label, n, expected_opt in t6_cases:
        removed = breakAllSquares(n)
        verify_killing_squares(n, removed, expected_opt)
        print(f"  {label}")
        print(f"    Input : n={n}")
        print(f"    Output: count={len(removed)}, removedToothpicks={removed}  [PASS]")
        passed += 1

    print("\n" + "=" * 78)
    print(f"  ALL {passed} TASK 6 TEST CASES PASSED WITH INDEPENDENT VERIFICATION!")
    print("=" * 78)


if __name__ == "__main__":
    run_task6()
