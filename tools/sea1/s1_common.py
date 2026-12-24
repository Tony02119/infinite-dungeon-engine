# ------------------------------------------------------------------ the sea (engine/parts/sea.js): the ship frame (u along the ship, bow to the right; v towards us; h up)
SH = (-15.5, -15.5)
def SW(u, v, h=0.0): return (round(SH[0] + q_ * (u + v), 3), round(SH[1] + q_ * (v - u), 3), h)
SEAB = dict(sea=1, seaSun=0.32, shA=1, seaSwell=1, tilt23=1.0)
def seacut(t0, t1, P, sx, sy, z0, z1, st=None, ease='sine', end=None, hud=True, **kw):
    e = end or (P[0], P[1], P[2], sx, sy)
    keys = K3((0, A(P[0], P[1], P[2], sx, sy, z0 * Z5), z0 * Z5, None), (t1 - t0, A(e[0], e[1], e[2], e[3], e[4], z1 * Z5), z1 * Z5, ease))
    cut(t0, keys, night=0, noHud=not hud, logz=True, px=True, drift=kw.pop('drift', 1.2), push=kw.pop('push', 0.0), set=dict(SEAB, **(st or {})), cy=kw.pop('cy', 600), **kw)
LURK = dict(krA=1, krPose=1, krDir=1, krX=-31.0, krY=-27.0, krZ=-36.0, krS=1.05, krEye=0, krTop=0)            # the Kraken, waiting deep under the ship (seen in the cut)
ZDECK = dict(zsA=1, zsU=-1.3, zsV=0.4, zsF=1, zsLand=1)
EYEW = SW(-12.5, -6.0, 0.55)                                                            # its eye, out of the water beside the ship
