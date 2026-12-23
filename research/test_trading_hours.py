"""Synthetic tests for the entry-hours example. Standard library only."""
import unittest
from collections import Counter
from dataclasses import replace
from itertools import product

from trading_hours import check_engine, compare, replay


def hand_worked(opening, slots, b_net, third):
    """Three time ranges give all possible logs, without an event loop."""
    c = "C" if third else ""
    if slots == 2:
        # A and B have room to overlap. A closes before C arrives.
        baseline = "AB" + c
        after = c
        if opening <= 550:
            after = "B" + after
        if opening <= 535:
            after = "A" + after
        logs = baseline, after, after
    elif opening <= 535:
        # A blocks B. A is out of the way by the time C arrives.
        logs = ("A" + c,) * 3
    elif opening <= 550:
        # The export keeps C. The replay admits B, blocking C.
        logs = "A" + c, c, "B"
    else:
        logs = "A" + c, c, c

    values = {"A": -3, "B": b_net, "C": 7}
    nets = [sum(values[k] for k in log) for log in logs]
    return tuple((tuple(log), net, net - nets[0]) for log, net in zip(logs, nets))


def delete_from_export(events, opening, slots):
    """Deliberately wrong adapter. An existing export cannot invent a new fill."""
    original = replay(events, 0, slots)
    return tuple(e.name for e in events if e.name in original and e.start >= opening)


class TradingHoursTest(unittest.TestCase):
    def test_exact_total_and_change_both_pass_with_the_wrong_log(self):
        _, export, rerun = compare(b_net=0)
        self.assertEqual(export, ((), 0, 3))
        self.assertEqual(rerun, (("B",), 0, 3))

    def test_next_eligible_trade_can_also_be_displaced(self):
        baseline, export, rerun = compare(third=True)
        self.assertEqual(baseline, (("A", "C"), 4, 0))
        self.assertEqual(export, (("C",), 7, 3))
        self.assertEqual(rerun, (("B",), -5, -9))

    def test_replay_passes_and_export_first_fails_at_0856(self):
        self.assertEqual(check_engine(replay), 125)
        with self.assertRaisesRegex(AssertionError, r"08:56, slots=1, third=False"):
            check_engine(delete_from_export)

    def test_same_minute_release_is_a_separate_failure(self):
        def late_release(events, opening, slots):
            # Extend each position by a minute, so exact-time reuse fails.
            return replay([replace(e, end=e.end + 1) for e in events], opening, slots)

        with self.assertRaisesRegex(AssertionError, "09:40"):
            check_engine(late_release)

    def test_every_setting_in_the_article(self):
        counts = Counter()
        for case in product(range(530, 561), (1, 2), range(-7, 4), (False, True)):
            result = compare(*case)
            self.assertEqual(result, hand_worked(*case), case)
            _, export, rerun = result
            counts["settings"] += 1
            if export[0] != rerun[0]:
                counts["different fills"] += 1
                if export[1] == rerun[1]:
                    counts["same total despite different fills"] += 1
            if export[2] * rerun[2] < 0:
                counts["opposite signs of change"] += 1

        self.assertEqual(counts, {
            "settings": 1364,
            "different fills": 330,
            "same total despite different fills": 15,
            "opposite signs of change": 225,
        })


if __name__ == "__main__":
    unittest.main(verbosity=2)
