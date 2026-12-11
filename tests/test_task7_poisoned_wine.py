"""Standalone Test Suite & Live Demo Runner for Task 7 — Poisoned Wine (Divide and Conquer).

Run directly:
    python tests/test_task7_poisoned_wine.py
"""

import os
import sys
from typing import List, Optional

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.task7_poisoned_wine import (
    POISON_DELAY_DAYS,
    TOTAL_BARRELS,
    _partition_range,
    designWineTests,
)


def simulate_outcomes(testers: int, schedule, poisoned_barrel: int) -> List[Optional[int]]:
    """Simulate death days (or None if survived) for a given poisoned barrel."""
    days_used = len(schedule[0])
    outcomes: List[Optional[int]] = []
    for t in range(testers):
        death_day: Optional[int] = None
        for day in range(days_used):
            if poisoned_barrel in schedule[t][day]:
                death_day = POISON_DELAY_DAYS + day
                break
        outcomes.append(death_day)
    return outcomes


def verify_all_barrels(testers: int, expected_possible: bool) -> None:
    possible, schedule, decoder = designWineTests(testers)
    assert possible == expected_possible, f"Expected possible={expected_possible}, got {possible}"

    if not possible:
        assert schedule is None and decoder is None
        print(f"  Input : testers={testers} (1,000 barrels, 30-day poison, 35-day feast)")
        print("  Output: possible=False, schedule=None, decoder=None  [PASS]\n")
        return

    assert schedule is not None and decoder is not None
    days_used = len(schedule[0])
    branching = days_used + 1

    # Exhaustively test all 1,000 possible poisoned barrels
    for barrel in range(TOTAL_BARRELS):
        outcomes = simulate_outcomes(testers, schedule, barrel)
        decoded = decoder(outcomes)
        assert decoded == barrel, f"Mismatch for barrel {barrel}: decoded {decoded}"

    # Also show a concrete trace for Barrel 412
    sample_barrel = 412
    sample_outcomes = simulate_outcomes(testers, schedule, sample_barrel)
    sample_decoded = decoder(sample_outcomes)

    print(f"  Input : testers={testers} (1,000 barrels, 30-day poison, 35-day feast)")
    print(
        f"  Output: possible=True, tasting_days={days_used}, branching_factor={branching}, "
        f"capacity={branching}^{testers}={branching**testers}"
    )
    print(f"  Sample: poisoned={sample_barrel} -> outcomes={sample_outcomes} -> decoded={sample_decoded}")
    print(f"  Verify: 1000/1000 barrels decoded with 100% accuracy  [PASS]\n")


def print_funnel_trace_8_testers(target_barrel: int = 412) -> None:
    """Print the step-by-step Divide-and-Conquer narrowing trace (matches Slide 15)."""
    possible, schedule, decoder = designWineTests(8)
    assert possible and schedule is not None and decoder is not None
    outcomes = simulate_outcomes(8, schedule, target_barrel)
    branching = len(schedule[0]) + 1

    print("-" * 74)
    print(f"  Divide & Conquer Decoding Funnel (8 Testers, Poisoned Barrel = {target_barrel})")
    print("-" * 74)
    lo, hi = 0, TOTAL_BARRELS - 1
    print(f"  Start : [{lo} .. {hi}] ({hi - lo + 1} barrels)")
    for t in range(8):
        if lo == hi:
            break
        intervals = _partition_range(lo, hi, branching)
        death_day = outcomes[t]
        group = 0 if death_day is None else (death_day - POISON_DELAY_DAYS + 1)
        lo, hi = intervals[group]
        status = "Survive" if death_day is None else f"Day {death_day}"
        print(f"  T{t} -> {status:<7} (Grp {group}) : [{lo} .. {hi}] ({hi - lo + 1} barrels)")
    print(f"  Result: Decoded Barrel = {decoder(outcomes)}  [PASS]\n")


def main() -> None:
    print("=" * 74)
    print("  TASK 7 — Poisoned Wine (Divide and Conquer) — Automated Tests")
    print("=" * 74 + "\n")

    print("Case 1 (Required: 10 testers, 1 tasting day -> 2^10 = 1,024)")
    verify_all_barrels(10, expected_possible=True)

    print("Case 2 (Required: 8 testers, 2 tasting days -> 3^8 = 6,561)")
    verify_all_barrels(8, expected_possible=True)

    print("Case 3 (Boundary: 4 testers, 5 tasting days -> 6^4 = 1,296)")
    verify_all_barrels(4, expected_possible=True)

    print("Case 4 (Impossible: 3 testers, max 5 days -> 6^3 = 216 < 1,000)")
    verify_all_barrels(3, expected_possible=False)

    print_funnel_trace_8_testers(412)

    print("=" * 74)
    print("  ALL TASK 7 TESTS PASSED!")
    print("=" * 74)


if __name__ == "__main__":
    main()
