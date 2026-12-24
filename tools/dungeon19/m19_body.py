# ================================================================== Day 19 · The Ghost (an episode for newcomers). Take 5 is the Day 18 take 4, take 9 the Day 15 take 10.
import math
ORDER = list(range(1, 10))
GAP = {1: 0.4, 2: 0.4, 3: 0.6, 4: 1.2, 5: 0.4, 6: 3.6, 7: 0.4, 8: 0.5}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.6}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
