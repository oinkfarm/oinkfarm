"""A tiny test for a stateful entry rule. Michael Celary, synthetic fixtures only.

Run with Python 3.10+ and no dependencies: python3 trading_hours.py
To check an engine, implement an adapter with the same signature as replay()
and call check_engine(adapter). It receives the complete opportunity stream.
Your adapter should return the accepted IDs in entry order, before any scoring.
Time is minutes since midnight. Entries at the opening minute are eligible.
An exit frees capacity before an entry at the same time. There are no ties
between entries, no partial fills, and no dynamic sizing in these fixtures.
"""
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Opportunity:
    name: str
    start: int
    end: int


A = Opportunity("A", 8 * 60 + 55, 9 * 60 + 40)
B = Opportunity("B", 9 * 60 + 10, 10 * 60)
C = Opportunity("C", 9 * 60 + 45, 10 * 60 + 15)


def replay(opportunities, opening, slots):
    """Reference implementation. Outcomes are unavailable at decision time."""
    active = []
    accepted = []
    for event in opportunities:
        active = [p for p in active if p.end > event.start]
        if event.start >= opening and len(active) < slots:
            active.append(event)
            accepted.append(event.name)
    return tuple(accepted)


def expected(opening, slots, third):
    """Hand-derived answers for this fixture, independent of the event loop."""
    c = ("C",) if third else ()
    if opening <= 535:
        return (("A",) if slots == 1 else ("A", "B")) + c
    if opening <= 550:
        return ("B",) if slots == 1 else ("B",) + c
    return c


def check_engine(candidate):
    """Check all 124 admission rules in the example, plus exact-time release."""
    count = 0
    for opening, slots, third in product(range(530, 561), (1, 2), (False, True)):
        events = (A, B, C) if third else (A, B)
        got = tuple(candidate(events, opening, slots))
        want = expected(opening, slots, third)
        if got != want:
            raise AssertionError(
                f"At {opening//60:02}:{opening%60:02}, slots={slots}, third={third}, "
                f"expected {want}, received {got}"
            )
        count += 1
    adjacent = Opportunity("D", A.end, A.end + 1)
    if tuple(candidate((A, adjacent), A.start, 1)) != ("A", "D"):
        raise AssertionError("A position closing at 09:40 must free the slot at 09:40")
    return count + 1


def compare(opening=540, slots=1, b_net=-5, third=False):
    """Original, deletion and chronological results as (IDs, net, change)."""
    opportunities = (A, B, C) if third else (A, B)
    original = replay(opportunities, 0, slots)
    deleted = tuple(e.name for e in opportunities if e.name in original and e.start >= opening)
    rerun = replay(opportunities, opening, slots)
    amounts = {"A": -3, "B": b_net, "C": 7}

    def total(ids):
        return sum(amounts[key] for key in ids)

    return tuple((ids, total(ids), total(ids)-total(original)) for ids in (original, deleted, rerun))


if __name__ == "__main__":
    print(f"{check_engine(replay)} admission checks passed.")
    for label, kwargs in [("Default", {}), ("B breaks even", {"b_net": 0}),
                          ("Add C", {"third": True}), ("Allow two", {"slots": 2})]:
        print(f"\n{label}")
        for run, (ids, net, delta) in zip(("Original", "Delete", "Replay"), compare(**kwargs)):
            print(f"{run:8} {','.join(ids) or 'none':5} net {net:+3}  change {delta:+3}")
