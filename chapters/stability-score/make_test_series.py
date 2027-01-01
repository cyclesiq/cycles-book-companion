"""Rebuild the two test series of the Stability Score chapter (three cycles of 30, 50 and 110 bars).

SET2, "in parallel": all three cycles at once, 989 daily bars from 2000-01-01.
SET3, "in sequence": the same three cycles one after the other, 2,969 daily bars from 2000-01-01.

One more made-up series for the dial figure of the phase section, 2,000 daily bars from 2000-01-01:
flipped_cycle_110: a steady 110-bar cycle whose turns flip by half a cycle over its last three repetitions.
example_price_30 (420 bars): a made-up price series with a 30-bar cycle for the Cycle Explorer example.

Writes the four files in data/ (columns: date, value).
Standard library only. Run: py make_test_series.py
"""
import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
START = date(2000, 1, 1)


def wave(amplitude, length, t):
    """A pure cycle: amplitude * sin(2 pi t / length), t counted from 1."""
    return amplitude * math.sin(2 * math.pi * t / length)


def set2():
    """All three cycles active at the same time."""
    return [wave(160, 30, t) + wave(200, 50, t) + wave(300, 110, t) for t in range(1, 990)]


def set3():
    """The cycles one after the other; each segment counts its own bars from 1."""
    values = [wave(200, 50, t) for t in range(1, 990)]      # bars 1 to 989: the 50-bar cycle
    values += [wave(160, 30, t) for t in range(1, 991)]     # bars 990 to 1979: the 30-bar cycle
    values += [wave(300, 110, t) for t in range(1, 991)]    # bars 1980 to 2969: the 110-bar cycle
    return values


def flipped_cycle_110():
    """A steady 110-bar cycle; over its last three repetitions its turns flip by half a cycle (the flip builds up over half a cycle)."""
    start = 2000 - 3 * 110
    values = []
    for t in range(1, 2001):
        flip = min(1.0, max(0.0, (t - start) / 55))
        values.append(100 * math.sin(2 * math.pi * t / 110 + flip * math.pi))
    return values


def explorer_example_30():
    """A made-up price series for the Cycle Explorer example: a gentle uptrend with noise and a 30-bar cycle.

    For a while around bar 130 the cycle's turns come up to a third of a cycle early, then fall back into step;
    around bar 260 its swing shrinks to half its size for a while. 420 bars, fixed seed.
    """
    rng = random.Random(30)
    level, values = 100.0, []
    for t in range(1, 421):
        level += 0.03 + rng.gauss(0, 0.25)                                  # trend and random walk
        shift = 2.4 * math.exp(-((t - 130) / 30) ** 2)                      # turns early for a while around bar 130
        size = 3.0 * (1 - 0.5 * math.exp(-((t - 260) / 35) ** 2))           # a weaker stretch around bar 260
        values.append(level + size * math.sin(2 * math.pi * t / 30 + shift) + rng.gauss(0, 0.6))
    return values


def write(name, values):
    path = HERE / "data" / name
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["date", "value"])
        for i, v in enumerate(values):
            out.writerow([(START + timedelta(days=i)).isoformat(), f"{v:.7f}"])
    print(f"wrote {path.relative_to(HERE)} ({len(values)} bars)")


if __name__ == "__main__":
    write("set2_three_cycles_parallel.csv", set2())
    write("set3_three_cycles_in_sequence.csv", set3())
    write("flipped_cycle_110.csv", flipped_cycle_110())
    write("example_price_30.csv", explorer_example_30())
