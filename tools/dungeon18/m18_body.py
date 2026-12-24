# ================================================================== Day 18 · The Worm (an episode for newcomers). Take 11 is the Day 15 take 10.
import math
ORDER = list(range(1, 12))
GAP = {1: 0.45, 2: 0.5, 3: 1.3, 4: 0.4, 5: 0.9, 6: 0.3, 7: 3.2, 8: 0.3, 9: 1.0, 10: 0.5}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.6}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
