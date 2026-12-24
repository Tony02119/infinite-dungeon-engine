"""Stills of the new pieces of Day 5 (Ginger the golem, the circle on the grass, the dwarves, Zero's spirit, the empty urn)."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json')))
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o
C30, S30 = 0.8660254, 0.5
def A(X, Y, Z, sx, sy, IS): p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + q) / 2, 3), round(Y - Z - (q - p) / 2, 3)]
DGB = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1, dgZB=-100, sk=1, skHide=1, dgShield=1, tilt23=1.0)
C3, C2, END = PU(3, 45), PU(2, 45), PU('end')
SP = list(PAT(C3 + 6.0))
B5 = dict(dgDoor=1, dgStair=1, dgVault=1, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.5, dgCoin1=1, dgPit=1, slN=3, pitJunk=1, pitBones=0, dgArrow=1, peye=1, sumP=SP, sumDraw=1, nu=C3 + 6.0, ndir=-1)
shots, t = [], 0.0
def shot(aim, IS, st, sy=560, night=0):
    global t; cam = A(*aim, 270, sy, IS); shots.append({'t0': t, 't1': t + 1.0, 'cam': [[0, cam[0], cam[1], IS], [1.0, cam[0], cam[1], IS, 'linear']], 'night': night, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 820, 'set': M(DGB, st)}); t += 1.0
RK = (-6.6, -6.4, 0.0)
ZR = dict(zx=RK[0] + 1.3, zy=RK[1] + 1.3, zz=0, zf=-1)
shot((RK[0], RK[1], 1.0), 46, M(B5, ZR, gx=RK[0], gy=RK[1], gz=0, gf=1, gCarve=0.45, gChip=1, gAwake=0, zpick=1, zsw=0.6, zmouth=2))                      # 0 carving
shot((RK[0], RK[1], 1.0), 34, M(B5, ZR, gx=RK[0], gy=RK[1], gz=0, gf=1, gCarve=1, gAwake=0, gcP=list(RK), gcDraw=0.8, zchalk=1, zpick=0))                 # 1 the circle
shot((RK[0], RK[1], 1.0), 34, M(B5, ZR, gx=RK[0], gy=RK[1], gz=0, gf=1, gCarve=1, gAwake=0.6, gFire=1, gcP=list(RK), gcDraw=1, gcFire=1, gcSmoke=0.4, zfear=1, zbang=1))   # 2 fire
shot((RK[0], RK[1], 1.0), 52, M(B5, ZR, gx=RK[0], gy=RK[1], gz=0, gf=1, gCarve=1, gAwake=1, gHug=1, zhug=1, zmouth=2, gcP=list(RK), gcDraw=1))            # 3 hug
DW = PU('cave') - 3.0
shot(tuple(PAT(DW - 0.6)), 60, M(B5, wu=DW, wGap=1.3, wrun=0.6), night=1)                                                                               # 4 the dwarves at night
shot(tuple(PAT(C2 + 0.3)), 60, M(B5, wu=C2 + 0.2, wGap=1.4, wHop1=0.5, wrun=0.5))                                                                        # 5 hop over the stone
GD = PAT(END - 0.4); D1 = PAT(END - 1.45); ZL = dict(zx=-5.75, zy=-4.5, zz=-61.0, zf=-1)
DOOR = PAT(END - 1.0)
shot((DOOR[0], DOOR[1], DOOR[2] + 1.0), 50, M(B5, ZL, gx=GD[0], gy=GD[1], gz=GD[2], gf=-1, gCatch=1, gHam=1, w1x=D1[0], w1y=D1[1], w1z=D1[2], wf1=1, wSw1=0.75, wHam1=0, wA2=0))   # 6 catch
shot((DOOR[0], DOOR[1], DOOR[2] + 1.0), 50, M(B5, ZL, gx=GD[0], gy=GD[1], gz=GD[2], gf=-1, gPunch=1, gUp=1, gUpFx=0.45, w1x=D1[0], w1y=D1[1], w1z=D1[2], wDown1=0.4, wA2=0, hamP=[D1[0] + 0.6, D1[1] + 0.3, D1[2]]))   # 7 punch + upgrade
shot((-5.9, -4.2, -59.5), 36, M(B5, ZL, zfear=1, zbang=1, gx=GD[0], gy=GD[1], gz=GD[2], gf=-1, gUp=1, w2x=-6.2, w2y=-3.2, w2z=-61.0, wf2=-1, wSw2=0.4, wA1=0, spA=0.8, spRise=0.6, spSw=0.2))   # 8 the spirit rises
shot((-5.9, -4.2, -59.5), 36, M(B5, ZL, zmouth=3, gx=GD[0], gy=GD[1], gz=GD[2], gf=-1, gUp=2, w2x=-6.2, w2y=-3.2, w2z=-61.0, wf2=-1, wDown2=0.3, wA1=0, spA=1, spRise=1, spSw=1.0))   # 9 slam
shot((-15.95, -2.6, -82.5), 56, M(B5, urnP=[-15.95, -2.6, -83.0], urnEmpty=1))                                                                         # 10 the empty urn
shot((RK[0] - 0.5, RK[1] - 0.5, 1.8), 34, M(B5, zx=RK[0], zy=RK[1], zz=0, zf=1, spA=1, spRise=1, spSw=0))   # 11 spirit outside
ep = {'name': 'Day 5 test', 'duration': t, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1, 'data': E23['data'], 'set': E23['set'], 'shots': shots, 'captions': [], 'cards': [], 'flashes': [], 'fadeOut': 0.0}
json.dump(ep, open(os.path.join(ROOT, 'episodes', 'dungeon5', 'test.json'), 'w')); print('ok', t)
