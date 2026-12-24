# ================================================================== Day 15 · The Acid Trap (an episode for newcomers, like Day 14)
# The takes keep the numbers of the script as recorded; they play in ORDER: the comment and the build come right after the cold open
# (the comment card and the first spectacle before 15 s), the rules for the newcomers after them.
ORDER = [1, 4, 5, 2, 3, 6, 7, 8, 9, 10]
GAP = {1: 0.5, 4: 0.3, 5: 3.5, 2: 0.4, 3: 2.1, 6: 7.7, 7: 3.0, 8: 0.9, 9: 1.1}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.9}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
import math
