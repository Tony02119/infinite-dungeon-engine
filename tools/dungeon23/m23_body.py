# ================================================================== Day 23 · Reality (the Legendary Hero arrives). 20 takes, one voice.
import math
ORDER = list(range(1, 21))
GAP = {1: 0.4, 2: 2.1, 3: 0.3, 4: 0.7, 5: 1.5, 6: 0.3, 7: 0.5, 8: 0.7, 9: 0.7, 10: 0.65, 11: 0.85, 12: 0.85, 13: 0.55, 14: 6.85, 15: 2.85, 16: 5.75, 17: 0.3, 18: 0.95, 19: 0.35}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.62}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
S = lambda k: round(T[k] - 0.02, 2)
