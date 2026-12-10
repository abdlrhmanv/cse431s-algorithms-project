"""Task 3 — Security Switches (Required Technique: Decrease and Conquer).

A row of n security switches (0-based indices 0..n-1, left to right) starts
all ON.
Rules:
    - The rightmost switch (index n - 1) may be toggled at any time.
    - Switch i (0 <= i < n - 1) may be toggled ONLY when switch (i + 1) is ON
      and all switches (i + 2 .. n - 1) are OFF.
    - Only one switch may be toggled per move.

Decrease and Conquer Recurrence (Chinese Rings / Baguenaudier):
    To turn off the rightmost k switches (starting at index start = n - k):
      - k == 0: do nothing.
      - k == 1: toggle (n - 1).
      - k == 2: toggle (n - 2), then toggle (n - 1).
      - k >= 3:
          1. turnOff(k - 2)  -> switches [n-k+2 .. n-1] become OFF, (n-k+1) stays ON.
          2. toggle(n - k)   -> legally turns switch (n - k) OFF.
          3. turnOn(k - 2)   -> restores switches [n-k+2 .. n-1] to ON.
          4. turnOff(k - 1)  -> recursively turns off the remaining (k - 1) switches.

Move Count Recurrence:
    M(0) = 0, M(1) = 1, M(2) = 2,
    M(k) = M(k - 1) + 2 * M(k - 2) + 1 = floor((2^(k + 1) - 1) / 3).

Time Complexity:  Theta(2^n)
Space Complexity: Theta(2^n) for the output toggle list (O(n) recursion stack).
"""

from typing import List, Tuple


def turnOffSwitches(n: int) -> Tuple[int, List[int]]:
    """Turn off all n security switches in the minimum number of moves.

    Args:
        n: Number of security switches (n >= 0).

    Returns:
        A tuple (minMoves, toggles):
            - minMoves: Minimum number of single-switch toggles required.
            - toggles: Exact sequence of 0-based switch indices toggled.
    """
    if n < 0:
        raise ValueError(f"Number of switches n must be non-negative, got {n}.")

    toggles: List[int] = []

    def turn_off(k: int) -> None:
        """Turn off the rightmost k switches (indices n-k .. n-1), assuming all k are ON."""
        if k <= 0:
            return
        if k == 1:
            toggles.append(n - 1)
            return
        if k == 2:
            toggles.append(n - 2)
            toggles.append(n - 1)
            return
        turn_off(k - 2)
        toggles.append(n - k)
        turn_on(k - 2)
        turn_off(k - 1)

    def turn_on(k: int) -> None:
        """Turn on the rightmost k switches (indices n-k .. n-1), assuming all k are OFF."""
        if k <= 0:
            return
        if k == 1:
            toggles.append(n - 1)
            return
        if k == 2:
            toggles.append(n - 1)
            toggles.append(n - 2)
            return
        turn_on(k - 1)
        turn_off(k - 2)
        toggles.append(n - k)
        turn_on(k - 2)

    turn_off(n)
    return len(toggles), toggles
