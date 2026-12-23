"""The empty shortlist · Michael Celary · standard library, Python 3.10+.

Run python3 shortlist.py or python3 shortlist.py --volume 8
No network, files or downloads. All nine trades below are invented.

The input for this small check is a closed, complete historical ledger.
Use one row per trade. Group by exact rule, market and UTC decision day.
Use integer units for net results (after costs), quantities and market volume.
Each opening fill in this toy has its own minute within each rule and market.
The volume comparison is retrospective. It cannot authorize a trade.
"""
from argparse import ArgumentParser
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Trade:
    rule: str
    market: str
    day: int
    minute: int
    net: int
    fill: int
    volume: int


def example(volume=5):
    """One fictional market. Change the volume of A's first entry only."""
    return (
        Trade("A", "X", 1, 540,   6, 8, volume),
        Trade("A", "X", 1, 580,   2, 1, 10),
        Trade("A", "X", 2, 560,   4, 1, 10),
        Trade("B", "X", 1, 541,   6, 2,  9),
        Trade("B", "X", 1, 581,   5, 1, 10),
        Trade("B", "X", 2, 561,  -2, 1, 10),
        Trade("C", "X", 1, 542,  18, 3,  8),
        Trade("C", "X", 1, 582, -12, 1, 10),
        Trade("C", "X", 2, 562,   4, 1, 10),
    )


def measure(rows):
    """Subtract once in each comparison. Never subtract both together."""
    rows = tuple(rows)
    days = defaultdict(int)
    used = set()
    for t in rows:
        if not all(type(v) is int for v in (t.day, t.minute, t.net, t.fill, t.volume)):
            raise ValueError("Missing or non-integer measurement")
        if t.day < 1 or not 0 <= t.minute < 1440 or t.fill <= 0 or t.volume < 0:
            raise ValueError("Invalid day, minute, size or volume")
        if (t.day, t.minute) in used:
            raise ValueError("Resolve repeated minute or multiple fills first")
        used.add((t.day, t.minute))
        days[t.day] += t.net
    if not used:
        raise ValueError("Missing history")
    net = sum(days.values())
    # Even a single fill above its minute's recorded volume raises a flag.
    worst = max(rows, key=lambda t: (t.volume == 0, Fraction(t.fill, t.volume or 1)))
    return dict(net=net, trade=net-max(t.net for t in rows), day=net-max(days.values()),
                size=worst.fill, volume=worst.volume)


def audit(trades, rules, markets, checks=("trade", "day", "volume")):
    """One rule has to pass every chosen check on *every* requested market."""
    rules, markets, checks = tuple(rules), tuple(markets), frozenset(checks)
    for ids in (rules, markets):
        if not ids or any(not isinstance(i, str) or not i.strip() for i in ids) or len(set(ids)) != len(ids):
            raise ValueError("Specify distinct rule IDs and markets")
    if checks - {"trade", "day", "volume"}:
        raise ValueError("Unknown check")
    groups = {(r, m): [] for r in rules for m in markets}
    volumes = {}
    for t in trades:
        if (t.rule, t.market) not in groups:
            raise ValueError("Unexpected rule or market")
        key = (t.market, t.day, t.minute)
        if volumes.setdefault(key, t.volume) != t.volume:
            raise ValueError("Conflicting minute volumes across rules")
        groups[t.rule, t.market].append(t)
    report = {}
    keep = []
    for r in rules:
        passed = True
        for m in markets:
            if not groups[r, m]:
                raise ValueError(f"No data for {r} in {m}. Do not silently drop a market.")
            metrics = measure(groups[r, m])
            ok = {"trade": metrics["trade"] > 0, "day": metrics["day"] > 0,
                  "volume": metrics["size"] <= metrics["volume"]}
            failed = [k for k in ok if k in checks and not ok[k]]
            if metrics["net"] <= 0:
                failed.insert(0, "net")
            report[r, m] = {**metrics, "failed": tuple(failed)}
            if failed:
                passed = False
        if passed:
            keep.append(r)
    return tuple(keep), report


if __name__ == "__main__":
    parser = ArgumentParser(description="Three synthetic backtests, nine trades, one market.")
    parser.add_argument("--volume", type=int, default=5, choices=range(2, 13))
    parser.add_argument("--skip", nargs="*", choices=("trade", "day", "volume"), default=[])
    args = parser.parse_args()
    enabled = {"trade", "day", "volume"} - set(args.skip)
    winners, rows = audit(example(args.volume), ("A", "B", "C"), ("X",), enabled)
    print("Rule   Net   Drop trade   Drop day   Fill / vol.   Failed tests")
    for (rule, market), v in rows.items():
        print(f"{rule:4} {v['net']:+5} {v['trade']:+12} {v['day']:+10} "
              f"{v['size']:6} / {v['volume']:<7} {', '.join(v['failed']) or 'none'}")
    print("Shortlist:", ", ".join(winners) or "empty")
    print("A volume check cannot establish a fill. Subtraction holds later trades fixed.")
