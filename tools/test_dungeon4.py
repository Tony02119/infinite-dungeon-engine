"""Stills of the new pieces of Day 4 (crypt, necromancer, priest, arrow wall, patrol that falls apart and gets back up)."""
import json, os, sys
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
FULL = dict(dgDoor=1, dgStair=1, dgVault=1, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.5, dgCoin1=1, dgPit=1, slN=3, pitJunk=1, pitBones=0)
D4 = M(FULL, dgCrypt=1, dgArrow=1)
shots, t = [], 0.0
def shot(aim, IS, st, cards=None, sy=520):
    global t; cam = A(*aim, 270, sy, IS); shots.append({'t0': t, 't1': t + 1.0, 'cam': [[0, cam[0], cam[1], IS], [1.0, cam[0], cam[1], IS, 'linear']], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 820, 'set': M(DGB, st)}); t += 1.0
c3, c2 = PU(3, 45), PU(2, 45)
D4 = M(FULL, dgCrypt=0, dgArrow=1, peye=1)
SPU = c3 + 6.0; SP = PAT(SPU); import math
def ring(a): return dict(zx=SP[0] + 1.25 * math.cos(a), zy=SP[1] + 1.25 * math.sin(a), zz=SP[2])
shot(tuple(SP), 80, M(D4, ring(2.2), zchalk=1, zf=-1, sumP=SP, sumDraw=0.6, zmouth=2, zears=0.6))                    # 0 Zero draws the circle
shot(tuple(SP), 70, M(D4, ring(2.6), zf=-1, zfear=0.6, sumP=SP, sumDraw=1, sumFire=1, sumSmoke=0.45, nu=SPU, ndir=-1, nRise=0.5, nCast=0.5))   # 1 fire, smoke, he rises
PU0 = c3 + 1.0
_P = PAT(c3 + 7.4); _v = (-6 - _P[0], -6 - _P[1]); _L = math.hypot(*_v); ZB = (_P[0] + _v[0] / _L * 1.5, _P[1] + _v[1] / _L * 1.5, _P[2])
fight = dict(qu=c3 - 0.6, qGap=1.5, qkAtk=1, qaAtk=1, pu=PU0, pN=4, pGap=1.1, pdir=-1, padv=1, pash=3, pStag=0.3, nu=c3 + 6.0, ndir=-1, nCast=0.3, zx=ZB[0], zy=ZB[1], zz=ZB[2], zf=-1)
shot(tuple(PAT(c3 + 2.0)), 40, M(D4, fight, pshat=0.6, qBeam=0.5, qBeamT=PAT(PU0 + 3 * 1.1), zfear=1))                 # 2 the beam on one skeleton
shot(tuple(PAT(c3 + 2.0)), 40, M(D4, fight, pshat=1, praise=0.45, nWisp=0.5, nCast=1, ashP=PAT(PU0 + 3 * 1.1), ashA=1, ashBurn=0.6, zmouth=2, zears=1, zpop=1.08))   # 3 get up
shot(tuple(PAT(c3 + 6.5)), 90, M(D4, fight, pshat=1, praise=1, ashP=PAT(PU0 + 3 * 1.1), ashA=1, zmouth=2, zears=1))      # 4 close on Zero behind the necromancer
cards = []
ep = {'name': 'Day 4 test', 'duration': t, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1, 'data': E23['data'], 'set': E23['set'], 'shots': shots, 'captions': [], 'cards': cards, 'flashes': [], 'fadeOut': 0.0}
json.dump(ep, open(os.path.join(ROOT, 'episodes', 'dungeon4', 'test.json'), 'w'))
print('ok', t)
