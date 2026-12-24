# ================================================================== Infinite Sea · Day 1 · "The Key" (19 Dec 2026): the last minutes of the dungeon, the key, the sea; the new game.
import math
ORDER = list(range(1, 10))
GAP = {1: 0.45, 2: 0.25, 3: 0.45, 4: 0.5, 5: 1.5, 6: 0.3, 7: 6.0, 8: 0.9}       # the silence after each take (after 5: the flood and the wave; after 7: the Kraken)
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.35}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
