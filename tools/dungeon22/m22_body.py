# ================================================================== Day 22 · The Book (an episode for newcomers). Takes 1-4, 6-13 are the Day 22 file; take 5 is the Day 18 take 4, take 14 the Day 15 take 10.
import math
ORDER = list(range(1, 15))
GAP = {1: 0.4, 2: 0.4, 3: 0.5, 4: 0.5, 5: 0.4, 6: 0.5, 7: 2.7, 8: 1.0, 9: 2.5, 10: 1.5, 11: 0.5, 12: 0.5, 13: 0.4}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.6}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
S = lambda k: round(T[k] - 0.02, 2)
