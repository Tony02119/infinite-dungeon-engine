# ================================================================== Day 17 · The March (an episode for newcomers)
# Takes 4 and 12 are the Day 15 takes 2 and 10 ("New here? I'm Zero..." and "New here? Follow. Tomorrow, you decide.").
ORDER = list(range(1, 13))
GAP = {1: 0.4, 2: 0.6, 3: 1.6, 4: 0.4, 5: 1.1, 6: 0.35, 7: 0.4, 8: 0.4, 9: 0.3, 10: 0.9, 11: 0.5}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.6}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
