"""Task 3 — Security Switches tests (Decrease and Conquer).

Each case calls ``turnOffSwitches(n)`` for a row of ``n`` switches that start
on and are indexed from zero, left to right. The solver returns the minimum
move count and a sequence of switch indices to toggle.

Test cases
    Switches   Expected minimum moves
    1           1 (rightmost switch only)
    3           5
    5          21

The tests check the expected minimum and replay the returned sequence. The
rightmost switch may toggle at any time. Every other switch may toggle only
when its immediate right neighbor is on and all switches farther right are
off. The replay checks these rules before each move and verifies that every
switch ends off.

Run from the repository root with
    python3 -m unittest -v tests.test_task3_security_switches
"""

import unittest

from src.task3_security_switches import turnOffSwitches


class SecuritySwitchTests(unittest.TestCase):
    def assert_valid_shutdown(self, n: int, expected_moves: int) -> None:
        """Check the move count and replay each toggle against the rules."""
        min_moves, toggles = turnOffSwitches(n)

        self.assertEqual(min_moves, expected_moves)
        self.assertEqual(len(toggles), expected_moves)
        state = [True] * n

        for move, index in enumerate(toggles, start=1):
            self.assertTrue(0 <= index < n, f"Move {move}: invalid index {index}")
            if index < n - 1:
                self.assertTrue(state[index + 1], f"Move {move}: right neighbor is off")
                self.assertFalse(any(state[index + 2 :]), f"Move {move}: farther switch is on")
            state[index] = not state[index]

        self.assertEqual(state, [False] * n)

    def test_one_switch_needs_one_move(self) -> None:
        self.assert_valid_shutdown(1, expected_moves=1)

    def test_three_switches_need_five_moves(self) -> None:
        self.assert_valid_shutdown(3, expected_moves=5)

    def test_five_switches_need_twenty_one_moves(self) -> None:
        self.assert_valid_shutdown(5, expected_moves=21)
