"""The theoretical price series of the technical-analysis chapter, reused unchanged by the cyclic RSI chapter.

They rebuild the test series of Lars von Thienen's FSC talk "A New Case for Cycles in
Technical Analysis" (New York, June 2025) with documented lengths. One bar is one day.

S1  one cycle:     a pure sine wave, 320 days ("320 is the cycle length in days here, just
                   theoretical", the author in the talk). Half the cycle: 160.
S2  two cycles:    360 days (amplitude 300) plus 120 days (amplitude 150). The dominant cycle
                   is the one the Cycle Scanner ranks first on the last 1,200 bars, a little
                   more than three repetitions of the long cycle: 120 days (scan_two_cycles.py
                   in the technical analysis folder; on 1,500 bars and more it ranks the 360-day
                   cycle first). The cycle strength, amplitude divided by length, agrees:
                   300/360 = 0.83 per bar, 150/120 = 1.25 per bar. Half the cycle: 60.
S3  with noise:    the 320-day cycle (amplitude 300) plus a weaker 120-day cycle (amplitude 60,
                   strength 0.5 per bar, so 320 stays dominant) plus "a little bit of noise"
                   (the talk): white noise with a standard deviation of 10, about 3% of the
                   main cycle's amplitude, random seed 2025. Half the cycle: 160.

All series sit around a level of 1,000 so they look like prices. Every function returns
(price, clean): the clean version has no noise and is used to find the true tops and bottoms.
"""
import numpy as np

N_BARS = 3000          # long enough for every indicator to settle before the plotted window
LEVEL = 1000.0
SEED = 2025
NOISE_SD = 10.0


def s1_one_cycle(n=N_BARS):
    t = np.arange(n)
    clean = LEVEL + 300.0 * np.sin(2 * np.pi * t / 320.0)
    return clean.copy(), clean


def s2_two_cycles(n=N_BARS):
    t = np.arange(n)
    clean = LEVEL + 300.0 * np.sin(2 * np.pi * t / 360.0) + 150.0 * np.sin(2 * np.pi * t / 120.0)
    return clean.copy(), clean


def s3_noise(n=N_BARS, seed=SEED, noise_sd=NOISE_SD):
    t = np.arange(n)
    clean = LEVEL + 300.0 * np.sin(2 * np.pi * t / 320.0) + 60.0 * np.sin(2 * np.pi * t / 120.0)
    rng = np.random.default_rng(seed)
    return clean + rng.normal(0.0, noise_sd, n), clean


# dominant cycle of each series, in days (S2: the scanner's rank 1 on 1,200 bars, see above)
DOMINANT = {"S1": 320, "S2": 120, "S3": 320}
