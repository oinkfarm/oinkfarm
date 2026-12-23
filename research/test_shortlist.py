"""Run with python3 -m unittest -v test_shortlist. No market data or dependencies."""
import unittest
from dataclasses import replace
from itertools import product
from shortlist import audit, example

RULES = ("A", "B", "C")
CHECKS = ("trade", "day", "volume")


class ShortlistTest(unittest.TestCase):
    def test_subtractions_are_separate(self):
        winners, stats = audit(example(), RULES, ("X",))
        self.assertEqual(winners, ())
        for r, net, trade, day, reason in [
            ("A", 12, 6, 4, "volume"),
            ("B", 9, 3, -2, "day"),
            ("C", 10, -8, 4, "trade"),
        ]:
            m = stats[r, "X"]
            self.assertEqual((m["net"], m["trade"], m["day"]), (net, trade, day))
            self.assertEqual(m["failed"], (reason,))

    def test_all_88_settings(self):
        for v, mask in product(range(2, 13), product((False, True), repeat=3)):
            trade, day, volume = mask
            wanted = []
            if not volume or v >= 8:
                wanted.append("A")
            if not day:
                wanted.append("B")
            if not trade:
                wanted.append("C")
            checks = [name for name, on in zip(CHECKS, mask) if on]
            winners, _ = audit(reversed(example(v)), RULES, ("X",), checks)
            self.assertEqual(winners, tuple(wanted), (v, checks))

    def test_same_rule_on_every_market(self):
        # A passes on X. B passes on Y. A winner in each column is insufficient.
        x = example(8)
        y = tuple(replace(t, market="Y", rule={"A": "B", "B": "A", "C": "C"}[t.rule]) for t in x)
        self.assertEqual(audit(x, RULES, ("X",))[0], ("A",))
        self.assertEqual(audit(y, RULES, ("Y",))[0], ("B",))
        self.assertEqual(audit(x+y, RULES, ("X", "Y"))[0], ())
        self.assertEqual(audit(x+tuple(replace(t, market="Y") for t in x), RULES, ("X", "Y"))[0], ("A",))
        with self.assertRaises(ValueError):
            audit(x+y[:-3], RULES, ("X", "Y"))

    def test_exact_zero_fails(self):
        a = list(example(8)[:3])
        a[2] = replace(a[2], net=0)
        self.assertEqual(audit(a, ("A",), ("X",))[1]["A", "X"]["failed"], ("day",))
        a[2] = replace(a[2], net=-8)
        self.assertEqual(audit(a, ("A",), ("X",), ())[0], ())

    def test_zero_is_observed_but_missing_is_unknown(self):
        self.assertEqual(audit(example(0), RULES, ("X",))[1]["A", "X"]["failed"], ("volume",))
        for value in (None, float("nan"), True, -1):
            with self.assertRaises(ValueError):
                audit(example(value), RULES, ("X",))

    def test_incomplete_or_conflicting_input(self):
        rows = example()
        # The same minute under two distinct rules is legitimate if volumes agree.
        audit(rows + (replace(rows[0], rule="B"),), RULES, ("X",))
        conflict = rows + (replace(rows[0], rule="B", volume=10),)
        for invalid in [rows + rows[:1], rows[:3], (), conflict]:
            with self.assertRaises(ValueError):
                audit(invalid, RULES, ("X",))
        with self.assertRaises(ValueError):
            audit(rows, RULES, ("X",), ("typo",))


if __name__ == "__main__":
    unittest.main()
