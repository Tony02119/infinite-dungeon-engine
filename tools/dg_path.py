# Lengths along the way of the heroes in the Infinite Dungeon (same geometry as dgPathBuild in engine/parts/dungeon_chars.js).
# python3 -I tools/dg_path.py            -> prints the marks
# from dg_path import U                  -> U('cave'), U('end'), U(j, deg)
import math
A, R_, W, E0, TURNS, ZT, LZ, X0 = 6.0, 6.3, 4.5, math.radians(125), 5, -4.5, -61.0, -8.0
PATH = [[-3.2, -46.6], [-2.9, -34], [-3.4, -24], [-3.6, -15.5], [-5.5, -9.6], [-10.2, -10.4]]
S = TURNS + (math.radians(225) - E0) / (2 * math.pi); P_ = (ZT - LZ) / S
def spw(a):
    c, s = math.cos(a), math.sin(a); return W + (4.4 * c * c * s * s if c > 0 and s > 0 else 0)
def build():
    P = [[x, y, 0.0] for x, y in PATH] + [[-11.2, -11.2, 0.0]]; n0 = len(P)
    s_end = (math.acos((X0 + A) / W) - E0) / (2 * math.pi); s = S
    while True:
        s_ = max(s, s_end); a = E0 + 2 * math.pi * s_; r = spw(a); P.append([-A + math.cos(a) * r, -A + math.sin(a) * r, LZ + P_ * max(0, s_)])
        if s <= s_end: break
        s -= 1 / 180
    P.append([-6.2, -1.3, LZ]); L = [0.0]
    for i in range(1, len(P)): L.append(L[-1] + math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]))
    return P, L, n0
PTS, LEN, N0 = build()
def U(what, deg=None):
    if what == 'cave': return LEN[N0 - 1]
    if what == 'end': return LEN[-1]
    s = what + (math.radians(deg) - E0) / (2 * math.pi); i = N0 + round((S - s) * 180); return LEN[max(0, min(len(PTS) - 1, i))]
def at(u):
    for i in range(len(PTS) - 1):
        if LEN[i + 1] >= u:
            v = (u - LEN[i]) / max(1e-6, LEN[i + 1] - LEN[i]); return [PTS[i][k] + (PTS[i + 1][k] - PTS[i][k]) * v for k in range(3)]
    return PTS[-1]
# the carriers' way (engine/parts/dungeon_vault.js, dgCPBuild): from a cart at the cave, through the cave, down the coil, across the Heart room, behind the Heart, down to the treasure room
def cave_w(sx, d, h=0): q = 0.70710678; return [-11.5 + q * sx + q * d, -11.5 - q * sx + q * d, h]
def build_cp():
    c0 = cave_w(-3.0, 4.4); P = [[c0[0], c0[1], 0.0]] + [list(p) for p in PTS[N0 - 1:len(PTS) - 1]]
    RZ, LZ_, YE, ZE, YL = -65.5, -61.0, -7.0 - 12 * 0.467, -65.5 - 12 * 0.45, -7.0 - 12 * 0.467 - 1.6
    P += [[-5.6, -0.75, LZ_], [-0.5, -0.75, RZ], [-0.6, -5.0, RZ], [-2.2, -6.2, RZ], [-2.2, -7.2, RZ], [-1.5, YE + 0.1, ZE], [-1.5, YL + 0.7, ZE], [-3.6, YL + 0.7, ZE], [-5.0, -12.2, -74.0],
          [-4.7, -9.5, -77.0], [-4.7, -8.3, -77.0], [-1.1, -8.0, -77.0], [-1.1, -7.4, -77.5], [-1.1, -1.7, -83.0], [-3.0, -1.0, -83.0], [-6.6, -3.0, -83.0]]
    L = [0.0]
    for i in range(1, len(P)): L.append(L[-1] + math.sqrt((P[i][0] - P[i - 1][0]) ** 2 + (P[i][1] - P[i - 1][1]) ** 2 + (0.6 * (P[i][2] - P[i - 1][2])) ** 2))
    return P, L
CPP, CPL = build_cp()
def CU(i): return CPL[i if i >= 0 else len(CPL) + i]                                      # length at a point of the carriers' way
def cp_at(u):
    for i in range(len(CPP) - 1):
        if CPL[i + 1] >= u:
            v = (u - CPL[i]) / max(1e-6, CPL[i + 1] - CPL[i]); return [CPP[i][k] + (CPP[i + 1][k] - CPP[i][k]) * v for k in range(3)]
    return CPP[-1]
if __name__ == '__main__':
    print('turns %.3f  pitch %.2f m  cave %.1f  end %.1f' % (S, P_, U('cave'), U('end')))
    for j in range(5, 0, -1): print('coil %d: in %.1f  left %.1f  corner %.1f  right %.1f  out %.1f   z corner %.1f' % (j, U(j, 136), U(j, 90), U(j, 45), U(j, 0), U(j, -46), LZ + P_ * (j + (math.radians(45) - E0) / (2 * math.pi))))
    print('coil 0: in %.1f  door %.1f' % (U(0, 136), U('end') - 2.0))
    n = len(CPP); print('carriers: cave %.1f  ledge %.1f  flight bottom %.1f  door %.1f  landing %.1f  dark arch %.1f  vault door %.1f  top of grand flight %.1f  floor %.1f  end %.1f' % (CU(1), CU(n - 17), CU(n - 15), CU(n - 12), CU(n - 10), CU(n - 9), CU(n - 7), CU(n - 5), CU(n - 3), CU(-1)))
