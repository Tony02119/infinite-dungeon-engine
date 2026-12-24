"""Infinite Dungeon · Day 4 — "The necromancer", cut on the voice (16 ElevenLabs takes in episodes/dungeon4/voice, sped up 5%).
Votes of Day 3: Instagram @axev03, "Let's get a necromancer to boost the skeletons power" (373 likes); TikTok @moto.k$awx, "trap in the wall when you stand on bad stone
big snake or arrows shoot from the wall behind" (10 likes). Followers: Instagram 23,787 (+437), TikTok 2,347 (+21 over 2,326): +458 XP, 818 / 1,000.
Shares of Day 3 (Instagram only): 95, so 83 + 95 = 178: one new skeleton (the one that could not stand), 78 / 100 towards the next.
Producer's choices (25 Nov 2026): a real fight, 1 knight, 1 archer, 1 priest. The necromancer comes up the spiral in the thief's cloak (answer to the clue of Day 3);
Zero digs him a crypt under coil 3; broken skeletons get back up, except the one the priest's light burns to ash (one death); arrows from the wall in coil 2;
the archer steps on the loose stone, the archer and the priest fall, the knight reaches the door of the Heart room, the skeletons rise behind him.
Zero carries the ashes to the treasure room (rule #5). Hidden clue: the bones are gone from the bottom of the pit (0.5 s). Legendary Hero: 96 days.
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon4'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
WD = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'words.json'))).items()}
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json'))); ALL, DATA = E23['set'], E23['data']
NT = 16
GAP = {k: 0.22 for k in range(1, NT + 1)}; GAP.update({1: 0.3, 2: 0.3, 7: 0.3, 11: 0.3, 12: 1.45, 13: 0.4, 14: 0.3, 16: 0.0})
VGAIN = {}
start, t = {}, 0.15
SKIP = {4}                                                                         # take 4 (the gift, Zero tests it) was cut on 25 Nov at 20:59
for k in range(1, NT + 1):
    start[k] = round(t, 3); t += (PH[k]['dur'] + GAP[k]) if k not in SKIP else 0
W = lambda k, i: round(start[k] + WD[k][i][1], 3)
WE = lambda k, i: round(start[k] + WD[k][i][2], 3)
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 2.0, 2)
PI = math.pi

# ------------------------------------------------------------------ captions: (text, number of spoken words)
CAPS = {
    1: [("THIS GOBLIN\nIS *ZERO*,", 4), ("AND *YOU* BUILD\nHIS DUNGEON.", 5), ("EVERY DAY,", 2), ("YOUR TOP COMMENTS", 3), ("ON *INSTAGRAM*", 2), ("AND *TIKTOK*", 2), ("EACH BUILD\n*ONE THING*.", 4), ("TODAY,\nYOU GAVE HIM", 4), ("AN *ARMY*", 2), ("THAT WON'T\n*STAY DEAD*...", 4), ("AND TONIGHT,", 2), ("!REAL HEROES!\nCAME", 3), ("TO *TEST* IT.", 3)],
    2: [("YOU *VOTED*.", 2), ("ON *INSTAGRAM*,", 2), ("AXEV WROTE:", 2), ("\"LET'S GET\nA *NECROMANCER*", 4), ("TO BOOST THE\nSKELETONS' POWER.\"", 5), ("*373* OF YOU", 7), ("AGREED.", 1), ("ON *TIKTOK*,", 2), ("MOTO ASKED\nFOR *ARROWS*", 4), ("IN THE WALL.", 3), ("SO, AXEV...", 2), ("MOTO...", 1), ("THESE ARE\n*YOURS*.", 3)],
    3: [("ZERO HAD NEVER\n*SUMMONED* ANYTHING", 5), ("BEFORE.", 1), ("HE DREW A *CIRCLE*", 4), ("ON THE STONE...", 3), ("AND WHISPERED\nA NAME.", 4), ("*GREEN FIRE*.", 2), ("BLACK SMOKE.", 2), ("AND OUT OF\nTHE CIRCLE...", 5), ("A !NECROMANCER!.", 2)],
    4: [("HIS *GIFT*\nFOR THE SKELETONS:", 5), ("!BREAK! THEM...", 2), ("AND THEY\nGET *BACK UP*.", 5), ("ZERO TESTED IT.", 3), ("*TWICE*.", 1)],
    5: [("HIS FIRST *SPELL*", 3), ("WAS FOR *YOU*.", 3), ("YOU SHARED\nDAY 3", 4), ("*95* TIMES...", 3), ("AND THE SKELETON\nTHAT COULDN'T STAND", 6), ("FINALLY\n*STOOD UP*.", 3)],
    6: [("THEN ZERO BUILT\nMOTO'S *TRAP*.", 5), ("ONE *LOOSE STONE*...", 3), ("AND BEHIND IT,", 3), ("A WALL FULL\nOF !ARROWS!.", 5)],
    7: [("AND WHILE\nTHEY WORKED,", 4), ("*458* OF YOU\nJOINED.", 8), ("THAT'S *818 XP*", 6), ("FOR *ZERO*.", 2), ("ONLY *182*\nTO GO.", 8)],
    8: [("THEN...\n!MIDNIGHT!.", 2), ("NOT A THIEF.", 3), ("NOT TREASURE\nHUNTERS.", 3), ("A *KNIGHT*.", 2), ("AN *ARCHER*.", 2), ("A *PRIEST*.", 2), ("!REAL HEROES!.", 2)],
    9: [("THE KNIGHT TESTED\n*EVERY STONE*...", 5), ("AND FOUND\nTHE *TRAPDOOR*.", 4), ("THE SLIMES STAYED\n!HUNGRY!.", 4)],
    10: [("THEN THE PATROL\n!CHARGED!.", 4), ("THE *KNIGHT*\nAND THE *ARCHER*", 5), ("CUT THEM DOWN,", 3), ("ONE BY ONE.", 3), ("AND THE PRIEST", 3), ("RAISED HIS *LIGHT*...", 3), ("AND BURNED ONE\nTO !ASH!.", 5)],
    11: [("BUT BEHIND THEM...", 3), ("THE *NECROMANCER*\nWHISPERED:", 3), ("\"*GET UP*.\"", 2), ("AND THEY\n*GOT UP*.", 4), ("ALL BUT !ONE!.", 3)],
    12: [("THE HEROES RAN\nDOWN THE SPIRAL...", 6), ("AND THE *ARCHER*", 3), ("STEPPED ON\n!MOTO'S STONE!.", 4)],
    13: [("THE ARCHER\nAND THE PRIEST", 5), ("!NEVER! GOT UP.", 3), ("THE KNIGHT\nWENT ON *ALONE*,", 5), ("SHIELD FULL\nOF ARROWS,", 4), ("TO THE VERY DOOR", 4), ("OF THE *HEART*...", 3), ("THEN THE SKELETONS\n!ROSE! BEHIND HIM.", 6)],
    14: [("ZERO CARRIED\nTHE *ASHES*", 4), ("DOWN TO THE\n*TREASURE ROOM*.", 5), ("REMEMBER\n*RULE #5*?", 4), ("WE NEVER FORGET\nOUR DEAD.", 5)],
    15: [("FOUR NIGHTS.", 2), ("*9* HEROES.", 2), ("!NONE! CAME OUT...", 3), ("BUT THIS ONE\nCAME *CLOSE*.", 5), ("*96 DAYS*", 3), ("UNTIL THE\n!LEGENDARY HERO!.", 4)],
    16: [("WHAT DO WE\n*BUILD NEXT*?", 5), ("A *TRAP*?", 2), ("A *MONSTER*?", 2), ("YOU *DECIDE*,", 2), ("ON *INSTAGRAM*\nAND *TIKTOK*.", 4), ("DAY 5 STARTS...", 3), ("!NOW!!", 1)],
}
caps = []
for k in range(1, NT + 1):
    if k in SKIP: continue
    assert sum(n for _, n in CAPS[k]) == len(WD[k]), (k, sum(n for _, n in CAPS[k]), len(WD[k]))
    idx = 0
    for j, (txt, n) in enumerate(CAPS[k]):
        t0 = W(k, idx) - 0.04
        t1 = W(k, idx + n) - 0.04 if j + 1 < len(CAPS[k]) else min(start[k + 1] - 0.04 if k < NT else D - 1.45, WE(k, idx + n - 1) + 0.6)
        caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': txt}); idx += n

# ------------------------------------------------------------------ helpers
C30, S30 = 0.8660254, 0.5
cuts, cards, sfx, flashes = [], [], [], []
def A(X, Y, Z, sx, sy, IS):
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + q) / 2, 3), round(Y - Z - (q - p) / 2, 3)]
def K3(*ks): return [[round(t_, 3), p_[0], p_[1], z_] + ([e_] if e_ else []) for t_, p_, z_, e_ in ks]
def cut(t0, cam, **kw): cuts.append((round(t0, 3), cam, kw))
def g(t0, t1, v0, v1, ease='linear'): return ('ramp', t0, t1, v0, v1, ease)
def K(*pairs): return ('keys', [list(p) for p in pairs])
def fx(t0, name): sfx.append([round(max(0, t0), 2), name])
def flash(t0, a=0.85): flashes.append([round(t0, 2), a])
DGB = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1, dgZB=-100, sk=1, skHide=1, dgShield=1, tilt23=1.0)
def dcut(t0, keys, st=None, cy=600, hud=True, **kw):
    cut(t0, keys, night=0, noHud=not hud, logz=True, px=True, drift=kw.pop('drift', 2.0), push=kw.pop('push', 0.0), set=dict(DGB, **(st or {})), cy=cy, **kw)
def scut(t0, t1, X, Y, Z, sx, sy, z0, z1, st=None, ease='sine', end=None, **kw):
    e = end or (X, Y, Z, sx, sy); dcut(t0, K3((0, A(X, Y, Z, sx, sy, z0), z0, None), (t1 - t0, A(e[0], e[1], e[2], e[3], e[4], z1), z1, ease)), st, **kw)
LZ, ZF, VZ = -61.0, -65.5, -83.0
WIDE = A(0, 0, -6, 270, 250, 6.3)
def PZ(u, dz=0.0): p_ = PAT(u); return (p_[0], p_[1], p_[2] + dz)
PLAT = [{'text': 'INSTAGRAM', 'col': '#ff7ac0'}, {'text': 'TIKTOK', 'col': '#5ef2ff'}]
C5, C3, C2, C1, END, CAVEU = PU(5, 45), PU(3, 45), PU(2, 45), PU(1, 45), PU('end'), PU('cave')

# ------------------------------------------------------------------ the state at the end of Day 3, and the new things
FULL = dict(dgDoor=1, dgStair=1, dgVault=1, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.5, dgCoin1=1, dgPit=1, slN=3, pitJunk=1, pitBones=0)
PRE = M(FULL, dgArrow=0)                                                           # morning, before the builds
PC5 = (-1.7, -1.7, -11.9); HC5 = (-2.04, -2.04, -9.86)                            # the pit, the trapdoor
NU = C3 + 6.0; SP = list(PAT(NU))                                                  # the necromancer stands on the circle Zero drew, in coil 3
NEC = dict(nu=NU, ndir=-1)
B4 = M(FULL, dgArrow=1, peye=1, sumP=SP, sumDraw=1)                                # both builds, the chalk circle, the skeletons' eyes green
SEC3 = lambda IS, sy=560: A(*PZ(C3 + 3.0, 0.8), 270, sy, IS)                      # the fight in coil 3
SEC2 = lambda IS, sy=540: A(-2.6, -2.6, -40.6, 270, sy, IS)                       # coil 2, the arrow wall
SEC5 = lambda IS, sy=520: A(*PC5, 270, sy, IS)
ZT = C3 - 1.0; ZP = PZ(ZT, 0.88)                                                   # Zero, in coil 3
def inward(u, d):                                                                  # a point d metres from the heroes' way, towards the inner wall
    q = PAT(u); v = (-6 - q[0], -6 - q[1]); L = math.hypot(*v); return (round(q[0] + v[0] / L * d, 3), round(q[1] + v[1] / L * d, 3), q[2])
ZB3 = inward(C3 + 7.4, 1.5); ZW3 = dict(zx=ZB3[0], zy=ZB3[1], zz=ZB3[2], zf=-1)    # Zero watching the fight, behind the necromancer
ZB2 = inward(C2 + 5.5, 1.4); ZW2 = dict(zx=ZB2[0], zy=ZB2[1], zz=ZB2[2], zf=-1)    # Zero watching his trap
QF = C3 - 0.6; PF = C3 + 1.0; PG4 = 1.1; ASHP = list(PAT(PF + 3 * PG4))             # the knight, the patrol; skeleton no. 3 is the one burnt to ash
def bounce(*ts): return K(*[(ts[0] - 1.0, 1)] + [kk for T_ in ts for kk in ((T_, 1), (T_ + 0.05, 0.92), (T_ + 0.3, 1.08, 'back'), (T_ + 0.6, 1, 'sine'))])

# ================================================================== take 1 · THIS GOBLIN IS ZERO, AND YOU BUILD HIS DUNGEON. EVERY DAY, YOUR TOP COMMENTS ON INSTAGRAM AND TIKTOK EACH BUILD ONE THING. TODAY, YOU GAVE HIM AN ARMY THAT WON'T STAY DEAD... AND TONIGHT, REAL HEROES CAME TO TEST IT.
t1b = W(1, 4) - 0.08; t1c = W(1, 9) - 0.08; t1d = W(1, 22) - 0.08; t1e = W(1, 32) - 0.08
dcut(0.0, K3((0, A(*ZP, 270, 600, 96), 96, None), (t1b, A(*ZP, 270, 600, 108), 108, 'sine')), M(B4, zu=ZT, zmouth=2, zears=0.9, zglow=1, tilt23=0.4,
     dgLab=[{'x': ZP[0], 'y': ZP[1], 'z': ZP[2] + 0.4, 'text': 'ZERO', 'sub': 'THE GOBLIN', 't0': round(W(1, 3) - 0.03, 2), 'dx': 92, 'dy': -40, 'size': 40, 'col': '#8fd45a'}]), cy=830, hud=False)
fx(0.0, 'impact'); fx(0.0, 'bones'); fx(W(1, 3), 'pop')
dcut(t1b, K3((0, A(*ZP, 270, 600, 108), 108, None), (t1c - t1b, WIDE, 6.3, 'inout')), M(B4, zu=ZT, zmouth=2, zears=0.9, tilt23=g(t1b, t1c, 0.4, 2.2)), cy=780, hud=False)
fx(t1b, 'whoosh'); fx(t1b + 0.3, 'wind')
dcut(t1c, K3((0, WIDE, 6.3, None), (t1d - t1c, A(0, 0, -6, 270, 250, 6.7), 6.7, 'sine')), M(B4, dgGhost=g(W(1, 15) - 0.1, W(1, 17) + 0.4, 0, 2), dgQ=1, dgGmax=2, dgOrd=0, dgGLab=PLAT, tilt23=2.2), cy=790, hud=False, wide=True)
fx(W(1, 15), 'pop'); fx(W(1, 17), 'pop')
dcut(t1d, K3((0, SEC3(40), 40, None), (t1e - t1d, SEC3(48), 48, 'inout')), M(B4, NEC, ZW3, pu=PF, pN=4, pGap=PG4, pdir=-1, pwalk=0, nCast=K((t1d, 0.2), (W(1, 27), 1, 'out')), nWisp=g(W(1, 27), W(1, 31) + 0.4, 0, 1),
     pshat=K((t1d, 0), (t1d + 0.2, 0), (t1d + 0.9, 1)), praise=K((t1d, 0), (W(1, 28), 0), (W(1, 31) + 0.4, 1)), zmouth=2, zears=1, zwig=1, zpop=bounce(W(1, 31)), tilt23=1.0), cy=820, hud=False, shakes=[[0.35, 4]])
fx(t1d + 0.25, 'smash'); fx(t1d + 0.3, 'bones'); fx(W(1, 28), 'zap'); fx(W(1, 29), 'bones')
HQ = CAVEU - 4.0
dcut(t1e, K3((0, A(*PZ(HQ - 1.5, 1.0), 270, 520, 44), 44, None), (start[2] - 0.06 - t1e, A(*PZ(HQ - 0.4, 1.0), 270, 520, 54), 54, 'sine')), M(B4, qu=g(t1e, start[2], HQ - 1.4, HQ), qGap=1.5, tilt23=1.2), cy=800, hud=False)
fx(t1e, 'hush'); fx(t1e + 0.2, 'steps'); fx(W(1, 34), 'shing')

# ================================================================== take 2 · YOU VOTED. ON INSTAGRAM, AXEV WROTE "LET'S GET A NECROMANCER TO BOOST THE SKELETONS' POWER". 373 OF YOU AGREED. ON TIKTOK, MOTO ASKED FOR ARROWS IN THE WALL. SO, AXEV... MOTO... THESE ARE YOURS.
a = start[2] - 0.06; b = W(2, 32) - 0.08; f2 = start[3] - 0.06
scut(a, b, *ZP, 270, 600, 70, 80, M(PRE, zu=ZT, zlooky=-1, zears=0.6, zlook=0.2, tilt23=0.4), cy=830, hud=False)
cards.append({'type': 'mlc', 't0': round(a + 0.1, 2), 't1': round(W(2, 2) - 0.1, 2), 'y': 230, 'text': 'A NECROMANCER', 'head': 'MOST LIKED ON INSTAGRAM'})
cards.append({'type': 'comment', 't0': round(W(2, 2) - 0.08, 2), 't1': round(W(2, 23) - 0.12, 2), 'y': 228, 'user': 'axev03', 'text': 'Let’s get a necromancer to boost the skeletons power', 'likes': 373, 'plat': 'INSTAGRAM', 'platCol': '#ff7ac0'})
cards.append({'type': 'comment', 't0': round(W(2, 23) - 0.08, 2), 't1': round(b - 0.1, 2), 'y': 228, 'user': 'moto.k$awx', 'text': 'trap in the wall when you stand on bad stone big snake or arrows shoot from the wall behind', 'likes': 10, 'plat': 'TIKTOK', 'platCol': '#5ef2ff'})
fx(a + 0.3, 'pop'); fx(W(2, 2), 'pop'); fx(W(2, 21), 'chime'); fx(W(2, 23), 'pop')
scut(b, f2, *ZP, 270, 600, 118, 132, M(PRE, zu=ZT, zmouth=K((b, 0), (W(2, 35), 0), (W(2, 35) + 0.02, 2)), zears=1, zwig=1, zpick=g(W(2, 36), W(2, 37), 0, 1), zsw=0.8, tilt23=0.4), cy=830, hud=False)
fx(W(2, 33), 'chime'); fx(W(2, 37), 'shing')

# ================================================================== take 3 · ZERO HAD NEVER SUMMONED ANYTHING BEFORE. HE DREW A CIRCLE ON THE STONE... AND WHISPERED A NAME. GREEN FIRE. BLACK SMOKE. AND OUT OF THE CIRCLE... A NECROMANCER.
a = start[3] - 0.06; b = W(3, 6) - 0.08; WH = W(3, 13); c = W(3, 17) - 0.08; SMK = W(3, 19); OUT = W(3, 21); NECW = W(3, 27); f3 = start[4] - 0.06
R0 = 1.3; TH0 = -PI / 2
def ring(th, r=R0): return (round(SP[0] + r * math.cos(th), 3), round(SP[1] + r * math.sin(th), 3))
def fdir(th): return 1 if -(math.sin(th) + math.cos(th)) > 0 else -1                 # which way he faces, going round the circle anticlockwise
NL = 28; LAP = [(b + (WH - 0.15 - b) * i / NL, TH0 + 2 * PI * i / NL) for i in range(NL + 1)]
p0 = ring(TH0); p1 = ring(TH0, R0 + 1.2)
ZS = dict(zx=K(*[(a, p0[0]), (b, p0[0])] + [(t_, ring(th)[0]) for t_, th in LAP] + [(c, p0[0]), (c + 0.35, p1[0], 'out')]),
          zy=K(*[(a, p0[1]), (b, p0[1])] + [(t_, ring(th)[1]) for t_, th in LAP] + [(c, p0[1]), (c + 0.35, p1[1], 'out')]), zz=SP[2],
          zf=K(*[(a, -1), (b - 0.01, -1)] + [(t_, fdir(th)) for t_, th in LAP[:-1]] + [(WH - 0.1, -1), (c, -1)]),
          zrun=K((a, 0), (b, 0), (b + 0.15, 0.45), (WH - 0.3, 0.45), (WH - 0.1, 0), (c, 0), (c + 0.05, 0.9), (c + 0.4, 0)),
          zchalk=K((a, 1), (c, 1), (c + 0.02, 0)), zlook=K((a, -1), (a + 0.6, 1), (a + 1.2, -1), (b, 0.5)), zears=K((a, -0.5), (WH, -0.5), (WH + 0.1, -0.9), (c, -0.9), (c + 0.1, 1), (NECW, 1)),
          zfear=K((a, 0.3), (b, 0.3), (b + 0.2, 0), (c, 0), (c + 0.08, 1), (NECW, 1), (NECW + 0.3, 0)), zbang=K((a, 0), (c, 0), (c + 0.25, 1), (c + 1.0, 1), (c + 1.2, 0)),
          zmouth=K((a, 0), (WH, 0), (WH + 0.02, 1), (c, 1), (c + 0.02, 3), (NECW + 0.3, 3), (NECW + 0.32, 2)), zlooky=K((a, 0), (WH, 0), (WH + 0.2, 0.7), (c, 0.7), (c + 0.1, -0.3)))
SUMK = dict(sumP=SP, sumDraw=K((a, 0), (b, 0), (WH - 0.15, 1)), sumFire=K((a, 0), (c, 0), (c + 0.35, 1, 'out'), (NECW + 0.6, 1), (f3, 0.5)), sumSmoke=K((a, 0), (SMK - 0.1, 0), (NECW + 0.6, 1)))
NECK = dict(nu=NU, ndir=-1, nRise=K((a, 0), (OUT, 0), (NECW + 0.2, 1, 'out')), nCast=K((a, 0.3), (NECW, 0.3), (NECW + 0.3, 0.8, 'out')))
SPZ = (SP[0], SP[1], SP[2] + 0.7); SPN = (SP[0], SP[1], SP[2] + 1.3)
dcut(a, K3((0, A(*SPZ, 270, 560, 90), 90, None), (b - a, A(*SPZ, 270, 560, 86), 86, 'sine'), (c - a, A(*SPZ, 270, 560, 76), 76, 'inout')), M(PRE, ZS, SUMK, NECK, sumA=1, tilt23=0.8), cy=820)
dcut(c, K3((0, A(*SPZ, 270, 560, 76), 76, None), (OUT - c, A(*SPZ, 270, 580, 70), 70, 'sine'), (f3 - c, A(*SPN, 270, 600, 98), 98, 'inout')), M(PRE, ZS, SUMK, NECK, sumA=1, tilt23=0.8,
     dgLab=[{'x': SP[0], 'y': SP[1], 'z': SP[2] + 2.1, 'text': 'THE NECROMANCER', 'sub': '@axev03', 'subSize': 15, 't0': round(NECW, 2), 'dx': 0, 'dy': -150, 'size': 34, 'col': '#8af59a'}]), cy=840, shakes=[[0.1, 4]])
fx(a, 'hush'); fx(a + 0.3, 'squeak'); fx(b, 'stone'); fx(b + 0.9, 'stone'); fx(WH, 'wind'); fx(c, 'ignite'); fx(c + 0.05, 'zap'); fx(c + 0.1, 'squeak'); fx(SMK, 'whoosh'); fx(NECW - 0.3, 'growl'); fx(NECW, 'impact'); fx(NECW + 0.05, 'chime'); flash(c, 0.25); flash(NECW, 0.2)

# ================================================================== take 5 · HIS FIRST SPELL WAS FOR YOU. YOU SHARED DAY 3 NINETY-FIVE TIMES... AND THE SKELETON THAT COULDN'T STAND FINALLY STOOD UP.
a = start[5] - 0.06; b = W(5, 6) - 0.08; f5 = start[6] - 0.06
NP = PZ(NU, 1.3)
dcut(a, K3((0, A(*NP, 270, 560, 84), 84, None), (b - a, A(*NP, 270, 560, 98), 98, 'inout')), M(B4, NEC, nCast=g(a, a + 0.8, 0.2, 1, 'out'), sumFire=g(a, a + 0.6, 0, 0.5)), cy=820)
fx(a, 'zap'); fx(W(5, 5), 'chime')
PS5 = C3 + 4.5; PQ = PZ(PS5 + 1.2, 0.9)
dcut(b, K3((0, A(*PQ, 270, 560, 46), 46, None), (f5 - b, A(*PQ, 270, 560, 56), 56, 'sine')), M(B4, pu=PS5, pN=4, pGap=1.1, pdir=-1, pwalk=0, peye=1, prise=K((b, 0.3), (W(5, 18), 0.3), (W(5, 20) + 0.3, 1, 'out')), tilt23=0.8), cy=820)
cards.append({'type': 'count', 't0': round(W(5, 10) - 0.05, 2), 't1': round(W(5, 14) - 0.1, 2), 'y': 280, 'n': 95, 'dur': 0.9, 'suffix': '', 'sub': 'SHARES OF DAY 3'})
cards.append({'type': 'evo', 't0': round(W(5, 20) + 0.4, 2), 't1': round(f5 - 0.1, 2), 'y': 280, 'head': 'NEXT SKELETON', 'sub': '22 SHARES TO GO', 'count': '78 / 100 SHARES', 'frac': 0.78})
fx(W(5, 10), 'pops'); fx(W(5, 18), 'bones'); fx(W(5, 20), 'chime'); fx(W(5, 20) + 0.4, 'pop')

# ================================================================== take 6 · THEN ZERO BUILT MOTO'S TRAP. ONE LOOSE STONE... AND BEHIND IT, A WALL FULL OF ARROWS.
a = start[6] - 0.06; b = W(6, 8) - 0.08; f6 = start[7] - 0.06
PLT = PZ(C2); ZA = C2 - 0.9
dcut(a, K3((0, A(*PLT, 270, 540, 70), 70, None), (b - a, A(*PLT, 270, 540, 78), 78, 'inout')), M(B4, zu=ZA, zf=1, zpick=1, zsw=g(a, W(6, 5), 0, (W(6, 5) - a) / 0.4), dgArrow=g(W(6, 5), W(6, 7) + 0.3, 0, 0.12), dgPlate=0, tilt23=0.8), cy=800)
fx(a + 0.2, 'hammer'); fx(a + 0.6, 'stone'); fx(W(6, 7), 'thud')
TRY = W(6, 12); ZPL = PZ(C2, 0.6)
dcut(b, K3((0, SEC2(44), 44, None), (TRY - b, A(*ZPL, 270, 560, 54), 54, 'inout'), (f6 - b, A(*ZPL, 270, 560, 60), 60, 'sine')), M(B4, zu=K((b, ZA), (W(6, 9), ZA), (TRY - 0.05, C2, 'inout')), zf=1, zrun=K((b, 0), (W(6, 9), 0), (W(6, 9) + 0.1, 0.5), (TRY - 0.1, 0.5), (TRY, 0)),
     dgArrow=g(W(6, 9), TRY - 0.1, 0.12, 1), dgPlate=K((b, 0), (TRY - 0.05, 0), (TRY + 0.05, 1), (f6 - 0.3, 1), (f6, 0)), qVolley=g(TRY + 0.1, TRY + 1.1, 0, 1), qVT=[list(PZ(C2 - 1.1, 0.5)), list(PZ(C2 + 1.0, 0.4))],
     zfear=K((b, 0), (TRY + 0.1, 0), (TRY + 0.2, 1), (TRY + 1.3, 1), (TRY + 1.5, 0)), zbang=K((b, 0), (TRY + 0.1, 0), (TRY + 0.35, 1), (TRY + 1.2, 1), (TRY + 1.4, 0)), zmouth=K((b, 2), (TRY, 2), (TRY + 0.02, 3), (TRY + 1.4, 3), (TRY + 1.42, 2)), zears=K((b, 1), (TRY, 1), (TRY + 0.1, -1), (TRY + 1.4, -1), (TRY + 1.7, 0.6)), tilt23=1.0,
     dgLab=[{'x': PLT[0], 'y': PLT[1], 'z': PLT[2], 'text': 'THE ARROW WALL', 'sub': '@moto.k$awx', 'subSize': 15, 't0': round(W(6, 15), 2), 'dx': 0, 'dy': 130, 'size': 30, 'col': '#5ef2ff'}]), cy=820)
for i in range(4): fx(W(6, 9) + 0.2 * i, 'clink')
fx(TRY, 'clink'); fx(TRY + 0.05, 'creak'); fx(TRY + 0.15, 'arrows'); fx(TRY + 0.3, 'squeak')
fx(W(6, 15), 'chime'); flash(W(6, 15), 0.2)

# ================================================================== take 7 · AND WHILE THEY WORKED, 458 OF YOU JOINED. THAT'S 818 XP FOR ZERO. ONLY 182 TO GO.
a = start[7] - 0.06; b = W(7, 12) - 0.08; c = W(7, 20) - 0.08; f7 = start[8] - 0.06
dcut(a, K3((0, WIDE, 6.3, None), (b - a, A(0, 0, -6, 270, 260, 6.9), 6.9, 'sine')), M(B4, tilt23=2.2), cy=800)
cards.append({'type': 'count', 't0': round(W(7, 4) - 0.05, 2), 't1': round(b - 0.1, 2), 'y': 300, 'n': 458, 'dur': 1.0, 'suffix': '', 'sub': 'NEW FOLLOWERS', 'color': '#8fd45a'})
fx(a, 'wind'); fx(W(7, 4), 'pops')
ZP2 = PZ(ZA, 0.88)
dcut(b, K3((0, A(*ZP2, 270, 600, 84), 84, None), (c - b, A(*ZP2, 270, 600, 96), 96, 'sine')), M(B4, zu=ZA, zf=1, zmouth=2, zears=1, zwig=1, zglow=1, zpop=K((b, 1), (W(7, 17), 1), (W(7, 17) + 0.05, 0.9), (W(7, 17) + 0.35, 1.06, 'back'), (W(7, 17) + 0.7, 1, 'sine')), tilt23=0.4,
     dgLab=[{'x': ZP2[0], 'y': ZP2[1], 'z': ZP2[2] + 0.5, 'text': '+458 XP', 't0': round(W(7, 13) - 0.03, 2), 'dx': 0, 'dy': -96, 'size': 46, 'col': '#8fd45a'}]), cy=760)
fx(W(7, 13), 'evolve'); fx(W(7, 17), 'chime'); flash(W(7, 17), 0.2)
dcut(c, K3((0, A(*ZP2, 270, 640, 46), 46, None), (f7 - c, A(*ZP2, 270, 640, 50), 50, 'sine')), M(B4, zu=ZA, zf=1, zmouth=2, zears=1, zglow=1, tilt23=0.8), cy=820)
cards.append({'type': 'evo', 't0': round(c + 0.02, 2), 't1': round(f7 - 0.1, 2), 'y': 280, 'head': 'NEXT EVOLUTION', 'sub': '182 XP TO GO', 'count': '818 / 1,000 XP', 'frac': 0.818})
fx(c, 'pop')

# ================================================================== take 8 · THEN... MIDNIGHT. NOT A THIEF. NOT TREASURE HUNTERS. A KNIGHT. AN ARCHER. A PRIEST. REAL HEROES.
a = start[8] - 0.06; b = W(8, 9) - 0.08; c = W(8, 11) - 0.08; d = W(8, 13) - 0.08; e = W(8, 14) - 0.08; f8 = start[9] - 0.06
NIGHT = M(B4, dgTorch=1)
dcut(a, K3((0, A(-20, -20, 8, 270, 600, 7.0), 7.0, None), (b - a, A(-20, -20, 8, 270, 600, 7.6), 7.6, 'sine')), M(NIGHT, qu=g(a, f8, HQ - 6.0, HQ - 1.0), qGap=1.5, qwalk=1, tilt23=2.0), cy=800)
fx(a, 'wind'); fx(W(8, 1), 'bell'); fx(W(8, 2) + 0.1, 'hush')
def hq(t_): return HQ - 6.0 + 5.0 * min(1, max(0, (t_ - a) / (f8 - a)))
HSET = dict(qu=g(a, f8, HQ - 6.0, HQ - 1.0), qGap=1.5)
for t0_, t1_, i, txt, col in ((b, c, 0, 'THE KNIGHT', '#ff8a8a'), (c, d, 1, 'THE ARCHER', '#ffd43b'), (d, e, 2, 'THE PRIEST', '#fff2b0')):
    p = PZ(hq(t0_) - 1.5 * i, 1.2); p1 = PZ(hq(t1_) - 1.5 * i, 1.2)
    scut(t0_, t1_, *p, 270, 520, 120, 132, M(NIGHT, HSET, qpAtk=0.3 if i == 2 else 0), cy=820, end=(*p1, 270, 520))
    fx(t0_, 'shing' if i == 0 else 'whoosh' if i == 1 else 'chime')
p = PZ(hq(e) - 1.5, 0.9); p1 = PZ(hq(f8) - 1.5, 0.9)
scut(e, f8, *p, 270, 560, 56, 62, M(NIGHT, HSET, qLight=0.25), cy=820, end=(*p1, 270, 560))
fx(e, 'impact')

# ================================================================== take 9 · THE KNIGHT TESTED EVERY STONE... AND FOUND THE TRAPDOOR. THE SLIMES STAYED HUNGRY.
a = start[9] - 0.06; FOUND = W(9, 8); b = W(9, 9) - 0.08; CLUE = W(9, 12) + 0.25; f9 = start[10] - 0.06
QS = dict(qGap=1.5, qrun=0)
dcut(a, K3((0, A(*HC5, 270, 520, 62), 62, None), (b - a, A(*HC5, 270, 520, 70), 70, 'sine')), M(NIGHT, QS, qu=K((a, C5 - 1.6), (FOUND - 0.2, C5 - 0.5, 'out'), (b, C5 + 0.4)), qkAtk=K((a, 0), (a + 0.3, 1), (FOUND, 1), (FOUND + 0.1, 0)),
     qSide=K((a, 0), (FOUND + 0.1, 0), (b, 1, 'sine')), dgHatchSeam=K((a, 0.16), (FOUND - 0.1, 0.16), (FOUND, 0.8), (b, 0.5)), tilt23=0.6), cy=800)
for i in range(3): fx(a + 0.35 + 0.45 * i, 'clink')
fx(FOUND, 'creak'); flash(FOUND, 0.1)
dcut(b, K3((0, SEC5(44), 44, None), (CLUE - b, SEC5(50), 50, 'sine')), M(NIGHT, qu=C5 + 1.5, qGap=1.5, qSide=1, slLook=-1, slMouth=K((b, 1), (W(9, 12), 1), (W(9, 12) + 0.25, 0))), cy=820)
fx(W(9, 11), 'growl')
GSL = (-1.6, -1.6, -13.9)                                                          # the hidden clue: the bottom of the pit, no bones any more
dcut(CLUE, K3((0, A(-2.6, -1.4, -13.6, 270, 520, 96), 96, None), (f9 - CLUE, A(-2.6, -1.4, -13.6, 270, 520, 100), 100, 'sine')), M(NIGHT, slLook=-1, dgAmb=0.85), cy=820)
fx(CLUE, 'drip')

# ================================================================== take 10 · THEN THE PATROL CHARGED. THE KNIGHT AND THE ARCHER CUT THEM DOWN, ONE BY ONE. AND THE PRIEST RAISED HIS LIGHT... AND BURNED ONE TO ASH.
a = start[10] - 0.06; CH = W(10, 3); KO0 = W(10, 9); KO1 = W(10, 14) + 0.3; RAISE = W(10, 18); BURN = W(10, 22); ASHW = W(10, 25); f10 = start[11] - 0.06
FIGHT = dict(qu=QF, qGap=1.25, pN=4, pGap=PG4, pdir=-1, padv=1, pflare=1, pash=3, pStag=0.3, ashP=ASHP)
FEND = A(*PZ(PF + 2.0, 0.9), 270, 540, 54)
FC = lambda IS: A(*PZ(C3 + 1.0, 0.8), 270, 560, IS)
dcut(a, K3((0, FC(38), 38, None), (KO1 - a, FC(42), 42, 'sine'), (f10 - a, FEND, 54, 'inout')), M(NIGHT, NEC, ZW3, FIGHT, pu=K((a, PF + 4.0), (CH + 0.6, PF, 'out')),
     qkAtk=K((a, 0), (CH, 0), (CH + 0.2, 1), (KO1 + 0.4, 1), (KO1 + 0.6, 0)), qaAtk=K((a, 0), (CH, 0), (CH + 0.2, 1), (KO1 + 0.4, 1), (KO1 + 0.6, 0)),
     pshat=K((a, 0), (KO0, 0), (KO1, 0.62), (BURN + 0.1, 0.62), (BURN + 0.45, 1)), qpAtk=K((a, 0), (RAISE - 0.4, 0), (RAISE, 1)),
     qLight=K((a, 0), (RAISE - 0.3, 0), (RAISE + 0.2, 0.35), (BURN, 0.35), (BURN + 0.15, 0.7), (f10, 0.25)), qBeam=K((a, 0), (BURN - 0.05, 0), (BURN + 0.25, 0.5), (ASHW + 0.3, 0.97), (ASHW + 0.4, 1)), qBeamT=ASHP,
     ashA=K((a, 0), (BURN + 0.35, 0), (ASHW + 0.3, 1)), ashBurn=K((a, 0), (BURN + 0.2, 0), (BURN + 0.5, 1)), nCast=0.3,
     zfear=K((a, 0.4), (CH, 0.4), (CH + 0.2, 0.8), (BURN, 0.8), (BURN + 0.1, 1)), zbang=K((a, 0), (BURN, 0), (BURN + 0.25, 1), (f10, 1)), zears=-0.6), cy=820, shakes=[[round(BURN + 0.2 - a, 2), 7]])
fx(a, 'march'); fx(CH, 'march'); fx(CH + 0.3, 'clash')
for i in range(3): T_ = KO0 + (KO1 - KO0) * ((0.25 + 0.3 * i) / 1.5) / 0.62; fx(T_ - 0.05, 'clash' if i % 2 == 0 else 'crossbow'); fx(T_ + 0.05, 'bones')
fx(RAISE - 0.3, 'riser'); fx(BURN, 'zap'); fx(BURN + 0.2, 'fire'); fx(BURN + 0.25, 'impact'); flash(BURN + 0.2, 0.6); fx(ASHW, 'fire')

# ================================================================== take 11 · BUT BEHIND THEM... THE NECROMANCER WHISPERED: GET UP. AND THEY GOT UP. ALL BUT ONE.
a = start[11] - 0.06; GET = W(11, 6); ROSE = W(11, 10); ONE = W(11, 12) - 0.08; f11 = start[12] - 0.06
AFT10 = M(NIGHT, NEC, ZW3, qu=QF, qGap=1.25, pu=PF, pN=4, pGap=PG4, pdir=-1, pash=3, pshat=1, pStag=0.3, pRStag=0.22, ashP=ASHP, ashA=1)
NEND = A(*PZ(NU - 1.8, 1.1), 270, 560, 64)
dcut(a, K3((0, FEND, 54, None), (ONE - a, NEND, 64, 'inout')), M(AFT10, nCast=K((a, 0.3), (GET - 0.1, 0.3), (GET + 0.3, 1, 'out')), nWisp=g(GET, ROSE + 0.7, 0, 1),
     praise=K((a, 0), (ROSE - 0.3, 0), (ROSE + 1.0, 1, 'out')), padv=0, qFear=K((a, 0), (ROSE, 0), (ROSE + 0.3, 1)), ashBurn=0.6,
     zmouth=K((a, 3), (ROSE, 3), (ROSE + 0.02, 2)), zears=K((a, -0.4), (ROSE, -0.4), (ROSE + 0.2, 1)), zwig=K((a, 0), (ROSE, 0), (ROSE + 0.1, 1)), zfear=K((a, 0.6), (ROSE, 0.6), (ROSE + 0.2, 0)), zpop=bounce(ROSE + 0.3, ROSE + 0.9)), cy=820)
fx(a, 'hush'); fx(GET - 0.1, 'zap'); fx(GET, 'growl'); fx(ROSE - 0.2, 'bones'); fx(ROSE + 0.2, 'bones'); fx(ROSE + 0.5, 'bones'); fx(ROSE + 0.4, 'squeak')
AZ = ((ASHP[0] + ZB3[0]) / 2, (ASHP[1] + ZB3[1]) / 2, ASHP[2] + 0.6)
dcut(ONE, K3((0, A(*AZ, 270, 560, 62), 62, None), (f11 - ONE, A(*AZ, 270, 560, 72), 72, 'sine')), M(AFT10, praise=1, padv=0, qFear=1, ashBurn=K((ONE, 1), (f11, 0.5)), zmouth=0, zears=-1, zlooky=0.6, zlook=-0.6, zf=-1), cy=820)
fx(ONE, 'fire'); fx(ONE + 0.3, 'wind')

# ================================================================== take 12 · THE HEROES RAN DOWN THE SPIRAL... AND THE ARCHER STEPPED ON MOTO'S STONE.
a = start[12] - 0.06; b = W(12, 7) - 0.08; STEP = W(12, 11); VO = STEP + 0.25; VE = VO + 1.0; f12 = start[13] - 0.06
QG = 1.6
def qk(t_): return QF if t_ < a else min(C2 + QG, QF + (C2 + QG - QF) * min(1, (t_ - a) / (STEP - a)))
RUN = dict(qu=K(*[(a + (STEP - a) * i / 10, round(qk(a + (STEP - a) * i / 10), 3)) for i in range(11)]), qGap=QG, qrun=K((a, 1), (STEP - 0.15, 1), (STEP, 0)), qFear=0.6,
           pu=PF, pN=4, pGap=PG4, pdir=-1, pshat=1, praise=1, pash=3, ashP=ASHP, ashA=1)
dcut(a, K3((0, A(*PZ(QF + 1.0, 0.8), 270, 520, 30), 30, None), (b - a, A(-2.5, -2.5, -38.5, 270, 520, 27), 27, 'inout')), M(B4, NEC, RUN, ZW2, dgArrow=1), cy=800)
fx(a, 'steps'); fx(a + 0.4, 'march')
dcut(b, K3((0, A(*PZ(C2, 0.4), 270, 520, 56), 56, None), (STEP - b, A(*PZ(C2, 0.4), 270, 520, 66), 66, 'inout'), (f12 - b, SEC2(46, 520), 46, 'inout')), M(B4, RUN, ZW2, dgArrow=1, dgPlate=K((b, 0), (STEP - 0.02, 0), (STEP + 0.08, 1)),
     zfear=K((b, 0.4), (VO + 0.5, 0.4), (VO + 0.7, 0)), zmouth=K((b, 0), (VO + 0.6, 0), (VO + 0.62, 2)), zears=K((b, -0.3), (VO + 0.6, -0.3), (VO + 0.8, 1)), zwig=K((b, 0), (VO + 0.7, 0), (VO + 0.8, 1)), zpop=bounce(VO + 0.8, VO + 1.45),
     qVolley=K((b, 0), (VO, 0), (VE, 1, 'linear')), qaDown=K((b, 0), (VO + 0.35, 0), (VO + 0.75, 1, 'out')), qpDown=K((b, 0), (VO + 0.55, 0), (VO + 0.95, 1, 'out')), qkArrows=K((b, 0), (VO + 0.2, 0), (VE, 1)),
     qkf=K((b, 1), (VO + 0.1, 1), (VO + 0.12, -1))), cy=820, shakes=[[round(VO - b, 2), 7]])
fx(STEP, 'clink'); fx(STEP + 0.08, 'creak'); fx(VO - 0.05, 'crossbow'); fx(VO, 'arrows'); fx(VO + 0.3, 'arrows'); fx(VO + 0.45, 'clash'); fx(VO + 0.7, 'thud'); fx(VO + 0.95, 'thud'); fx(VO + 0.9, 'squeak'); flash(VO, 0.35)
SPEC = VO

# ================================================================== take 13 · THE ARCHER AND THE PRIEST NEVER GOT UP. THE KNIGHT WENT ON ALONE, SHIELD FULL OF ARROWS, TO THE VERY DOOR OF THE HEART... THEN THE SKELETONS ROSE BEHIND HIM.
a = start[13] - 0.06; b = W(13, 8) - 0.08; c = W(13, 17) - 0.08; d = W(13, 24) - 0.08; TURN = W(13, 27); POOF = W(13, 29) + 0.45; f13 = start[14] - 0.06
DOWN = dict(qu=C2 + QG, qGap=QG, qaDown=1, qpDown=1, qkArrows=1, dgArrow=1, dgPlate=1)
p = PZ(C2 + 0.4, 0.6)
scut(a, b, *p, 270, 540, 80, 88, M(B4, DOWN, qkf=-1, qFear=0.5), cy=820)
fx(a, 'hush'); fx(a + 0.3, 'wind')
K0, K1 = C1 - 4.0, C1 + 5.0
def kn(t_): return K0 + (K1 - K0) * min(1, max(0, (t_ - b) / (c - b)))
p = PZ(kn(b), 1.0); p1 = PZ(kn(c), 1.0)
scut(b, c, *p, 270, 540, 56, 60, M(B4, DOWN, qku=g(b, c, K0, K1), qkArrows=1, qkf=1), cy=820, end=(*p1, 270, 540))
fx(b, 'steps'); fx(b + 1.6, 'steps')
KE = END - 1.3; DOOR = PZ(KE, 1.0)
ZL = dict(zx=-5.75, zy=-4.5, zz=LZ, zf=-1)
dcut(c, K3((0, A(*DOOR, 270, 560, 50), 50, None), (d - c, A(*DOOR, 270, 560, 58), 58, 'inout')), M(B4, DOWN, ZL, qku=g(c, d - 0.5, KE - 2.5, KE, 'out'), qkArrows=1, qkf=1, qkAtk=0, dgHeart=1, zfear=1), cy=820)
fx(c, 'steps'); fx(W(13, 23), 'heart')
PB = KE - 1.2
dcut(d, K3((0, A(*DOOR, 270, 560, 58), 58, None), (f13 - d, A(*DOOR, 270, 560, 66), 66, 'inout')), M(B4, DOWN, qku=KE, qkArrows=1, qkf=K((d, 1), (TURN, 1), (TURN + 0.05, -1)), qFear=K((d, 0), (TURN, 0), (TURN + 0.2, 1)),
     qkA=K((d, 1), (POOF + 0.15, 1), (POOF + 0.17, 0)), qkPoof=K((d, 0), (POOF - 0.1, 0), (POOF + 0.9, 1)), kshP=list(PAT(KE)), kshA=K((d, 0), (POOF + 0.15, 0), (POOF + 0.17, 1)),
     skHide=0, sk=K((d, 0), (W(13, 25), 0), (W(13, 28) + 0.3, 1)), skEye=1, skAdv=K((d, 0), (TURN, 0), (POOF, 1)), **ZL,
     zfear=K((d, 1), (W(13, 27), 1), (W(13, 27) + 0.3, 0)), zmouth=K((d, 3), (W(13, 27), 3), (W(13, 27) + 0.02, 2)), zears=K((d, -0.8), (W(13, 27), -0.8), (W(13, 27) + 0.2, 1)), zpop=bounce(POOF + 0.4)), cy=820, shakes=[[round(POOF - d, 2), 9]])
fx(W(13, 26), 'bones'); fx(W(13, 27), 'bones'); fx(TURN, 'squeak'); fx(POOF - 0.1, 'clash'); fx(POOF, 'smash'); fx(POOF + 0.05, 'bones'); flash(POOF, 0.45)
KSH = list(PAT(KE))

# ================================================================== take 14 · ZERO CARRIED THE ASHES DOWN TO THE TREASURE ROOM. REMEMBER RULE #5? WE NEVER FORGET OUR DEAD.
a = start[14] - 0.06; b = W(14, 9) - 0.08; f14 = start[15] - 0.06
Z0, Z1 = (-14.6, -0.3), (-15.7, -1.5)
def zpos(t_): u = min(1, max(0, (t_ - a) / (b + 0.6 - a))); return [round(Z0[i] + (Z1[i] - Z0[i]) * u, 3) for i in (0, 1)]
ZW = dict(zx=g(a, b + 0.6, Z0[0], Z1[0]), zy=g(a, b + 0.6, Z0[1], Z1[1]), zz=VZ, zf=-1)
p = (*zpos(a), VZ + 0.9); p1 = (*zpos(b), VZ + 0.9)
scut(a, b, *p, 270, 560, 60, 66, M(B4, ZW, zurn=1, zrun=0.25, zears=-0.6, dgEngr=0.5, kshP=KSH), cy=820, end=(*p1, 270, 560))
fx(a + 0.2, 'steps')
URN = (-15.95, -2.6, VZ)
dcut(b, K3((0, A(-16.0, -2.2, -82.3, 270, 540, 50), 50, None), (f14 - b, A(-16.0, -2.2, -82.3, 270, 540, 56), 56, 'sine')), M(B4, ZW, zurn=K((b, 1), (b + 0.6, 1), (b + 0.62, 0)), urnP=list(URN), urnA=K((b, 0), (b + 0.6, 0), (b + 0.62, 1)), urnGlow=g(W(14, 13), W(14, 17), 0, 1),
     zears=-0.6, dgEngr=g(W(14, 13), W(14, 17), 0.5, 1)), cy=820)
cards.append({'type': 'rule', 't0': round(W(14, 10) - 0.05, 2), 't1': round(f14 - 0.1, 2), 'y': 250, 'n': 5, 'text': 'WE NEVER FORGET OUR DEAD'})
fx(b + 0.6, 'clink'); fx(W(14, 10), 'bell'); fx(W(14, 13), 'chime')

# ================================================================== take 15 · FOUR NIGHTS. NINE HEROES. NONE CAME OUT... BUT THIS ONE CAME CLOSE. 96 DAYS UNTIL THE LEGENDARY HERO.
a = start[15] - 0.06; b = W(15, 7) - 0.08; c = W(15, 12) - 0.08; f15 = start[16] - 0.06
AFT = M(B4, pu=PF, pN=4, pGap=PG4, pdir=-1, pshat=1, praise=1, pash=3, ashP=ASHP, ashA=0, kshP=KSH, qu=C2 + QG, qGap=QG, qkA=0, qaDown=1, qpDown=1, dgPlate=1, urnP=list(URN))
dcut(a, K3((0, WIDE, 6.3, None), (b - a, A(0, 0, -6, 270, 260, 6.8), 6.8, 'sine')), M(AFT, tilt23=2.2), cy=800)
cards.append({'type': 'pill', 't0': round(W(15, 2) - 0.03, 2), 't1': round(b - 0.1, 2), 'y': 250, 'text': '9 HEROES', 'sub': 'NONE CAME OUT', 'border': '#ef5a4a', 'color': '#ffd43b'})
fx(a, 'hush'); fx(W(15, 2), 'pop')
p = (KSH[0], KSH[1], KSH[2] + 0.3)
dcut(b, K3((0, A(*p, 270, 540, 90), 90, None), (c - b, A(*p, 270, 540, 104), 104, 'sine')), M(AFT, dgHeart=1), cy=820)
fx(b, 'heart'); fx(b + 0.6, 'heart')
VST = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
cut(c, [[0, 0, 0, 1.1], [round(f15 - c, 3), 0, 20, 1.2, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST, lgGlow=1, lgEyes=g(c + 0.3, c + 0.6, 0, 1)), cy=775)
hb0 = round(c + 0.05, 2)
cards.append({'type': 'herobox', 't0': hb0, 't1': round(f15 - 0.15, 2), 'y': 205, 'from': 97, 'to': 96, 'flipAt': round(W(15, 14) - hb0, 2), 'label0': 'THE LEGENDARY HERO', 'unit0': 'DAYS LEFT'})
fx(c, 'wind'); fx(W(15, 14), 'tick'); fx(W(15, 14) + 0.02, 'impact'); flash(W(15, 14), 0.2)

# ================================================================== take 16 · WHAT DO WE BUILD NEXT? A TRAP? A MONSTER? YOU DECIDE, ON INSTAGRAM AND TIKTOK. DAY 5 STARTS... NOW!
a = start[16] - 0.06; b = W(16, 9) - 0.08; e = W(16, 15) - 0.05
V13 = lambda s: A(0, 0, -30, 270, 520, s)
dcut(a, K3((0, V13(11.2), 11.2, None), (b - a, V13(12.2), 12.2, 'sine')), M(AFT, dgGhost=g(a + 0.1, a + 0.8, 0, 2), dgQ=1, dgGmax=2, dgNames=['A TRAP?', 'A MONSTER?'], dgKinds=[0, 1], tilt23=2.2,
     dgIcons=K((a, 0), (W(16, 6) - 0.05, 0), (W(16, 6) + 0.28, 1, 'linear'), (W(16, 8) - 0.05, 1), (W(16, 8) + 0.28, 2, 'linear'))), cy=820)
cards.append({'type': 'vote', 't0': round(a + 0.05, 2), 't1': round(b - 0.08, 2), 'y': 300, 'l1': 'WHAT DO WE', 'l2': '*BUILD NEXT?*', 'pill': 'YOU DECIDE'})
fx(a, 'pops'); fx(W(16, 6), 'pop'); fx(W(16, 8), 'pop'); fx(W(16, 8) + 0.1, 'chime')
ZP3 = PZ(ZT, 0.88)
dcut(b, K3((0, A(*ZP3, 270, 600, 110), 110, None), (e - b, A(*ZP3, 270, 600, 130), 130, 'sine')), M(AFT, zu=ZT, zmouth=2, zears=1, zwig=1, zglow=1, tilt23=0.4), cy=760); fx(b, 'impact')
cards.append({'type': 'pill', 't0': round(W(16, 11) - 0.03, 2), 't1': round(e - 0.1, 2), 'y': 250, 'text': '2 WINNERS', 'sub': 'INSTAGRAM + TIKTOK', 'border': '#ffd43b', 'color': '#ffd43b'})
dcut(e, K3((0, SEC3(34, 600), 34, None), (D - e, SEC3(38, 600), 38, 'sine')), M(AFT, NEC, ZW3, nCast=0.4, zmouth=2, zears=1, tilt23=0.6), cy=820)
cards.append({'type': 'endcard', 't0': round(e + 0.02, 2), 't1': D + 0.5, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 5', 'pill': 'FOLLOW FOR DAY 5'})
flash(e, 0.7); fx(e, 'impact'); fx(e, 'boom'); fx(round(D - 0.03, 2), 'cut')
for k in (2, 3, 7, 8, 10, 14): fx(start[k] - 0.06, 'whoosh')
KILL = POOF

# ------------------------------------------------------------------ the heartbeat
BEAT = 60 / 104; beats = []
anchors = [(0.0, 2 * BEAT), (start[12] - 0.06, None), (VE + 0.2, 2 * BEAT), (W(13, 20), BEAT * 0.8), (POOF + 0.2, 2 * BEAT)]
for i, (t0, per) in enumerate(anchors):
    t1 = anchors[i + 1][0] if i + 1 < len(anchors) else D + 2
    if per is None:
        tt, p_ = t0, BEAT
        while tt < t1 - 0.3: beats.append(round(tt, 3)); tt += p_; p_ = max(0.22, p_ * 0.9)
    else:
        tt = t0
        while tt < t1 - 0.45 * per: beats.append(round(tt, 3)); tt += per
beats = sorted(set(beats))
def phase(t):
    i = max(0, sum(1 for b_ in beats if b_ <= t + 1e-9) - 1); nxt = beats[i + 1] if i + 1 < len(beats) else beats[i] + 2 * BEAT
    return round(i + min(0.999, max(0.0, (t - beats[i]) / (nxt - beats[i]))), 4)
AUD = [(W(13, 20), POOF)]
for i, b_ in enumerate(beats):
    if any(a_ <= b_ <= z_ for a_, z_ in AUD): fx(b_, 'heart' if (beats[i + 1] - b_ if i + 1 < len(beats) else 1) > 0.42 else 'heart1')

# ------------------------------------------------------------------ cuts -> shots
cuts.sort(key=lambda c_: c_[0]); shots = []
def fix_ramp(v, t0):
    _, a0, a1, v0, v1, e_ = v
    if a0 < t0 and a1 > a0 and isinstance(v0, (int, float)): v0 = v0 + (v1 - v0) * min(1.0, (t0 - a0) / (a1 - a0)); a0 = t0
    return [[round(max(0, a0 - t0), 3), v0], [round(max(0.01, a1 - t0), 3), v1, e_]]
def clip_keys(ks, t0):
    ks = [list(k_) for k_ in ks]; out = []
    if not isinstance(ks[0][1], (int, float)) or ks[0][0] >= t0: return [[round(max(0, k_[0] - t0), 3), k_[1]] + k_[2:] for k_ in ks]
    for i_, k_ in enumerate(ks):
        if k_[0] > t0:
            p_ = ks[i_ - 1]; v0 = p_[1] + (k_[1] - p_[1]) * (t0 - p_[0]) / max(1e-6, k_[0] - p_[0])
            out = [[0, round(v0, 4)]] + [[round(q_[0] - t0, 3), q_[1]] + q_[2:] for q_ in ks[i_:]]; break
    return out or [[0, ks[-1][1]]]
for i, (t0, c_, kw) in enumerate(cuts):
    t1 = cuts[i + 1][0] if i + 1 < len(cuts) else D; dd = round(t1 - t0, 3); kw = dict(kw)
    keys = [k_[:4] + ([k_[4]] if len(k_) > 4 else (['linear'] if j else [])) for j, k_ in enumerate(c_)] if isinstance(c_, list) else [[0, c_['x'], c_['y'], c_['z0']], [dd, c_['x'], c_['y'], c_['z1']]]
    s_ = {'t0': t0, 't1': round(t1, 3), 'cam': keys}; st = dict(kw.pop('set', {}))
    for k_, v in list(st.items()):
        if isinstance(v, tuple) and v[0] == 'ramp': st[k_] = fix_ramp(v, t0)
        elif isinstance(v, tuple) and v[0] == 'keys': st[k_] = clip_keys(v[1], t0)
    if st.get('dg'):
        st['dgPhase'] = [[0, phase(t0)]] + [[round(b_ - t0, 3), phase(b_), 'linear'] for b_ in beats if t0 < b_ < t1] + [[dd, phase(t1 - 1e-4), 'linear']]
        if 'fg23' not in st and not st.get('dgVista') and not st.get('coinCU'): st['fg23'] = 'dust'; st['fgn23'] = 0.6
    if 'fg23' in st: st.update({'fgx23': keys[0][1], 'fgy23': keys[0][2], 'fgs23': keys[0][3]})
    s_['set'] = st; s_.update(kw); shots.append(s_)
for c_ in caps:
    sh = [s_ for s_ in shots if s_['t0'] <= c_['t0'] + 0.06 < s_['t1']]; c_['y'] = (sh[0] if sh else shots[-1]).get('cy', 600)
def _mins(l): h, m = l.split(' ')[0].split(':'); h = int(h) % 12 + (12 if l.endswith('PM') else 0); return h * 60 + int(m)
def _lab(m): m %= 1440; h = m // 60; return f"{(h % 12) or 12}:{m % 60:02d} {'PM' if h >= 12 else 'AM'}"
def holds(keys):
    out = []
    for i, (t_, l) in enumerate(keys):
        out.append([round(t_, 2), l])
        if i + 1 < len(keys):
            m0, m1 = _mins(l), _mins(keys[i + 1][1]); step = max(1, min(25, int((keys[i + 1][0] - t_) * 2)))
            if m1 > m0: step = min(step, m1 - m0 - 1)
            else: step = 0; out.append([round(keys[i + 1][0] - 0.01, 3), l])          # past midnight: hold, then flip (never count backwards)
            if step > 0: out.append([round(keys[i + 1][0] - 0.03, 2), _lab(m0 + step)])
    return out
H0 = round(start[3] - 0.06, 2)
ep = {
    'name': 'Infinite Dungeon · Day 4 · The necromancer', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'title': {'text': 'DAY 4', 'word': 'DUNGEON', 'out': round(t1b - 0.22, 2), 'y': 285},
    'hud': {'from': H0, 'to': round(e, 2), 'day': 4, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN', 'evoMax': 1000, 'evoUnit': 'XP', 'builds': 4, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 360], [round(W(7, 13), 2), 360], [round(W(7, 17) + 0.3, 2), 818]],
            'clock': holds([[H0, '7:10 AM'], [round(start[8] - 0.1, 2), '7:52 AM'], [round(start[8] - 0.06, 2), '11:58 PM'], [round(W(8, 1) - 0.02, 2), '11:59 PM'], [round(W(8, 1), 2), '12:00 AM'], [round(start[10] - 0.06, 2), '12:21 AM'], [round(start[14] - 0.06, 2), '12:34 AM'], [D, '12:58 AM']]),
            'villagers': [[0, 9], [round(W(3, 27), 2), 9], [round(W(3, 27) + 0.3, 2), 10], [round(W(5, 20), 2), 10], [round(W(5, 20) + 0.3, 2), 11], [round(W(10, 25), 2), 11], [round(W(10, 25) + 0.3, 2), 10]],
            'houses': [[0, 2], [round(W(3, 27) - 0.02, 2), 2], [round(W(3, 27) + 0.3, 2), 3], [round(W(6, 15) - 0.02, 2), 3], [round(W(6, 15) + 0.3, 2), 4]], 'dragon': [[0, 96]], 'dragonPulse': [round(W(15, 14), 2)], 'rules': [[0, 4]],
            'deltas': [{'t0': round(W(3, 27), 2), 'text': '+1 NECROMANCER', 'color': '#8af59a'}, {'t0': round(W(5, 20), 2), 'text': '+1 SKELETON', 'color': '#8fd45a'}, {'t0': round(W(6, 15), 2), 'text': '+1 BUILD', 'color': '#ffd43b'}, {'t0': round(W(10, 25), 2), 'text': '-1 SKELETON', 'color': '#ef5a4a'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'C', 'sections': [[0, 'hook'], [round(t1c, 2), 'build'], [round(t1e, 2), 'hush'], [round(start[2] - 0.06, 2), 'calm'], [round(start[3] - 0.06, 2), 'hush'], [round(W(3, 17) - 0.08, 2), 'dungeon'],
                                                             [round(start[4] - 0.06, 2), 'build'], [round(start[7] - 0.06, 2), 'calm'], [round(start[8] - 0.06, 2), 'hush'], [round(W(8, 9) - 0.08, 2), 'rise'], [round(start[9] - 0.06, 2), 'dungeon'],
                                                             [round(start[10] - 0.06, 2), 'battle'], [round(start[11] - 0.06, 2), 'hush'], [round(start[12] - 0.06, 2), 'battle'], [round(VE + 0.2, 2), 'hush'], [round(POOF + 0.3, 2), 'sad'],
                                                             [round(start[15] - 0.06, 2), 'rise'], [round(start[16] - 0.06, 2), 'end']]},
              'cave': [[round(start[3] - 0.06, 2), round(start[7] - 0.06, 2)], [round(start[9] - 0.06, 2), round(start[15] - 0.06, 2)], [round(start[16] - 0.06, 2), D]],
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] + ([VGAIN[k]] if k in VGAIN else []) for k in range(1, NT + 1) if k not in SKIP]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)', '· takes', {k: start[k] for k in start})
