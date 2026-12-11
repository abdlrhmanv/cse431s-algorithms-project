"""Task 7 — Poisoned Wine (Required Technique: Divide and Conquer).

Problem:
    - 1,000 wine barrels (0-based indices 0..999), exactly 1 is poisoned.
    - Poison causes death EXACTLY 30 days after tasting.
    - Feast is in 5 weeks (35 days).
    - Determine whether 'testers' testers can identify the poisoned barrel in
      time (specifically 10 testers and 8 testers), and construct both the
      testing schedule and decoder using Divide and Conquer.

Divide and Conquer Strategy (Multi-Way Recursive Partitioning):
    Because the feast is on Day 35 and poison acts in exactly 30 days, we have
    up to MAX_TASTING_DAYS = 5 tasting days: Days 0, 1, 2, 3, 4 (producing
    observable deaths on Days 30, 31, 32, 33, 34 — all strictly before the
    feast on Day 35).

    If we use d tasting days (1 <= d <= 5), each tester has B = d + 1 mutually
    exclusive observable outcomes:
      - Group 0: survives past Day 30 + (d - 1)  (does not drink from Group 0)
      - Group g (1 <= g <= d): dies on Day 30 + (g - 1) (drinks Group g on Day g - 1)

    With T testers, B-way Divide and Conquer can distinguish up to B^T barrels:
      - T = 10: d = 1 day (Day 0 only) -> B = 2 -> 2^10 = 1,024 >= 1,000 (Possible!)
                Binary Divide and Conquer (halving at each tester).
      - T = 8:  d = 1 day is insufficient (2^8 = 256 < 1,000),
                BUT d = 2 days (Days 0 & 1, results by Day 31) -> B = 3 ->
                3^8 = 6,561 >= 1,000 (Possible! Ternary Divide and Conquer).
      - T <= 3: Even with all 5 tasting days (B = 6), 6^3 = 216 < 1,000 (Impossible!).

    Schedule Construction (Divide and Conquer):
        assign(lo, hi, tester_idx) partitions [lo, hi] into B nearly-equal
        contiguous sub-intervals [s_0, e_0], ..., [s_{B-1}, e_{B-1}].
        For g = 1..d, tester 'tester_idx' tastes all barrels in [s_g, e_g] on
        Day (g - 1). Then recursively conquer each sub-interval with tester_idx + 1.

    Decoder (Divide and Conquer):
        Given outcomes[t] = death_day (30..30+d-1) or None (survived):
        Starting with [lo, hi] = [0, 999], for each tester t = 0..T-1, compute
        the exact same B-way partition of [lo, hi] and select the sub-interval
        matching outcomes[t]. After T divisions, lo == hi is the poisoned barrel!

Time Complexity:
    - Schedule construction: O(N * T) where N = 1,000 barrels, T = testers.
    - Decoder:               O(T * B) = O(T) per query (since B <= 6).
Space Complexity:
    - Schedule storage:      O(N * T) worst-case across all tester-day lists.
    - Decoder:               O(1) auxiliary space.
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
    """Design a Divide-and-Conquer wine testing schedule and decoder for 1,000 barrels.

    Args:
        testers: Number of available wine testers.

    Returns:
        A tuple (possible, schedule, decoder):
            - possible: True if 'testers' can identify the poisoned barrel before
              the Day 35 feast, False otherwise.
            - schedule: Nested dict schedule[tester_id][day] -> list of barrel IDs
              (0-based), or None if impossible.
            - decoder: Function taking outcomes[0..testers-1] (death day int or
              None if survived) and returning the 0-based poisoned barrel index,
              or None if impossible.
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
        """
        if len(outcomes) != testers:
            raise ValueError(f"Expected {testers} outcomes, got {len(outcomes)}.")

        lo, hi = 0, TOTAL_BARRELS - 1
        for t in range(testers):
            if lo == hi:
                break
            intervals = _partition_range(lo, hi, branching)
            death_day = outcomes[t]
            if death_day is None:
                group = 0
            else:
                group = death_day - POISON_DELAY_DAYS + 1
                if not (1 <= group < branching):
                    raise ValueError(
                        f"Invalid death day {death_day} for {days_needed} tasting day(s)."
                    )
            lo, hi = intervals[group]

        return lo

    return True, schedule, decoder
