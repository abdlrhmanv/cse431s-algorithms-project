"""Task 3 — Security Switches.

Technique:
    Decrease and conquer.

Problem:
    Turn all switches off using the fewest moves. The rightmost switch can
    flip freely. Another switch can flip only when its immediate right
    neighbor is on and all switches farther right are off.

Algorithm:
    To turn off the rightmost k switches with k >= 3, turn off the last
    k - 2, flip switch n - k, restore the last k - 2, then turn off the
    remaining k - 1. Turning switches on reverses the corresponding
    sequence. For two switches the leftmost flips first when turning off.

    The move count satisfies M(0) = 0, M(1) = 1, M(2) = 2 and
    M(k) = M(k - 1) + 2 * M(k - 2) + 1 for k >= 3.
    Its closed form is floor((2^(k + 1) - 1) / 3).

Complexity:
    Theta(2^n) time and output space, with O(n) additional stack space.
"""

from typing import List, Tuple


def turnOffSwitches(n: int) -> Tuple[int, List[int]]:
    """Return the shortest legal move sequence from all on to all off.

    Args:
        n: Number of switches, numbered from zero at the left.

    Returns:
        (minMoves, toggles), where toggles lists the zero-based indices to
        flip in order. Each occurrence flips one switch.

    Raises:
        ValueError: n is negative.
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
