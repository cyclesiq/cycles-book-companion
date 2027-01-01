"""The wavelet test of the chapter: 100 noisy test cycles, read by the Cycle Scanner at the last bar.

Builds 100 made-up series (fixed seed, so anyone gets the same ones): a cycle of 40 to 150 bars with a random phase,
on a random-walk trend with white noise, 1,500 bars each. Scans each with the Cycle Scanner API and keeps the
reading of the cycle nearest to the true length (within 30%): its length and its current phase.
Writes data/wavelet_test_scanner.json. The wavelet side is computed in figures_wavelets.py, no key needed.

Needs your own API key (https://api.cyclesiq.com/apidocs) in the environment variable CYCLESIQ_API_KEY:
    set CYCLESIQ_API_KEY=...          (Windows; export on Linux and macOS)
The key goes into the header X-API-Key and is never printed or saved (cyclesiq.py).
"""
import json
import math
from pathlib import Path
from cyclesiq import api_key, call
import numpy as np

HERE = Path(__file__).resolve().parent
SCAN = dict(minCycleLength=20, maxCycleLength=260, bartelsLimit=0, dType=0, sortByStrength="true")
N, COUNT, SEED = 1500, 100, 7


def test_cycles():
    """The 100 test cycles: (series, true length, true phase), always the same for the same seed."""
    rng = np.random.default_rng(SEED)
    t = np.arange(N)
    for _ in range(COUNT):
        length = rng.uniform(40, 150)
        phase = rng.uniform(0, 2 * math.pi)
        x = (100 + np.cumsum(rng.normal(0, rng.uniform(0.01, 0.06), N)) * 10
             + np.sin(2 * math.pi * t / length + phase) + rng.normal(0, rng.uniform(0.1, 0.6), N))
        yield x, length, phase


if __name__ == "__main__":
    key = api_key()
    readings = []
    for k, (x, length, phase) in enumerate(test_cycles()):
        peaks = call("CycleScanner", SCAN, x, key).get("peaks", [])
        near = [p for p in peaks if abs(p["cycleLength"] / length - 1) < 0.3]
        best = max(near, key=lambda p: p["strength"]) if near else None
        readings.append({"true_length": length, "true_phase": phase,
                         "length": best["cycleLength"] if best else None, "phase": best["phase"] if best else None})
    (HERE / "data" / "wavelet_test_scanner.json").write_text(json.dumps({"seed": SEED, "bars": N, "scanner_parameters": SCAN,
                                                                         "readings": readings}, indent=1))
    print(f"wrote data/wavelet_test_scanner.json ({sum(r['length'] is not None for r in readings)} of {COUNT} found)")
