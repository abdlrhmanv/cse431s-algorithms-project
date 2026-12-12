"""Task 7 — Poisoned Wine tests.

Verify every barrel ID for the solvable tester counts and check that
insufficient capacity and inconsistent outcomes are handled.
"""

import sys
import unittest
from pathlib import Path
from typing import List, Optional

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.task7_poisoned_wine import (
    POISON_DELAY_DAYS,
    TOTAL_BARRELS,
    Schedule,
    _partition_range,
    designWineTests,
)


def simulate_outcomes(schedule: Schedule, barrel: int) -> List[Optional[int]]:
    """Read each tester's simulated outcome directly from the schedule."""
    outcomes = []
    for tester in range(len(schedule)):
        outcome = next(
            (POISON_DELAY_DAYS + day for day, barrels in schedule[tester].items() if barrel in barrels),
            None,
        )
        outcomes.append(outcome)
    return outcomes


def print_decoding_trace(outcomes: List[Optional[int]], branching: int, barrel: int) -> None:
    """Show how the example narrows the candidate interval for the demo."""
    print(f"  Start: [0 .. {TOTAL_BARRELS - 1}]")
    lo, hi = 0, TOTAL_BARRELS - 1
    for tester, outcome in enumerate(outcomes):
        if lo == hi:
            break
        intervals = _partition_range(lo, hi, branching)
        group = 0 if outcome is None else outcome - POISON_DELAY_DAYS + 1
        lo, hi = intervals[group]
        print(f"  Tester {tester}, outcome={outcome}: [{lo} .. {hi}]")
    print(f"  Decoded barrel: {barrel}")


class PoisonedWineTests(unittest.TestCase):
    def assert_decodes_all_barrels(self, testers: int, expected_days: int) -> None:
        """Generate the schedule and decode all 1,000 simulated outcomes."""
        possible, schedule, decoder = designWineTests(testers)
        self.assertTrue(possible)
        self.assertIsNotNone(schedule)
        self.assertIsNotNone(decoder)
        self.assertEqual(len(schedule[0]), expected_days)

        for barrel in range(TOTAL_BARRELS):
            self.assertEqual(decoder(simulate_outcomes(schedule, barrel)), barrel)

        example = 412
        outcomes = simulate_outcomes(schedule, example)
        decoded = decoder(outcomes)
        print(f"Task 7: {testers} testers, {expected_days} day(s), {TOTAL_BARRELS} barrels verified")
        print(f"  Example: outcomes={outcomes}, decoded={decoded}")
        if testers == 8:
            print_decoding_trace(outcomes, expected_days + 1, decoded)

    def test_ten_testers_need_one_day(self) -> None:
        self.assert_decodes_all_barrels(10, 1)

    def test_eight_testers_need_two_days(self) -> None:
        self.assert_decodes_all_barrels(8, 2)

    def test_four_testers_need_five_days(self) -> None:
        self.assert_decodes_all_barrels(4, 5)

    def test_three_testers_have_insufficient_capacity(self) -> None:
        self.assertEqual(designWineTests(3), (False, None, None))

    def test_decoder_rejects_empty_candidate_interval(self) -> None:
        possible, _, decoder = designWineTests(4)
        self.assertTrue(possible)
        self.assertIsNotNone(decoder)
        with self.assertRaises(ValueError):
            decoder([34] * 4)

    def test_decoder_rejects_contradictory_outcome_after_singleton(self) -> None:
        possible, schedule, decoder = designWineTests(8)
        self.assertTrue(possible)
        self.assertIsNotNone(schedule)
        self.assertIsNotNone(decoder)
        outcomes = simulate_outcomes(schedule, barrel=412)
        self.assertIsNone(outcomes[-1])
        outcomes[-1] = 31
        with self.assertRaises(ValueError):
            decoder(outcomes)


if __name__ == "__main__":
    unittest.main(verbosity=2)
