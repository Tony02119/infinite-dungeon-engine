# ================================================================== Day 16 · The Test (an episode for newcomers, like Days 14 and 15)
# The takes play in their own order. Takes 4 and 13 are the Day 15 takes 2 and 10 ("New here? I'm Zero..." and "New here? Follow. Tomorrow, you decide.").
ORDER = list(range(1, 14))
GAP = {1: 0.45, 2: 0.35, 3: 1.6, 4: 0.4, 5: 0.6, 6: 0.3, 7: 3.8, 8: 2.9, 9: 0.35, 10: 1.7, 11: 2.2, 12: 0.5}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.9}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
