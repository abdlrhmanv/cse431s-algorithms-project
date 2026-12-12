"""Task 1 — Coin Removal tests.

Check solvable and impossible coin rows and replay the removal sequence
using original neighbor indices.
"""

import unittest

from src.task1_coin_removal import removeCoins


class CoinRemovalTests(unittest.TestCase):
    def test_empty_row_is_already_cleared(self) -> None:
        self.assertEqual(removeCoins(0, []), (True, []))

    def test_single_head_can_be_removed(self) -> None:
        self.assertEqual(removeCoins(1, ["H"]), (True, [0]))

    def test_all_tails_cannot_be_cleared(self) -> None:
        self.assertEqual(removeCoins(3, ["T", "T", "T"]), (False, []))

    def test_even_number_of_heads_cannot_be_cleared(self) -> None:
        self.assertEqual(removeCoins(4, ["H", "T", "H", "T"]), (False, []))

    def test_valid_sequence_flips_original_neighbors_only(self) -> None:
        coins = ["T", "H", "H", "T", "H", "T"]
        possible, order = removeCoins(len(coins), coins)

        self.assertTrue(possible)
        remaining = dict(enumerate(coins))
        for position in order:
            self.assertEqual(remaining.pop(position, None), "H")
            for neighbor in (position - 1, position + 1):
                if neighbor in remaining:
                    remaining[neighbor] = "T" if remaining[neighbor] == "H" else "H"
        self.assertFalse(remaining)
