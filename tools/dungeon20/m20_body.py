# ================================================================== Day 20 · The Bell (an episode for newcomers). Take 7 is the Day 18 take 4, take 17 the Day 15 take 10.
import math
ORDER = list(range(1, 15)) + [18, 15, 16, 17]                                    # take 18 (the Legendary Hero comes in 3 days) plays after take 14
GAP = {1: 0.4, 2: 0.5, 3: 0.5, 4: 0.6, 5: 0.3, 6: 1.6, 7: 0.4, 8: 2.4, 9: 0.5, 10: 0.9, 11: 0.4, 12: 0.3, 13: 4.6, 14: 0.5, 18: 1.0, 15: 1.0, 16: 0.4}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.6}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
S = lambda k: round(T[k] - 0.02, 2)
