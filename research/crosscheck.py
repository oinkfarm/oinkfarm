"""Independent arithmetic for the 69 synthetic states in Michael Celary's research notes.

Run alongside research.js with Python 3.10+ and Node.js 22+. The Python code
constructs its own inputs and expected answers before invoking the browser model.
No packages, account data, API keys or network connection are needed.
"""
from fractions import Fraction
import json
from pathlib import Path
from statistics import median
import subprocess
import sys
import unittest


def funding(minute):
    # Recreate the two balances from cash movements, separately from the rule
    # for when we are allowed to compare them.
    ledger = [(0, "A", 10), (0, "B", 10), (2, "A", -3), (6, "B", -3)]
    known = [(account, delta) for at, account, delta in ledger if at <= minute]
    for_a, for_b = (
        sum(v for who, v in known if who == account) for account in ("A", "B")
    )
    receipts = {who for who, v in known if v == -3}
    return dict(a=for_a, b=for_b, gap=for_b-for_a, ready=len(receipts) == 2,
                net=for_b-for_a if len(receipts) == 2 else None)


def fees(rate):
    # Amounts on each side need not match. The sum of both legs is turnover.
    trades = [(9994, 10006), (19994, 20006), (29994, 30006), (39994, 40006)]
    outcomes = []
    for buy, sell in trades:
        net = sell - buy - Fraction(rate, 10000) * (sell + buy)
        if net.denominator != 1:
            raise ValueError("This fixture expects whole units after fees.")
        outcomes.append(int(net))
    return dict(net=outcomes, median=median(outcomes), wins=sum(v > 0 for v in outcomes))


def drawdown(low):
    # Enumerate ordered pairs independently of the running-peak algorithm.
    def drop(values):
        return max(y-x for i, y in enumerate(values) for x in values[i:])
    closed = [100, 104, 104, 104, 102, 106]
    open_value = [0, 0, low-104, -2, 0, 0]
    marked = [c+v for c, v in zip(closed, open_value)]
    return dict(closed=closed, marked=marked, dc=drop(closed), dm=drop(marked))


def filters(recent_range):
    # Compare exact fractions, then look up the outcome after the selection.
    scores = {"A": Fraction(2, 4), "B": Fraction(3, recent_range)}
    tied = len(set(scores.values())) == 1
    chosen = None if tied else min(scores, key=scores.get)
    return dict(pick=chosen, net={"A": 5, "B": -2}.get(chosen))


def depth(n):
    # Independent unit prices, then the closed form for the cash within the cap.
    eligible = min(n, 7)
    at_best = min(n, 3)
    at_limit = eligible-at_best
    return dict(limit=101, covered=eligible, short=n-eligible,
                take=[at_best, at_limit, 0], cost=eligible*100+at_limit)


def misses(net):
    # Build separate per-account ledgers, then pair only the priced decisions.
    base = {"both": 6, "price": -4, "account": net, "pending": 2}
    guarded = {"both": 5, "price": 0, "account": 0}
    paired = base.keys() & guarded.keys()
    base_sum = sum(base[k] for k in paired)
    guarded_sum = sum(guarded[k] for k in paired)
    return dict(gap=guarded_sum-base_sum, price=guarded["price"]-base["price"],
                unknown=len(base.keys() | guarded.keys())-len(paired),
                rows=[["Both filled", 6, 5, -1], ["Price skip", -4, 0, 4],
                      ["Account skip", net, 0, -net]])


CASES = [(funding, range(9)), (fees, range(7)), (drawdown, range(88, 103)),
         (filters, range(3, 11)), (depth, range(1, 14)), (misses, range(-8, 9))]


class Crosscheck(unittest.TestCase):
    def test_browser_against_independent_answers(self):
        expected = [(fn.__name__, n, fn(n)) for fn, domain in CASES for n in domain]
        self.assertEqual(len(expected), 69)
        script = """
          const {compute, settings} = require('./research.js');
          const got = {};
          for (const [key,[lo,hi]] of Object.entries(settings)) {
            got[key] = {};
            for (let i=lo; i<=hi; i++) got[key][i] = compute(key,i);
          }
          process.stdout.write(JSON.stringify(got));
        """
        raw = subprocess.check_output(
            ["node", "-e", script], cwd=Path(__file__).resolve().parent,
            text=True, timeout=10,
        )
        got = json.loads(raw)
        self.assertEqual({name for name, _, _ in expected}, set(got))
        self.assertEqual({(name, str(n)) for name, n, _ in expected},
                         {(name, n) for name, rows in got.items() for n in rows})
        for name, n, fields in expected:
            with self.subTest(model=name, control=n):
                actual = got[name][str(n)]
                self.assertEqual({k: actual[k] for k in fields}, fields)


if __name__ == "__main__":
    result = unittest.main(exit=False)
    if not result.result.wasSuccessful():
        sys.exit(1)
    print("All 69 states agree. These checks cover only the synthetic examples.")
