"""Task 7 — Poisoned Wine.

Technique:
    Multiway divide and conquer.

Problem:
    In the scheduling puzzle, identify one unknown barrel among 1,000
    from delayed outcomes by the day-35 deadline.

Algorithm:
    A schedule with d days has d + 1 outcomes per tester, including no
    signal. Choose the smallest d whose outcome capacity covers all barrel
    IDs. Recursively split the current interval into d + 1 groups at
    each level. The decoder applies the same partitions in order and
    follows the group indicated by each outcome. Empty groups identify
    inconsistent outcomes. Ten testers need one day and eight need two
    under the puzzle assumptions.

Complexity:
    For N barrels and T testers, construction takes O(N * T) time and
    schedule space with a fixed maximum number of outcomes per tester.
    Each decode takes O(T) time and O(1) auxiliary space.
"""

from typing import Callable, Dict, List, Optional, Sequence, Tuple

TOTAL_BARRELS = 1000
POISON_DELAY_DAYS = 30
FEAST_DAY = 35
MAX_TASTING_DAYS = FEAST_DAY - POISON_DELAY_DAYS  # 5 tasting days: Day 0..Day 4

# schedule[tester_id][day] = list of barrel indices tasted by tester_id on 'day'
Schedule = Dict[int, Dict[int, List[int]]]
Decoder = Callable[[Sequence[Optional[int]]], int]


def _partition_range(lo: int, hi: int, parts: int) -> List[Tuple[int, int]]:
    """Split inclusive interval [lo, hi] into 'parts' nearly-equal sub-intervals."""
    length = hi - lo + 1
    base, rem = divmod(length, parts)
    intervals: List[Tuple[int, int]] = []
    curr = lo
    for g in range(parts):
        size = base + (1 if g < rem else 0)
        if size > 0:
            intervals.append((curr, curr + size - 1))
        else:
            intervals.append((curr, curr - 1))  # empty sub-interval
        curr += size
    return intervals


def designWineTests(
    testers: int,
) -> Tuple[bool, Optional[Schedule], Optional[Decoder]]:
    """Build a schedule and decoder for the 1,000-barrel puzzle.

    Args:
        testers: Number of available testers.

    Returns:
        (possible, schedule, decoder). The schedule maps zero-based tester
    indices to dictionaries keyed by zero-based days. The decoder accepts
    one outcome per tester, either an integer day or None, and returns a
        zero-based barrel index. If capacity is insufficient, both the schedule
        and decoder are None.
    """
    if testers <= 0:
        return False, None, None

    # Find the minimum number of tasting days d in 1..MAX_TASTING_DAYS such that (d + 1)^T >= 1000
    days_needed = None
    for d in range(1, MAX_TASTING_DAYS + 1):
        if (d + 1) ** testers >= TOTAL_BARRELS:
            days_needed = d
            break

    if days_needed is None:
        return False, None, None

    branching = days_needed + 1  # B = d + 1 outcomes per tester

    # Initialize schedule: tester_id -> {day -> [barrel_ids]}
    schedule: Schedule = {
        t: {day: [] for day in range(days_needed)} for t in range(testers)
    }

    def build_schedule(lo: int, hi: int, tester_idx: int) -> None:
        """Recursively divide [lo, hi] into B parts and assign tester_idx."""
        if lo >= hi or tester_idx >= testers:
            return
        intervals = _partition_range(lo, hi, branching)
        for g, (sub_lo, sub_hi) in enumerate(intervals):
            if sub_lo > sub_hi:
                continue
            # Group 0 is NOT tasted by tester_idx (represents 'survives').
            # Group g >= 1 is tasted on Day (g - 1) (represents 'dies on Day 30 + g - 1').
            if g >= 1:
                schedule[tester_idx][g - 1].extend(range(sub_lo, sub_hi + 1))
            # Conquer each sub-range with the remaining testers
            build_schedule(sub_lo, sub_hi, tester_idx + 1)

    build_schedule(0, TOTAL_BARRELS - 1, 0)

    def decoder(outcomes: Sequence[Optional[int]]) -> int:
        """Identify the poisoned barrel via B-way Divide and Conquer narrowing.

        Args:
            outcomes: Sequence of length 'testers'. Entry t is the day tester t
                      died (30 .. 30 + days_needed - 1) or None if tester t survived.

        Returns:
            The 0-based index (0..999) of the poisoned barrel.

        Raises:
            ValueError: The outcomes do not match any barrel in the schedule.
        """
        if len(outcomes) != testers:
            raise ValueError(f"Expected {testers} outcomes, got {len(outcomes)}.")

        lo, hi = 0, TOTAL_BARRELS - 1
        for tester_idx, death_day in enumerate(outcomes):
            intervals = _partition_range(lo, hi, branching)
            if death_day is None:
                group = 0
            else:
                group = death_day - POISON_DELAY_DAYS + 1
                if not (1 <= group < branching):
                    raise ValueError(
                        f"Invalid death day {death_day} for {days_needed} tasting day(s)."
                    )
            lo, hi = intervals[group]
            if lo > hi:
                raise ValueError(f"No barrel matches the outcomes through tester {tester_idx}.")

        return lo

    return True, schedule, decoder
