
# ------------------------------------------------------------------ Day 12 helpers: the 5 % zoom, the speakers
import re as _re
Z5 = 1.05
_scut = scut
def scut(t0, t1, X, Y, Z, sx, sy, z0, z1, *a, **kw): return _scut(t0, t1, X, Y, Z, sx, sy, z0 * Z5, z1 * Z5, *a, **kw)
_capt = capt
SPK = {'H': ('#ffffff', None), 'Z': ('#c9a6ff', 'ZERO'), 'ST': ('#f4ecd0', 'THE STRANGER'), 'W': ('#d6c4ff', 'THE WIZARD')}
def capt(k, groups, who='H'):
    fix = lambda x: _re.sub(r'([*!])([^*!]+?)\1', lambda m: ' '.join(m.group(1) + w + m.group(1) for w in m.group(2).split()), x)
    n0 = len(caps); _capt(k, [(fix(t), n) for t, n in groups]); col, tag = SPK[who]
    for c in caps[n0:]:
        c['col'] = col
        if tag: c['who'] = tag

# ------------------------------------------------------------------ the chamber of the Heart, as Day 13 left it (One awake on Zero's shoulder, the six torches lit)
HZF = round(-39.18 - 9.4, 2); EGG = [-45.9, -1.6, HZF]
HEARTS = M(BASE10, FG1, ZERO, SH, fgB=1, fgDw=0, fgFire=0.6, mtB=1, mtDw=1, mtFire=1, zx=-47.6, zy=-0.9, zz=HZF, zf=1)
ZC = (-47.4, -0.9, HZF + 1.1)                                                          # Zero, close
RING = (-47.0, -2.4, HZF + 1.2)                                                        # the chamber: the Heart, Zero, the spirits
TQ = [[-46.9, -4.2, HZF], [-48.4, -4.9, HZF], [-50.3, -5.2, HZF], [-52.0, -4.6, HZF], [-52.6, -2.9, HZF], [-51.9, -1.2, HZF]]
CARVE = [HC[0] + 0.95, HC[1] + 0.95, HZF + 0.35]
LIT = M(HEARTS, egA=0, htB=1, htT=3.5, egGlow=1, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, spB=1, spK=1, crB=1, bdSh=1, bdSleep=0, bdLook=1,
        torch13=[v for q in TQ for v in q], carveP=CARVE, trq13=len(TQ), dark13=0.25)

# ------------------------------------------------------------------ the surface: the cave frame (sx across the mouth, d toward us, h up), the gate (engine/parts/dungeon_gate.js)
q_ = 0.70710678
def GW(sx, d, h=0.0): return (round(-11.5 + q_ * (sx + d), 3), round(-11.5 + q_ * (d - sx), 3), h)
ZTOP = GW(0, 1.75, 6.8)                                                                 # Zero on the wall of the gate, between the merlons
ZGRD = GW(1.4, 3.6, 0.0)
def surf(zp=ZTOP, **kw):                                                                # the surface at night; Zero (One on his shoulder, the crown of blue fire) at zp
    return M(LIT, dict(gtOn=1, gcP=None, spB=0, htB=0, egA=0, egNest=0, egCrater=0, egP=[zp[0], zp[1], 0.0], bdP=list(zp), bdSh=1, bdLook=1, crB=1,
                       zx=zp[0], zy=zp[1], zz=zp[2], zf=1, dgMoon=0.8, torch13=None, trq13=None, dark13=0, carveP=None), kw)
GATE = dict(gtB=1, gtDoor=1, gtFire=1, gdA=1)
GWIDE = GW(0, 4.6, 3.0)                                                                 # the gate and its avenue
PCOL = '#ffd43b'
# ------------------------------------------------------------------ Day 15: the acid cavern under the Heart room (engine/parts/dungeon_acid.js), the lever, the portals
ZF = round(HZF - 11.2, 2)                                                               # the floor of the cavern
TRAP = (-52.3, -3.15)                                                                   # the trap door, under the portal
LEVER = (-50.8, -0.95)
ZLEV = (-50.55, -1.85, HZF)                                                             # Zero at the lever: behind it, so its arm and its red knob stay in front of him
ACC = (TRAP[0], TRAP[1], ZF + 1.4)                                                      # the trap door, close
ACW = (-52.3, -2.6, ZF + 2.6)                                                           # the cavern
VERT = (-51.55, -2.05, round((HZF + ZF) / 2 + 0.9, 2))                                  # the lever above, the trap door below: one vertical frame
LEVC = (-50.7, -1.3, HZF + 0.95)                                                        # the lever and Zero, close
DONE = dict(acB=1, lvOn=1)
def atLever(**kw): return M(LIT, DONE, dict(zx=ZLEV[0], zy=ZLEV[1], zz=ZLEV[2], zf=-1), kw)
# ------------------------------------------------------------------ Day 16: the dark golem, the swap, the lock, the scrying orb (engine/parts/dungeon_orb.js)
DKP = (-58.2, -3.15)                                                                    # the dark golem, on the left ledge, at the start of the bridge
AHP = (-50.9, -1.75)                                                                    # the stranger at the lever
ORB = (-46.35, -0.55)                                                                   # the scrying orb
ZHOME = (-47.6, -0.9, HZF)                                                              # Zero's own place in the Heart room
BDF = [-49.6, -2.6, HZF]                                                                # One, on the floor, staring at the stranger
LEVH = (-51.1, -1.15, HZF + 1.15)                                                       # the hand on the knob, close
LOCKC = (-50.75, -0.59, HZF + 0.06)                                                     # the padlock, close
AHC = (-50.85, -1.45, HZF + 1.05)                                                       # the stranger at the lever and the padlock
GOLC = (-56.4, -3.1, ZF + 1.5)                                                          # the ledge where the golem rises, the bridge
ORBM = (-47.2, -1.0, HZF + 1.1)                                                         # Zero, the place of the orb
ORBC = (ORB[0], ORB[1], HZF + 1.55)                                                     # the orb, close
G1 = surf(ZTOP, **GATE, spG=1, gdFill=1, gdDraw=1)
DARK = dict(dkA=1)                                                                       # Day 17: the dark golem stands guard
KEEP = dict(lvLock=1, acPort=1)                                                         # the padlock is on the lever from the start (it is seen before it is explained)
ONTRAP = lambda **kw: M(atLever(), DARK, KEEP, dict(asA=1, asH=0, asHands=0.25), kw)          # Day 15's last frame: the stranger on the trap door, Zero at the lever
SWAP = M(LIT, DONE, DARK, KEEP, dict(zx=ZLEV[0], zy=ZLEV[1], zz=ZLEV[2], zf=-1, zpop=0, crB=0, bdSh=0, bdP=BDF, bdF=-1, bdLook=0, azA=1, azH=0, azF=-1, azLookY=1, ahA=1, ahRk=1, asA=0))
# ------------------------------------------------------------------ Day 17: the hydra, the blood witch, the new skeleton, the march (engine/parts/dungeon_hydra.js)
HYC = (-37.4, -2.0, HZF + 3.4)                                                          # the hydra, close
HYW = (-37.6, -3.0, HZF + 2.8)                                                          # the hydra's room
TWO = (-40.2, -3.0, HZF + 2.4)                                                          # the Heart room and the hydra's room side by side
WRC = (-37.6, -3.0, ZF + 1.8)                                                           # the ritual room
SKC = (-45.3, -2.2, HZF + 1.1)                                                          # the new skeleton
ZST = (-49.2, -1.4, HZF + 1.1)                                                          # Zero and the stranger
ALL17 = (-40.5, -3.0, HZF - 3.8)                                                        # the whole new wing: the Heart, the hydra, the acid, the ritual room
HOME17 = M(SWAP, dict(zx=ZHOME[0], zy=ZHOME[1], zz=ZHOME[2], zf=-1, zpop=1, crB=1, bdSh=1, azA=0, ahA=1, ahRk=0, orA=1, orGlow=1, orV=4, orFlash=0, lvGlow=0.5))
BUILT = dict(hyB=1, hyA=1, wrB=1, wwA=1, wwCast=0.4)
OUT17 = lambda **kw: M(surf(ZTOP), GATE, dict(spG=1, gdFill=1, gdDraw=1, gdMine=1, dgMoon=0.7, gtPortal=1, zpop=0, crB=0, bdA=0, mrA=1), kw)   # outside: the gate at night, the dead players walking to it
# ------------------------------------------------------------------ Day 18: the worm, the gold dragon, the red key (engine/parts/dungeon_worm.js)
WTP = [[-23.5, -43.0], [-27.8, -46.6], [-29.4, -52.2], [-29.6, -59.0], [-31.4, -64.4], [-39.0, -65.6], [-47.5, -65.2], [-53.2, -67.0], [-53.6, -70.6], [-52.0, -73.2]]
def wtPath(u):
    L = [math.hypot(b_[0] - a_[0], b_[1] - a_[1]) for a_, b_ in zip(WTP, WTP[1:])]; s_ = max(0, min(1, u)) * sum(L)
    for i, l_ in enumerate(L):
        if s_ <= l_ or i == len(L) - 1: f_ = max(0, min(1, s_ / l_)); return (WTP[i][0] + (WTP[i + 1][0] - WTP[i][0]) * f_, WTP[i][1] + (WTP[i + 1][1] - WTP[i][1]) * f_)
        s_ -= l_
DEEP = dict(dgZB=-102)
CAVE = (-49.0, -3.0, -79.6)                                                              # the gold cave
TUN = (-40.0, -3.0, -58.0)                                                               # the tunnel, the rooms around it
NOW18 = M(HOME17, BUILT, DEEP, nsk=1, wtB=1, dcB=1, drA=1, drSm=0.5)
OUT18 = lambda **kw: M(surf(ZTOP), GATE, DEEP, dict(spG=1, gdFill=1, gdDraw=1, gdMine=1, gdWhite=1, dgMoon=0.6, gtPortal=1, zpop=0, crB=0, bdA=0, mrA=0, l8A=1), kw)
GATEW = GW(0, 6.0, 3.0)                                                                  # the gate, the line, the worm
# ------------------------------------------------------------------ Day 19: the ghost, the wizard's tower, the winged cat, the red key (engine/parts/dungeon_ghost.js)
OUT19 = lambda **kw: M(surf(ZTOP), GATE, DEEP, dict(spG=1, gdFill=1, gdDraw=1, gdMine=1, gdWhite=1, dgMoon=0.6, gtPortal=1, mrA=0, l8A=0, wsA=0), kw)
TOWER = dict(wzB=1, wzA=1, ctA=1)
KEYW = GW(0, 12.5, 2.6)                                                                  # the man with the key, the ghost
TWR = GW(-3.0, 5.0, 4.6)                                                                 # the tower beside the gate
TWC = GW(-6.0, 6.2, 5.0)                                                                 # the wizard in his window, close
ZWALL = GW(0, 1.75, 7.6)                                                                 # Zero on the wall, close
CATP = GW(-5.0, 5.8, 5.6)                                                                # the cat on the balcony (for its bubble)
# ------------------------------------------------------------------ Day 20: the hidden bell, the heroes, the magic incubator, the gold egg (engine/parts/dungeon_bell.js)
OUT20 = lambda **kw: M(OUT19(), TOWER, dict(kyG=0, ctFly=1, zKey=1, gtPortal=0, gtDoor=1), kw)        # outside at night: the tower, Zero on the wall with the red key, the cat beside him
BELLON = dict(blA=1)
FIGHT = GW(0, 3.9, 1.8)                                                                   # the heroes under the bell
BELLC = GW(0, 2.4, 3.6)                                                                   # the bell, close
DOORW = GW(0, 3.2, 3.4)                                                                   # the doorway and the bell
AVE = GW(0, 6.5, 2.6)                                                                     # the avenue, the gate
IN20 = lambda **kw: M(NOW18, dict(drSm=0.4), kw)                                          # inside: the gold cave at the bottom
INCC = (-56.2, -2.4, -83.0)                                                               # the incubator, close
CAVEW = (-51.8, -3.0, -81.2)                                                              # the incubator, the hoard, the dragon
EGGON = dict(inB=1, geA=1, drX=4.4, drE=1)                                                # after the dragon moved

# ------------------------------------------------------------------ Day 21: Minus in the egg, the thief (engine/parts/dungeon_minus.js)
NIGHT21 = lambda **kw: M(OUT20(), dict(blA=1, gtDoor=0, hrA=1, hrW=1, hrDie=1), kw)     # outside: the bell, the bones of the six heroes of Day 20
EGG21 = lambda **kw: M(IN20(), dict(inB=1, geA=1, drX=4.4, drE=0, inGlow=1, geIn=1), kw)  # inside: the gold egg in the incubator, the dragon asleep
EGGXC = (-57.4, -2.3, -83.6)                                                              # the egg, very close
THC = (-58.6, -1.8, -83.4)                                                                # the thief and the incubator

# ------------------------------------------------------------------ Day 21 v2: the egg hatches (engine/parts/dungeon_minus2.js)
MNC = [[-57.4, -2.3, 1.45], [-52.0, -1.6, 5.5], [-45.0, -3.3, 6.0], [-36.5, -4.4, 7.5]]   # Minus's flight through the gold cave (x, y, height over the floor)
MNG = [[0, 2.7, 1.2], [1.6, 7.2, 4.0], [2.4, 4.0, 8.6], [0.95, 1.75, 6.95]]             # at the gate (along, depth, height): out of the doors, a loop, to the wall
def bez3(Q, u): v = 1 - u; return [v**3 * Q[0][i] + 3 * v * v * u * Q[1][i] + 3 * v * u * u * Q[2][i] + u**3 * Q[3][i] for i in range(3)]
def mnC(u): q = bez3(MNC, u); return (q[0], q[1], -85.0 + q[2] + 0.8)                   # camera target on Minus in the cave
def mnG(u): q = bez3(MNG, u); return GW(q[0], q[1], q[2] + 0.6)
HATCH = lambda **kw: EGG21(**M(dict(geA=0, inBrk=1, mnA=1, mnX=0, mnSeal=0, geWob=0), kw))
PERCH = lambda **kw: NIGHT21(**M(dict(mnA=1, mnG=1, mnF=-1), kw))
clamp = lambda x: max(0.0, min(1.0, x))

# ------------------------------------------------------------------ Day 22: the book (engine/parts/dungeon_book.js): the stolen power, the satchel, the barrier, the arrow, the flat cut-ins
ASH = dict(thA=1, thC=1, thBurn=1)                                                        # the thief's ashes, by the broken incubator
MNF, MNF2, BAG = (-57.2, -0.75), (-59.65, -0.3), (-58.85, -0.7)                           # Minus on the floor of the cave (right of the ashes, then left of the satchel); the satchel
CAVE22 = lambda **kw: EGG21(**M(dict(geA=0, inBrk=1, mnX=0, mnSeal=0, geWob=0, inGlow=0.4, mnA=1, mnFree=1, mnPx=MNF[0], mnPy=MNF[1], mnPz=0, mnFly=0, mnBob=0, mnF=-1, bgA=1), ASH, kw))
ASHC = (-58.3, -1.1, -84.2)                                                               # the ashes, the satchel, Minus
BAGC = (-58.9, -0.7, -84.0)                                                               # the satchel, close
WALL22 = lambda **kw: NIGHT21(**M(dict(mnA=1, mnG=1, mnF=-1, bkH=1), kw))                  # outside: Minus on the wall next to Zero, the book in his hands
DOME = dict(brA=1)
CINE = dict(dg=1, tilt23=0, fg23='dust', fgn23=0.35)
def ccut(t0, t1, mode, st=None, z0=1.0, z1=1.06, x0=0, y0=0, x1=None, y1=None, **kw):       # a flat cut-in (cn22: 1 the book, 2 the arrow, 3 Minus casting); x / y pan in pixels
    cut(t0, [[0, x0, y0, z0], [round(t1 - t0, 3), x0 if x1 is None else x1, y0 if y1 is None else y1, z1, 'sine']], night=0, noHud=True, drift=kw.pop('drift', 2), push=0, set=dict(CINE, cn22=mode, **(st or {})), **kw)
kfx = lambda t0, name, g=1.0: fxg(t0, 'k:' + name, g)                                     # a sound of the CC0 SFX Kit (tools/dungeon22/sound22.py), its sync point on t0
HITP = (322, 537)                                                                          # where the arrow hits the barrier, on screen, in the shot of the impact

# ------------------------------------------------------------------ Day 23: the Legendary Hero arrives (engine/parts/dungeon_hero.js)
LB = -39.18                                                                               # the floor of the labyrinth and of its long corridor
OUT23 = lambda *ds, **kw: WALL22(**M(dict(bkHO=0, mnGrin=0.3), *ds, kw))                  # outside: Zero and Minus on the wall
IN23 = lambda *ds, **kw: CAVE22(**M(dict(mnOut=1), *ds, kw))                              # inside: Minus is not in the gold cave any more
NOD = dict(brA=0)                                                                         # the barrier is gone
HOUT = dict(lhA=1, lhRoom=0, lhS=0.2, lhBack=1)                                            # the hero outside, seen from behind
def ccut3(t0, t1, mode, st=None, z0=1.0, z1=1.06, x0=0, y0=0, x1=None, y1=None, **kw):       # a flat cut-in of Day 23 (cn23: 1 the sword on the Heart, 2 the hero, 3 the clash, 4 the key)
    cut(t0, [[0, x0, y0, z0], [round(t1 - t0, 3), x0 if x1 is None else x1, y0 if y1 is None else y1, z1, 'sine']], night=0, noHud=kw.pop('noHud', True), drift=kw.pop('drift', 2), push=0, set=dict(CINE, cn23=mode, **(st or {})), **kw)
def IMP(t_, n2=2, n3=1): return K((t_ - 0.002, 0), (t_, 2), (t_ + n2 / 30 - 0.002, 2), (t_ + n2 / 30, 3), (t_ + (n2 + n3) / 30 - 0.002, 3), (t_ + (n2 + n3) / 30, 0))     # impact frames: white, then black
F30 = lambda t_: round(round(t_ * 30) / 30, 4)
SEGS = {}
def seg(name, a_, b_): SEGS[name] = (len(cuts) - 1, a_, b_)                                # the last cut, to play backwards later
def rev(name, r0, r1, extra=None):                                                         # that cut, backwards, between r0 and r1, with the rewind overlay
    i_, a_, b_ = SEGS[name]; t0_, cam_, kw_ = cuts[i_]; s_ = (r1 - r0) / (b_ - a_); tau = lambda t_: r0 + (b_ - t_) * s_
    keys = sorted([[round(max(0.0, (b_ - a_ - k_[0]) * s_), 3)] + list(k_[1:4]) for k_ in cam_ if k_[0] <= b_ - a_ + 1e-6] or [[0] + list(cam_[-1][1:4])], key=lambda k_: k_[0])
    if keys[0][0] > 0: keys.insert(0, [0] + keys[0][1:4])
    keys = [k_ + (['linear'] if j else []) for j, k_ in enumerate(keys)]
    kw_ = dict(kw_); st = dict(kw_.pop('set', {}))
    for k_, v in list(st.items()):
        if isinstance(v, tuple) and v[0] == 'keys': st[k_] = ('keys', sorted([[round(tau(q_[0]), 3), q_[1]] for q_ in v[1]], key=lambda q_: q_[0]))
        elif isinstance(v, tuple) and v[0] == 'ramp': st[k_] = ('keys', [[round(tau(v[2]), 3), v[4]], [round(tau(v[1]), 3), v[3]]])
    st.update(dict(rw23=1, anImp=0, anSpd=0), **(extra or {})); kw_.pop('shakes', None); kw_['set'] = st; kw_['drift'] = 0; cuts.append((round(r0, 3), keys, kw_))
HC23 = (-49.6, -3.3)                                                                       # the Heart
HD, MD, MB = (-46.4, -3.2), (-48.1, -3.2, 1.5), (-46.2, -3.2, 3.4)                         # the duel: the hero, Minus in the air in front of the Heart, Minus over him (a point (x, y) of the room shows only if x - y < -42.6)
HS = (-47.95, -3.05)                                                                       # the hero at the Heart
ZD = (-51.3, -3.3)                                                                         # Zero, left of the Heart
MDN = (-46.9, -2.0)                                                                        # Minus on the floor

# ------------------------------------------------------------------ Day 24: the evolutions (engine/parts/dungeon_evo.js)
def ccut4(t0, t1, mode, st=None, z0=1.0, z1=1.06, x0=0, y0=0, x1=None, y1=None, **kw):       # a flat cut-in of Day 24 (cn24: 1 the chase, 2 two keys, 3 Zero evolves, 4 the blade caught, 5 the locks)
    cut(t0, [[0, x0, y0, z0], [round(t1 - t0, 3), x0 if x1 is None else x1, y0 if y1 is None else y1, z1, 'sine']], night=0, noHud=kw.pop('noHud', True), drift=kw.pop('drift', 2), push=0, set=dict(CINE, cn24=mode, **(st or {})), **kw)
ORC = dict(zorc=1, crB=0, bdSh=0, bdA=0, zfear=0)                                           # Zero, the ORC KING (the crown is his own, One waits somewhere else)
EVO = dict(evSl=1, evSk=1, evMn=1, evHy=1, evK=1)                                          # every creature, evolved
SLP = [-1.55, -1.6, -13.9, -0.8, -2.5, -13.9, -2.5, -0.85, -13.9]                          # the three slimes
def ev(t0, key, pts, R=1.0, d=1.15):                                                       # a column of chaos over the points, the creature changes in the white of it -> (state, the instant of the swap)
    return {key: K((t0 + 0.44 * d, 0), (t0 + 0.445 * d, 0.5001), (t0 + 0.445 * d + 0.34, 1)), 'evA': K((t0, 0), (t0 + d, 1, 'linear')), 'evP': [round(v, 3) for v in pts], 'evR': R}, round(t0 + 0.45 * d, 3)
