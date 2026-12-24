# ================================================================== Day 14 · The Gate (back in the game: an episode for newcomers)
GAP = {1: 0.35, 2: 3.2, 3: 0.45, 4: 0.5, 5: 9.0, 6: 1.6, 7: 11.4, 8: 0.9}
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.9}
for k in range(2, 10): T[k] = round(T[k - 1] + LEN[k - 1] + GAP[k - 1], 2)
KS = sorted(T)
import math
