# ================================================================== Day 21 · Minus (an episode for newcomers). Take 5 is the Day 18 take 4, take 13 the Day 15 take 10.
import math
ORDER = list(range(1, 14))
GAP = {1: 0.4, 2: 0.5, 3: 0.5, 4: 0.5, 5: 0.4, 6: 0.6, 7: 0.5, 8: 0.4, 9: 0.6, 10: 1.4, 11: 0.6, 12: 0.4}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.6}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
S = lambda k: round(T[k] - 0.02, 2)
