# ================================================================== Day 24 · Evolution (chaos makes every creature evolve, the Legendary Hero runs). 19 takes, one voice.
import math
ORDER = list(range(1, 20))
GAP = {1: 0.35, 2: 0.35, 3: 0.95, 4: 0.35, 5: 1.95, 6: 0.72, 7: 0.72, 8: 0.8, 9: 0.9, 10: 3.25, 11: 1.75, 12: 0.75, 13: 1.1, 14: 1.15, 15: 5.0, 16: 0.35, 17: 3.4, 18: 0.4}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.5}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
S = lambda k: round(T[k] - 0.02, 2)
