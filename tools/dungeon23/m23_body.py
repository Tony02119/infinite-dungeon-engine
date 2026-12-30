# ================================================================== Day 23 · Reality (the Legendary Hero arrives). 20 takes, one voice.
import math
ORDER = list(range(1, 21))
GAP = {1: 0.5, 2: 2.1, 3: 0.35, 4: 0.8, 5: 1.5, 6: 0.3, 7: 0.55, 8: 0.75, 9: 0.75, 10: 0.7, 11: 0.9, 12: 0.9, 13: 0.7, 14: 6.85, 15: 2.85, 16: 5.75, 17: 0.4, 18: 1.0, 19: 0.4}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.62}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
S = lambda k: round(T[k] - 0.02, 2)
