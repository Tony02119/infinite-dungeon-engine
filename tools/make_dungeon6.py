"""Infinite Dungeon · Day 6 — "The egg", cut on the voice (13 ElevenLabs takes in episodes/dungeon6/voice, sped up 5%; text written by Tony, 28 Nov 2026).
Votes of Day 5: Instagram @forddenbow, "The dragon king who killed us in the first thing but this time he's comes from a egg and we have to raise him to his formal glory
because this is the dungeon he was protecting in infinite woods" (169 likes); TikTok Kars, "give ginger a best friend and it's a little parrot that vomits fireballs and
repeats words" (likes not given: the card shows none). Followers: Instagram 23,935 (+59), TikTok 2,354 (+4): +63 XP, 973 / 1,000. Shares of Day 5 (Instagram): 13, so
90 + 13 = 103: one new skeleton, 3 / 100 towards the next. Legendary Hero: 94 days. Night 6: one thief, caught by Ginger. Hidden clue: the egg's shadow has wings (0.55 s).
For newcomers (audience analysis, doc 17): a bright, moving first image, no big DAY card at frame 0, the twist ("YOU decide") in the first seconds, the fire early.
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon6'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
WD = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'words.json'))).items()}
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json'))); ALL, DATA = E23['set'], E23['data']
NT = 13
GAP = {k: 0.24 for k in range(1, NT + 1)}; GAP.update({1: 0.3, 2: 0.3, 3: 4.9, 4: 0.3, 6: 0.3, 7: 0.3, 8: 0.2, 9: 0.2, 10: 0.2, 11: 0.4, 12: 0.3, 13: 0.0})
VGAIN = {}
SKIP = {4, 8, 9, 10, 11}                                                            # 28 Nov, 16:51: the egg falls from the sky in front of the cave (take 4, the digging, is out)                                                               # 28 Nov, 11:56: Tony wants a calm episode, no thief (takes 8-11 out)
TRIM12 = 4.24                                                                    # take 12 starts at "And then... something moved" (no "Six nights. Twelve heroes.")
_t12 = os.path.join(EP, 'voice', 'tight-12t.wav')
if not os.path.exists(_t12): import subprocess; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(TRIM12), '-i', os.path.join(EP, 'voice', 'tight-12.wav'), '-c:a', 'pcm_s16le', _t12], check=True)
WD[12] = [[x[0], round(x[1] - TRIM12, 3), round(x[2] - TRIM12, 3)] for x in WD[12][11:]]; PH[12] = dict(PH[12], dur=round(PH[12]['dur'] - TRIM12, 3))
start, t = {}, 0.15
for k in range(1, NT + 1):
    if k in SKIP: continue
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
W = lambda k, i: round(start[k] + WD[k][i][1], 3)
WE = lambda k, i: round(start[k] + WD[k][i][2], 3)
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 2.0, 2)
PI = math.pi

# ------------------------------------------------------------------ captions: (text, number of spoken words)
CAPS = {
    1: [("THIS IS *ZERO*.", 3), ("A *GOBLIN*", 2), ("BUILDING HIS\nOWN *DUNGEON*.", 4), ("BUT HERE'S\nTHE TWIST:", 4), ("*YOU* DECIDE", 2), ("WHAT GOES *INSIDE*!", 3), ("EVERY DAY,", 2), ("YOUR TOP COMMENTS", 3), ("ON *INSTAGRAM*", 2), ("AND *TIKTOK*", 2), ("BECOME PART\nOF THE WORLD.", 5), ("AND TODAY...", 2), ("YOU WANTED\nTHE !MONSTER!", 4), ("THAT !DESTROYED!", 2), ("OUR ENTIRE\nVILLAGE.", 3)],
    2: [("YOU *VOTED*.", 2), ("ON *INSTAGRAM*,", 2), ("FORDDENBOW WANTED", 2), ("THE !DRAGON KING!...", 3), ("BUT AS\nAN *EGG*.", 4), ("*169* OF YOU", 7), ("AGREED.", 1), ("AND ON *TIKTOK*,", 3), ("KARS WANTED GINGER", 3), ("TO HAVE\nA *BEST FRIEND*:", 5), ("A TINY *PARROT*", 3), ("THAT REPEATS\nEVERYTHING", 3), ("AND SPITS\n!FIREBALLS!!", 3)],
    3: [("REMEMBER\n*INFINITE WOOD*?", 3), ("*23 DAYS*\nOF BUILDING...", 5), ("!DESTROYED!", 1), ("IN A SINGLE NIGHT", 4), ("BY THE\n!DRAGON KING!.", 4), ("BUT WHAT IF", 3), ("THERE'S MORE\nTO THE STORY?", 5), ("SOME SAY", 2), ("THIS *MOUNTAIN*", 2), ("BELONGED TO HIM...", 3), ("AND THIS DUNGEON", 3), ("WAS THE ONE THING", 4), ("HE WAS\n*PROTECTING*.", 3)],
    4: [("SO ZERO\nSTARTED *DIGGING*.", 4), ("DEEPER\nAND DEEPER.", 3), ("PAST THE *GOLD*...", 3), ("PAST ALL", 2), ("*22,990* COINS...", 7), ("UNTIL HE REACHED", 3), ("THE VERY *BOTTOM*.", 3), ("AND THEN...", 2), ("SOMETHING\n*STRANGE* HAPPENED.", 3), ("THE GROUND\nWAS *WARM*.", 4), ("!AN EGG!.", 2)],
    5: [("THE !DRAGON KING'S!\n*EGG*!", 4), ("LAST TIME,", 2), ("HE !DESTROYED!\nEVERYTHING.", 3), ("BUT THIS TIME...", 3), ("WE'RE GOING\nTO *RAISE* HIM.", 5), ("THERE'S JUST\nONE *PROBLEM*:", 4), ("AN EGG LIKE THIS", 4), ("NEEDS !FIRE!.", 2), ("A *LOT* OF !FIRE!.", 4)],
    6: [("AND THAT'S WHERE", 3), ("GINGER'S NEW\n*BEST FRIEND*", 4), ("COMES IN!", 2), ("MEET *KARS*,", 2), ("A TINY *PARROT*", 3), ("WHO *REPEATS*\nEVERYTHING", 3), ("YOU SAY...", 2), ("AND SPITS\n!FIREBALLS!", 3), ("WHENEVER HE\nGETS *EXCITED*.", 4), ("WHAT COULD\nPOSSIBLY", 3), ("GO !WRONG!?", 2)],
    7: [("AND THE COMMUNITY\n*SHOWED UP*!", 5), ("*63* OF YOU\nJOINED,", 5), ("EARNING ZERO", 2), ("*973 XP*.", 4), ("HE'S NOW JUST", 3), ("*27 XP* AWAY", 4), ("FROM *EVOLVING*!", 2), ("AND THANKS TO", 3), ("YOUR *13 SHARES*,", 3), ("ANOTHER *SKELETON*", 2), ("JOINED\nTHE PATROL.", 3)],
    8: [("BUT THEN...", 2), ("!MIDNIGHT!\nARRIVED.", 2), ("THIS TIME,", 2), ("THE HEROES WEREN'T", 3), ("AFTER THE *GOLD*.", 3), ("THEY WANTED\nTHE !EGG!.", 4)],
    9: [("A !THIEF!\nAPPEARED.", 3), ("NO TORCH.", 2), ("NO ARMOR.", 2), ("NOT A\nSINGLE SOUND.", 4), ("HE WALKED PAST", 3), ("THE *TRAPDOOR*,", 2), ("THE *ARROWS*,", 2), ("AND EVEN THE\n*SKELETON GUARDS*...", 5), ("WITHOUT ANYONE\nNOTICING.", 3)],
    10: [("HE WAS RIGHT", 3), ("NEXT TO\nTHE *EGG*.", 4), ("ZERO SPOTTED HIM", 3), ("AND WHISPERED\nONE WORD:", 4), ("\"THIEF.\"", 1), ("BUT *KARS*\nHEARD IT.", 4), ("!THIEF!!", 1), ("!THIEF!!", 1), ("!THIEF!!", 1)],
    11: [("AND THEN...", 2), ("*KARS* GOT EXCITED.", 3), ("!REALLY! EXCITED.", 2), ("!FIREBALLS!\nEVERYWHERE!", 2), ("THE ENTIRE\n*TREASURE ROOM*", 4), ("WENT UP\nIN !FLAMES!...", 4), ("BUT *GINGER*\nMANAGED", 3), ("TO *CATCH*\nTHE THIEF", 4), ("BEFORE\nHE ESCAPED.", 3)],
    12: [("AND THEN...", 2), ("SOMETHING *MOVED*", 3), ("INSIDE THE *EGG*.", 3), ("*94 DAYS*", 3), ("UNTIL THE\n!LEGENDARY HERO!.", 3)],
    13: [("WHAT SHOULD WE\n*BUILD NEXT*?", 5), ("THE NEXT PART\nOF THIS WORLD", 6), ("IS *YOUR* DECISION!", 3), ("VOTE IN\nTHE COMMENTS", 4), ("ON *INSTAGRAM*\nAND *TIKTOK*.", 4), ("DAY 7 STARTS...", 3), ("!NOW!!", 1)],
}
caps = []
for k in range(1, NT + 1):
    if k in SKIP: continue
    assert sum(n for _, n in CAPS[k]) == len(WD[k]), (k, sum(n for _, n in CAPS[k]), len(WD[k]))
    idx = 0
    for j, (txt, n) in enumerate(CAPS[k]):
        t0 = W(k, idx) - 0.04
        t1 = W(k, idx + n) - 0.04 if j + 1 < len(CAPS[k]) else min(start[min(x for x in start if x > k)] - 0.04 if k < NT else D - 1.45, WE(k, idx + n - 1) + 0.6)
        caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': txt}); idx += n


# ------------------------------------------------------------------ helpers
C30, S30 = 0.8660254, 0.5
cuts, cards, sfx, flashes = [], [], [], []
def A(X, Y, Z, sx, sy, IS):
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + q) / 2, 3), round(Y - Z - (q - p) / 2, 3)]
def K3(*ks): return [[round(t_, 3), p_[0], p_[1], z_] + ([e_] if e_ else []) for t_, p_, z_, e_ in ks]
def cut(t0, cam, **kw): cuts.append((round(t0, 3), cam, kw))
def cam(x, y, z0, z1): return {'x': x, 'y': y, 'z0': z0, 'z1': z1}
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
MOON = [0.60, 0.68, 0.98]; GOLDT = [1.0, 0.88, 0.74]
def bounce(*ts): return K(*[(ts[0] - 1.0, 1)] + [kk for T_ in ts for kk in ((T_, 1), (T_ + 0.05, 0.92), (T_ + 0.3, 1.08, 'back'), (T_ + 0.6, 1, 'sine'))])

# ------------------------------------------------------------------ the state at the end of Day 5
FULL = dict(dgDoor=1, dgStair=1, dgVault=1, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.5, dgCoin1=1, dgPit=1, slN=3, pitJunk=1, pitBones=0, dgArrow=1, peye=1)
NU = C3 + 6.0; SP = list(PAT(NU)); NEC = dict(nu=NU, ndir=-1)
PF = C3 + 1.0; PG4 = 1.1; KSH = list(PAT(END - 1.3)); URN = [-15.95, -2.6, VZ]
GZ = (-6.3, -2.9, LZ); GDOOR = dict(gx=GZ[0], gy=GZ[1], gz=GZ[2])                  # Ginger, guarding the door of the Heart room (on the ledge)
D1 = [-6.75, -2.2, LZ]; HAMF = [-6.65, -2.45, LZ]
B5 = M(FULL, NEC, sumP=SP, sumDraw=1, pu=PF, pN=5, pGap=PG4, pdir=-1, kshP=KSH, urnP=URN, urnEmpty=1, gcP=[-6.6, -6.4, 0.0], gcDraw=1, gcA=0.5,
       w1x=D1[0] - 1.2, w1y=D1[1] + 1.2, w1z=LZ, wDown1=1, w2x=-6.0, w2y=-3.85, w2z=LZ, wDown2=1, hamP=HAMF, hamA=1)
GIN = M(B5, GDOOR, gf=-1, gAwake=1, gCarve=1, gUp=2)
ZL = dict(zx=-5.75, zy=-4.5, zz=LZ, zf=-1)                                          # Zero, on the ledge
ROOMC = lambda IS, sy=560: A(-5.95, -3.2, -59.8, 270, sy, IS)                      # the ledge: door, Ginger, Zero
H0X, H0Y = -9.5, -4.6; HEAP0 = 3.0
def hz(d): return round(VZ + HEAP0 * (1 - 0.72 * d), 3)                              # the top of the big heap while it is dug
ZHEAP = dict(zx=H0X, zy=H0Y, zz=VZ + HEAP0); ZHH = (H0X, H0Y, VZ + HEAP0 + 0.88)       # Zero on the top of the big heap, like Days 2 and 5
EG = [-8.4, -9.6, 0.0]; EGM = (EG[0], EG[1], EG[2] + 0.8)                           # the egg, in its crater in front of the cave
EGC = lambda IS, sy=560: A(*EGM, 270, sy, IS)
ZE = dict(zx=EG[0] + 1.2, zy=EG[1] + 0.05, zz=0.0, zf=-1)                            # Zero by the egg (in front, to its right on screen)
ZH5 = (EG[0] + 0.75, EG[1] + 0.45)                                                   # Zero hugging the egg
KTOP = dict(kx=EG[0], ky=EG[1], kz=round(EG[2] + 1.55, 3))                           # Kars on the top of the egg
EGGB = dict(egP=EG, egCrater=1, egTilt=0.12, egSmoke=0.15)
VAULTC = A(-9.0, -4.6, -80.0, 270, 520, 34)                                          # the whole treasure room
PS6 = C3 + 4.5; PQ6 = PZ(PS6 + 1.2, 0.9)

# ================================================================== take 1 · THIS IS ZERO. A GOBLIN BUILDING HIS OWN DUNGEON. BUT HERE'S THE TWIST: YOU DECIDE WHAT GOES INSIDE! EVERY DAY, YOUR TOP COMMENTS ON INSTAGRAM AND TIKTOK BECOME PART OF THE WORLD. AND TODAY... YOU WANTED THE MONSTER THAT DESTROYED OUR ENTIRE VILLAGE.
t1b = W(1, 5) - 0.08; t1c = W(1, 9) - 0.08; t1d = W(1, 36) - 0.08
dcut(0.0, K3((0, A(*ZHH, 270, 590, 92), 92, None), (t1b, A(*ZHH, 270, 590, 104), 104, 'sine')), M(GIN, ZHEAP, zf=1, zmouth=K((0, 2), (W(1, 2) - 0.1, 2)), zears=1, zglow=1, zwig=1, zpop=bounce(W(1, 2)), zpick=1, zsw=0, tilt23=0.4,
     dgLab=[{'x': ZHH[0], 'y': ZHH[1], 'z': ZHH[2] + 0.4, 'text': 'ZERO', 'sub': 'THE GOBLIN', 't0': round(W(1, 2) - 0.03, 2), 'dx': 92, 'dy': -40, 'size': 40, 'col': '#8fd45a'}]), cy=830, hud=False)
cards.append({'type': 'pill', 't0': 0.05, 't1': round(t1c - 0.1, 2), 'y': 215, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 6', 'border': '#ffd43b', 'color': '#ffd43b'})
fx(0.0, 'impact'); fx(0.0, 'coins'); fx(W(1, 2), 'pop')
MIDW = A(-6.0, -6.0, -69.0, 270, 470, 12.5)                                           # the lit bottom of the dungeon: the Heart room and the treasure room
dcut(t1b, K3((0, A(*ZHH, 270, 590, 104), 104, None), (t1c - t1b, MIDW, 12.5, 'inout')), M(GIN, ZHEAP, zf=1, zmouth=2, zears=0.9, zpick=1, tilt23=g(t1b, t1c, 0.4, 1.6)), cy=780, hud=False, wide=True)
fx(t1b, 'whoosh'); fx(t1b + 0.3, 'wind')
t1x = W(1, 18) - 0.08; t1y = W(1, 25) - 0.08; t1z = W(1, 32) - 0.08
GH = (GZ[0], GZ[1], LZ + 1.3)
scut(t1c, t1x, *GH, 270, 540, 60, 70, M(GIN, ZL, gf=1, gSmile=1, zmouth=2, zears=1, tilt23=0.6,
     dgLab=[{'x': GZ[0], 'y': GZ[1], 'z': LZ + 2.7, 'text': 'GINGER', 'sub': 'IDEA BY @THAT_ONE_GINGER__ · INSTAGRAM', 'subSize': 9, 't0': round(W(1, 13) - 0.03, 2), 'dx': 0, 'dy': -60, 'size': 34, 'col': '#f2913f'}]), cy=840, hud=False)
fx(t1c, 'whoosh'); fx(W(1, 13), 'impact'); fx(W(1, 13) + 0.05, 'pop'); flash(W(1, 13), 0.2)
NP = PZ(NU, 1.0)
scut(t1x, t1y, *NP, 270, 540, 66, 74, M(GIN, nCast=1, nWisp=1, tilt23=0.8,
     dgLab=[{'x': NP[0], 'y': NP[1], 'z': NP[2] + 1.3, 'text': 'THE NECROMANCER', 'sub': 'IDEA BY @AXEV03 · INSTAGRAM', 'subSize': 9, 't0': round(W(1, 22) - 0.03, 2), 'dx': 0, 'dy': -60, 'size': 30, 'col': '#8fd45a'}]), cy=820, hud=False)
fx(t1x, 'whoosh'); fx(W(1, 22), 'zap'); fx(W(1, 22) + 0.05, 'pop')
AP = PZ(C2, 1.0)
scut(t1y, t1z, *AP, 270, 540, 58, 66, M(GIN, tilt23=0.6,
     dgLab=[{'x': AP[0], 'y': AP[1], 'z': AP[2] + 1.2, 'text': 'THE ARROW WALL', 'sub': 'IDEA BY @MOTO.K$AWX · TIKTOK', 'subSize': 9, 't0': round(W(1, 26) - 0.03, 2), 'dx': 0, 'dy': -60, 'size': 30, 'col': '#5ef2ff'}]), cy=820, hud=False)
fx(t1y, 'whoosh'); fx(W(1, 26), 'shing'); fx(W(1, 26) + 0.05, 'pop')
dcut(t1z, K3((0, MIDW, 12.5, None), (t1d - t1z, A(-6.0, -6.0, -69.0, 270, 470, 13.5), 13.5, 'sine')), M(GIN, ZHEAP, dgGhost=g(t1z, t1z + 0.6, 0, 2), dgQ=1, dgGmax=2, dgOrd=0, dgGLab=PLAT, tilt23=1.6), cy=790, hud=False)
fx(t1z, 'whoosh'); fx(t1z + 0.2, 'pops')
DRAGON = dict(nightTint=MOON, dome22=0, raze23=3800, fire23=1, smoke23=1, tilt23=2.4, fg23='embers', fgn23=1.3, dky23=-600, dkz23=700, dka23=0.1, dks23=1, dkfire23=1)
cut(t1d, cam(0, -200, 0.11, 0.125), night=0.65, noHud=True, set=M(DRAGON, dkx23=g(t1d, start[2], -2200, 1600)))
fx(t1d, 'dragon'); fx(t1d + 0.1, 'fire'); flash(t1d + 0.02, 0.45)
SPEC0 = t1d

# ================================================================== take 2 · YOU VOTED. ON INSTAGRAM, FORDDENBOW WANTED THE DRAGON KING... BUT AS AN EGG. 169 OF YOU AGREED. AND ON TIKTOK, KARS WANTED GINGER TO HAVE A BEST FRIEND: A TINY PARROT THAT REPEATS EVERYTHING AND SPITS FIREBALLS!
a = start[2] - 0.06; b = W(2, 21) - 0.08; f2 = start[3] - 0.06
HIDDEN = {}
scut(a, b, H0X, H0Y, VZ + 1.8, 270, 640, 46, 56, M(GIN, HIDDEN, zx=-7.6, zy=-2.6, zz=VZ, zf=-1, zlooky=-0.4, zears=1, tilt23=0.6), cy=860, hud=False)
cards.append({'type': 'mlc', 't0': round(a + 0.1, 2), 't1': round(W(2, 2) - 0.1, 2), 'y': 230, 'text': 'THE DRAGON KING... AS AN EGG', 'head': 'MOST LIKED ON INSTAGRAM'})
cards.append({'type': 'comment', 't0': round(W(2, 2) - 0.08, 2), 't1': round(b - 0.12, 2), 'y': 228, 'user': 'forddenbow', 'text': 'The dragon king who killed us in the first thing but this time he’s comes from a egg and we have to raise him to his formal glory because this is the dungeon he was protecting in infinite woods', 'likes': 169, 'plat': 'INSTAGRAM', 'platCol': '#ff7ac0'})
fx(a + 0.3, 'pop'); fx(W(2, 2), 'pop'); fx(W(2, 12), 'heart'); fx(W(2, 16), 'chime')
GSH = (GZ[0], GZ[1], LZ + 1.6)
FB2T = W(2, 39) + 0.1
scut(b, f2, *GSH, 270, 600, 70, 80, M(GIN, ZL, gf=1, gLook=K((b, 0), (W(2, 29) - 0.2, 0), (W(2, 29) + 0.2, 0.8)), gSmile=1, tilt23=0.6,
     fb=K((b, 0), (FB2T, 0), (FB2T + 0.5, 1), (FB2T + 1.1, 1.8)), fbS=[GZ[0] + 1.6, GZ[1] - 1.6, LZ + 2.6], fbT=[GZ[0] - 0.4, GZ[1] + 0.9, LZ + 0.2], fbR=0.13,
     dgLab=[{'x': GZ[0] + 0.05, 'y': GZ[1] + 0.05, 'z': LZ + 2.3, 'text': '?', 't0': round(W(2, 30) - 0.03, 2), 'bub': 1, 'dx': 46, 'dy': -36, 'size': 34, 'col': '#f2913f'}]), cy=840, hud=False)
cards.append({'type': 'comment', 't0': round(b - 0.02, 2), 't1': round(f2 - 0.12, 2), 'y': 228, 'user': 'Kars', 'text': 'give ginger a best friend and it’s a little parrot that vomits fireballs and repeats words', 'plat': 'TIKTOK', 'platCol': '#5ef2ff'})
fx(b, 'pop'); fx(W(2, 30), 'squeak'); fx(FB2T, 'whoosh'); fx(FB2T + 0.5, 'fire')

# ================================================================== take 3 · REMEMBER INFINITE WOOD? TWENTY-THREE DAYS OF BUILDING... DESTROYED IN A SINGLE NIGHT BY THE DRAGON KING. BUT WHAT IF THERE'S MORE TO THE STORY? SOME SAY THIS MOUNTAIN BELONGED TO HIM... AND THIS DUNGEON WAS THE ONE THING HE WAS PROTECTING.
FALL0 = round(start[3] + PH[3]['dur'] + 0.15, 3); HIT = round(FALL0 + 1.6, 3)
a = start[3] - 0.06; b = W(3, 8) - 0.08; c = W(3, 17) - 0.08; d = W(3, 32) - 0.08; f3 = FALL0
cut(a, cam(0, -300, 0.2, 0.24), night=0, noHud=True, wide=True, set=dict(nightTint=GOLDT, tilt23=1.6, fg23='dust', fgn23=0.7)); flash(a, 0.5); fx(a, 'whoosh'); fx(a + 0.15, 'chime')
cut(b, cam(0, -250, 0.12, 0.14), night=0.65, noHud=True, set=M(DRAGON, dkx23=g(b, c, 1800, -1400))); fx(b, 'dragon'); fx(b + 0.1, 'fire'); flash(b, 0.4)
MTN = (-23, -23, 0)
dcut(c, K3((0, A(*MTN, 270, 360, 7.0), 7.0, None), (d - c, A(*MTN, 270, 380, 7.8), 7.8, 'sine')), M(GIN, dgTorch=1, lgA=K((c, 0), (W(3, 27) - 0.1, 0), (W(3, 28) + 0.4, 0.95, 'out')), lgP=[-23, -23, 21], lgS=30, tilt23=2.0), cy=820, hud=False)
fx(c, 'wind'); fx(W(3, 27), 'growl'); fx(W(3, 28), 'riser')
dcut(d, K3((0, A(*MTN, 270, 380, 7.8), 7.8, None), (f3 - d, A(EG[0], EG[1], 7.0, 270, 470, 16), 16, 'inout')), M(GIN, lgA=K((d, 0.95), (d + 1.4, 0, 'sine')), lgP=[-23, -23, 21], lgS=30, tilt23=g(d, f3, 2.0, 1.2)), cy=820, hud=False)
fx(d, 'whoosh')
# ------------------------------------------------------------------ the egg falls from the sky and lands in front of the cave (no voice)
FF = start[5] - 0.06; RUN0 = HIT + 1.3
FALLS = dict(egP=EG, egDz=K((FALL0, 24), (HIT, 0, 'in')), egTrail=K((FALL0, 1), (HIT, 1), (HIT + 0.04, 0)), egHit=K((FALL0, 0), (HIT, 0), (HIT + 1.5, 1)), egCrater=K((FALL0, 0), (HIT, 0), (HIT + 0.05, 1)), egSmoke=K((FALL0, 0), (HIT, 0), (HIT + 0.5, 1), (FF + 2, 0.4)), egGlow=K((FALL0, 0.9), (HIT + 0.3, 0.9), (HIT + 2.0, 0.15)), egTilt=0.12)
dcut(FALL0, K3((0, A(EG[0], EG[1], 7.0, 270, 470, 16), 16, None), (HIT - FALL0, A(EG[0], EG[1], 2.5, 270, 540, 21), 21, 'in'), (HIT + 0.15 - FALL0, A(EG[0], EG[1], 2.0, 270, 560, 25), 25, 'out'), (RUN0 - FALL0, A(EG[0], EG[1], 1.6, 270, 560, 26), 26, 'sine')),
     M(GIN, FALLS, tilt23=1.2), cy=820, shakes=[[round(HIT - FALL0, 2), 14]])
fx(FALL0, 'riser'); fx(HIT - 0.6, 'whoosh'); fx(HIT, 'boom'); fx(HIT + 0.02, 'impact'); fx(HIT + 0.1, 'smash'); flash(HIT, 0.8); fx(HIT + 0.6, 'stone'); fx(HIT + 1.0, 'hush')
SPEC0B = HIT
MOUTH = PAT(CAVEU - 0.6); ARRZ = RUN0 + 1.5
dcut(RUN0, K3((0, EGC(58), 58, None), (FF - RUN0, EGC(70), 70, 'sine')), M(GIN, FALLS, zx=K((RUN0, MOUTH[0]), (ARRZ, ZE['zx'], 'out')), zy=K((RUN0, MOUTH[1]), (ARRZ, ZE['zy'], 'out')), zz=0.0, zf=K((RUN0, 1), (ARRZ, 1), (ARRZ + 0.05, -1)),
     zrun=K((RUN0, 0.8), (ARRZ - 0.2, 0.8), (ARRZ, 0)), zfear=K((RUN0, 0.4), (ARRZ, 0.4), (ARRZ + 0.3, 0)), zlooky=K((RUN0, 0), (ARRZ, 0), (ARRZ + 0.3, -0.4)), zears=K((RUN0, 0), (ARRZ, 0), (ARRZ + 0.2, 1)), zmouth=K((RUN0, 0), (ARRZ + 0.2, 0), (ARRZ + 0.22, 1)), tilt23=0.5), cy=820)
fx(RUN0, 'steps'); fx(RUN0 + 0.5, 'steps'); fx(RUN0 + 1.0, 'steps'); fx(ARRZ + 0.2, 'squeak'); fx(ARRZ + 0.6, 'heart')

# ================================================================== take 5 · THE DRAGON KING'S EGG! LAST TIME, HE DESTROYED EVERYTHING. BUT THIS TIME... WE'RE GOING TO RAISE HIM. THERE'S JUST ONE PROBLEM: AN EGG LIKE THIS NEEDS FIRE. A LOT OF FIRE.
a = start[5] - 0.06; b = W(5, 4) - 0.08; c = W(5, 9) - 0.08; d = W(5, 17) - 0.08; f5 = start[6] - 0.06
scut(a, b, *EGM, 270, 560, 96, 104, M(GIN, EGGB, ZE, egGlow=0.35, egHalo=K((a, 0.4), (W(5, 3), 0.4), (W(5, 3) + 0.2, 0.9), (b, 0.5)), zmouth=2, zears=1, zwig=1,
     dgLab=[{'x': EG[0], 'y': EG[1], 'z': EG[2] + 1.6, 'text': "THE DRAGON KING'S EGG", 'sub': 'IDEA BY @FORDDENBOW', 'subSize': 10, 't0': round(W(5, 1) - 0.03, 2), 'dx': 0, 'dy': -78, 'size': 30, 'col': '#ff6a3a'}]), cy=840)
fx(a, 'impact'); fx(W(5, 1), 'pop'); fx(W(5, 3), 'heart')
cut(b, cam(100, -300, 0.13, 0.15), night=0.62, noHud=True, set=M(DRAGON, dkx23=g(b, c, -1600, 1200), dky23=-750, fgn23=1.5)); fx(b, 'dragon'); fx(b + 0.1, 'fire'); flash(b, 0.4)
scut(c, d, *EGM, 270, 600, 84, 96, M(GIN, EGGB, zx=ZH5[0], zy=ZH5[1], zz=0.0, zf=-1, zhug=K((c, 0), (W(5, 15) - 0.3, 0), (W(5, 15), 1, 'out')), zmouth=2, zears=1, egGlow=0.35, egHalo=0.4), cy=840)
fx(W(5, 15), 'chime'); fx(W(5, 15) + 0.1, 'heart')
COLD = W(5, 20)
scut(d, f5, *EGM, 270, 600, 92, 118, M(GIN, EGGB, zx=ZH5[0], zy=ZH5[1], zz=0.0, zf=-1, zhug=K((d, 1), (COLD, 1), (COLD + 0.3, 0)), zfear=K((d, 0), (COLD, 0), (COLD + 0.2, 0.6)), zlooky=K((d, 0), (W(5, 26) - 0.1, 0), (W(5, 26) + 0.2, -1)),
     egGlow=K((d, 0.35), (COLD, 0.35), (COLD + 0.8, 0.0, 'sine')), egHalo=K((d, 0.4), (COLD, 0.4), (COLD + 0.8, 0.05)), zbang=K((d, 0), (W(5, 26), 0), (W(5, 26) + 0.1, 1))), cy=840)
fx(COLD, 'hush'); fx(W(5, 26), 'fire'); fx(W(5, 30), 'impact')

# ================================================================== take 6 · AND THAT'S WHERE GINGER'S NEW BEST FRIEND COMES IN! MEET KARS, A TINY PARROT WHO REPEATS EVERYTHING YOU SAY... AND SPITS FIREBALLS WHENEVER HE GETS EXCITED. WHAT COULD POSSIBLY GO WRONG?
a = start[6] - 0.06; b = W(6, 9) - 0.08; c = W(6, 14) - 0.08; d = W(6, 19) - 0.08; e = W(6, 26) - 0.08; f6 = start[7] - 0.06
LAND = W(6, 7) + 0.1; SH = [GZ[0] - 0.05, GZ[1] + 0.05, LZ + 2.12]
dcut(a, K3((0, ROOMC(60), 60, None), (b - a, ROOMC(70), 70, 'sine')), M(GIN, ZL, gf=-1, gSmile=1, gLook=K((a, 0), (a + 0.8, 0.6)),
     kx=K((a, -8.6), (LAND, SH[0], 'out')), ky=K((a, -4.9), (LAND, SH[1], 'out')), kz=K((a, LZ + 4.0), (LAND, SH[2], 'inout')), kf=1, kS=1.3, kFly=K((a, 1), (LAND, 1), (LAND + 0.05, 0)), kG=K((a, 0), (LAND, 0), (LAND + 0.01, 1)), kExc=K((a, 0), (LAND, 0), (LAND + 0.1, 0.6), (b, 0.2)),
     zmouth=2, zears=1), cy=840)
fx(a + 0.2, 'whoosh'); fx(a + 0.7, 'whoosh'); fx(LAND, 'squeak'); fx(LAND + 0.05, 'pop')
KAR = (GZ[0], GZ[1], LZ + 2.3)
scut(b, c, *KAR, 270, 560, 150, 168, M(GIN, ZL, gf=-1, gSmile=1, gLook=0.6, kG=1, kS=1.3, kExc=K((b, 0.3), (W(6, 10), 0.3), (W(6, 10) + 0.1, 1), (c, 0.4)), kTalk=1,
     dgLab=[{'x': KAR[0], 'y': KAR[1], 'z': KAR[2] + 0.3, 'text': 'KARS', 'sub': 'THE PARROT · IDEA BY KARS ON TIKTOK', 'subSize': 9, 't0': round(W(6, 10) - 0.03, 2), 'dx': 70, 'dy': -70, 'size': 40, 'col': '#ff5a3a'}]), cy=840)
fx(W(6, 10), 'pop'); fx(W(6, 10) + 0.05, 'squeak')
SAY = W(6, 15)
dcut(c, K3((0, ROOMC(76), 76, None), (d - c, ROOMC(84), 84, 'sine')), M(GIN, ZL, gf=-1, gSmile=1, kG=1, kS=1.3, kExc=0.4, kTalk=K((c, 0), (SAY + 0.5, 0), (SAY + 0.55, 1)), zmouth=K((c, 2), (SAY - 0.1, 2), (SAY, 1)), zears=1, zlooky=-0.3,
     dgLab=[{'x': ZL['zx'], 'y': ZL['zy'], 'z': LZ + 1.1, 'text': 'HI!', 'bub': 1, 't0': round(SAY - 0.05, 2), 't1': round(d - 0.1, 2), 'dx': 30, 'dy': -40, 'size': 22},
            {'x': SH[0], 'y': SH[1], 'z': SH[2] + 0.4, 'text': 'HI! HI!', 'bub': 1, 't0': round(SAY + 0.55, 2), 't1': round(d - 0.05, 2), 'dx': -40, 'dy': -46, 'size': 26, 'col': '#e0202a', 'rot': -5}]), cy=840)
fx(SAY, 'pop'); fx(SAY + 0.55, 'squeak'); fx(SAY + 0.6, 'pop')
SPIT = W(6, 20); HIT = SPIT + 0.42
KV = [EG[0] + 1.3, EG[1] + 1.2, 2.4]
dcut(d, K3((0, EGC(56), 56, None), (HIT - d, EGC(62), 62, 'sine'), (HIT + 0.15 - d, EGC(70), 70, 'out'), (e - d, EGC(66), 66, 'sine')), M(GIN, EGGB, ZE, zx=EG[0] + 1.9, zy=EG[1] - 0.3,
     kx=K((d, EG[0] + 2.9), (SPIT - 0.2, KV[0], 'out')), ky=K((d, EG[1] + 2.2), (SPIT - 0.2, KV[1], 'out')), kz=K((d, 3.2), (SPIT - 0.2, KV[2], 'out')), kf=-1, kS=1.35, kFly=1, kSpit=K((d, 0), (SPIT - 0.15, 0), (SPIT, 1), (SPIT + 0.4, 0.2)), kExc=K((d, 0.3), (SPIT - 0.3, 1)),
     fb=K((d, 0), (SPIT, 0), (HIT, 1), (HIT + 0.6, 1.6)), fbS=[KV[0] - 0.35, KV[1] - 0.2, KV[2] + 0.15], fbT=[EG[0], EG[1], EG[2] + 0.9], fbR=0.24,
     egGlow=K((d, 0.05), (HIT, 0.05), (HIT + 0.25, 1, 'out')), egHalo=K((d, 0.1), (HIT, 0.1), (HIT + 0.1, 1.6), (e, 0.6, 'sine')), egCrack=K((d, 0), (HIT, 0), (HIT + 0.3, 0.35)), egWob=K((d, 0), (HIT, 0), (HIT + 0.1, 1), (HIT + 1.0, 0)),
     zfear=K((d, 0), (HIT, 0), (HIT + 0.1, 1)), zbang=K((d, 0), (HIT, 0), (HIT + 0.1, 1))), cy=820, shakes=[[round(HIT - d, 2), 10]])
fx(SPIT - 0.05, 'whoosh'); fx(SPIT, 'fire'); fx(HIT, 'boom'); fx(HIT + 0.02, 'impact'); flash(HIT, 0.7); fx(HIT + 0.3, 'heart')
SPEC = HIT
dcut(e, K3((0, EGC(80), 80, None), (f6 - e, EGC(90), 90, 'sine')), M(GIN, EGGB, ZE, KTOP, egGlow=1, egHalo=0.7, egCrack=0.35, kS=1.2, kExc=K((e, 0.4), (f6, 0.2)), kf=1, zfear=K((e, 1), (W(6, 29), 1), (W(6, 29) + 0.3, 0.3)), zmouth=3, zears=-0.5,
     dgLab=[{'x': ZE['zx'], 'y': ZE['zy'], 'z': VZ + 1.1, 'text': '...', 'bub': 1, 't0': round(W(6, 29), 2), 'dx': 30, 'dy': -36, 'size': 20}]), cy=820)
fx(e + 0.3, 'squeak'); fx(W(6, 30), 'pop')

# ================================================================== take 7 · AND THE COMMUNITY SHOWED UP! 63 OF YOU JOINED, EARNING ZERO 973 XP. HE'S NOW JUST 27 XP AWAY FROM EVOLVING! AND THANKS TO YOUR 13 SHARES, ANOTHER SKELETON JOINED THE PATROL.
a = start[7] - 0.06; b = W(7, 10) - 0.08; c = W(7, 25) - 0.08; f7 = start[12] - 0.06
EGGS = M(GIN, EGGB, egGlow=0.85, egHalo=0.6, egCrack=0.35, **KTOP, kS=1.2, kSleep=1)
dcut(a, K3((0, MIDW, 12.5, None), (b - a, A(-6.0, -6.0, -69.0, 270, 470, 13.5), 13.5, 'sine')), M(EGGS, ZE, tilt23=1.6), cy=800)
cards.append({'type': 'count', 't0': round(W(7, 5) - 0.05, 2), 't1': round(b - 0.1, 2), 'y': 300, 'n': 63, 'dur': 0.9, 'suffix': '', 'sub': 'NEW FOLLOWERS', 'color': '#8fd45a'})
fx(a, 'wind'); fx(W(7, 5), 'pops')
ZP7 = (ZE['zx'], ZE['zy'], 0.88)
dcut(b, K3((0, A(*ZP7, 270, 600, 84), 84, None), (c - b, A(*ZP7, 270, 600, 96), 96, 'sine')), M(EGGS, ZE, zmouth=2, zears=1, zwig=1, zglow=1, zpop=K((b, 1), (W(7, 15), 1), (W(7, 15) + 0.05, 0.9), (W(7, 15) + 0.35, 1.06, 'back'), (W(7, 15) + 0.7, 1, 'sine')), tilt23=0.4,
     dgLab=[{'x': ZP7[0], 'y': ZP7[1], 'z': ZP7[2] + 0.5, 'text': '+63 XP', 't0': round(W(7, 11) - 0.03, 2), 'dx': 0, 'dy': -96, 'size': 46, 'col': '#8fd45a'}]), cy=760)
cards.append({'type': 'evo', 't0': round(W(7, 16) - 0.05, 2), 't1': round(c - 0.1, 2), 'y': 280, 'head': 'NEXT EVOLUTION', 'sub': '27 XP TO GO', 'count': '973 / 1,000 XP', 'frac': 0.973})
fx(W(7, 11), 'evolve'); fx(W(7, 15), 'chime'); fx(W(7, 16), 'pop'); flash(W(7, 15), 0.2)
dcut(c, K3((0, A(*PQ6, 270, 560, 46), 46, None), (f7 - c, A(*PQ6, 270, 560, 56), 56, 'sine')), M(EGGS, pu=PS6, pN=6, pGap=1.0, pdir=-1, pwalk=0, prise=K((c, 0), (W(7, 31), 0), (W(7, 33) + 0.3, 1, 'out')), nCast=K((c, 0.3), (W(7, 30), 0.3), (W(7, 31), 1)), nWisp=g(W(7, 30), W(7, 33), 0, 1), tilt23=0.8), cy=820)
cards.append({'type': 'count', 't0': round(W(7, 26) - 0.05, 2), 't1': round(W(7, 31) - 0.1, 2), 'y': 280, 'n': 13, 'dur': 0.7, 'suffix': '', 'sub': 'SHARES OF DAY 5'})
cards.append({'type': 'evo', 't0': round(W(7, 33) + 0.3, 2), 't1': round(f7 - 0.1, 2), 'y': 280, 'head': 'NEXT SKELETON', 'sub': '97 SHARES TO GO', 'count': '3 / 100 SHARES', 'frac': 0.03})
fx(W(7, 26), 'pops'); fx(W(7, 31), 'zap'); fx(W(7, 32), 'bones'); fx(W(7, 33), 'chime')

# ================================================================== take 12 · AND THEN... SOMETHING MOVED INSIDE THE EGG. 94 DAYS UNTIL THE LEGENDARY HERO.   (calm: the egg in the evening, Kars asleep on it)
a = start[12] - 0.06; MV = W(12, 3); CLUE = WE(12, 6) + 0.02; c = CLUE + 0.55; f12 = start[13] - 0.06
AFT = M(GIN, EGGB, ZE, egGlow=0.9, egHalo=0.6, egCrack=0.5, **KTOP, kS=1.2, kSleep=0, kExc=0.2)
dcut(a, K3((0, EGC(84), 84, None), (MV - a, EGC(100), 100, 'sine'), (MV + 0.15 - a, EGC(114), 114, 'out'), (CLUE - a, EGC(120), 120, 'sine')), M(AFT, kSleep=K((a, 1), (MV, 1), (MV + 0.05, 0)), egWob=K((a, 0), (MV, 0), (MV + 0.05, 1), (MV + 0.9, 0.2)), egCrack=K((a, 0.5), (MV, 0.5), (MV + 0.2, 0.9)),
     egEye=K((a, 0), (MV + 0.5, 0), (MV + 0.7, 1), (CLUE - 0.1, 1), (CLUE, 0.2)), kExc=K((a, 0), (MV, 0), (MV + 0.1, 1)), kFly=K((a, 0), (MV, 0), (MV + 0.05, 1)), kz=K((a, KTOP['kz']), (MV, KTOP['kz']), (MV + 0.5, KTOP['kz'] + 0.6, 'out')),
     zmouth=K((a, 1), (MV, 1), (MV + 0.05, 3)), zfear=K((a, 0), (MV, 0), (MV + 0.1, 0.6)), zbang=K((a, 0), (MV, 0), (MV + 0.1, 1)), dgTorch=0.7), cy=820, shakes=[[round(MV - a, 2), 4]])
fx(a, 'hush'); fx(MV, 'thud'); fx(MV + 0.05, 'heart'); fx(MV + 0.6, 'growl'); fx(MV + 0.7, 'chime')
SPEC2 = MV
dcut(CLUE, K3((0, A(EG[0] - 0.3, EG[1] - 0.3, 0.6, 270, 540, 40), 40, None), (c - CLUE, A(EG[0] - 0.3, EG[1] - 0.3, 0.6, 270, 540, 42), 42, 'sine')), M(AFT, egWingG=1, egHalo=1.2, egGlow=1, kz=KTOP['kz'] + 0.6, kFly=1), cy=800)     # the hidden clue: the egg's shadow on the ground has wings
fx(CLUE, 'drip')
VST = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
cut(c, [[0, 0, 0, 1.1], [round(f12 - c, 3), 0, 20, 1.2, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST, lgGlow=1, lgEyes=g(c + 0.3, c + 0.6, 0, 1)), cy=775)
hb0 = round(c + 0.05, 2)
cards.append({'type': 'herobox', 't0': hb0, 't1': round(f12 - 0.15, 2), 'y': 205, 'from': 95, 'to': 94, 'flipAt': round(W(12, 7) - hb0, 2), 'label0': 'THE LEGENDARY HERO', 'unit0': 'DAYS LEFT'})
fx(c, 'wind'); fx(W(12, 7), 'tick'); fx(W(12, 7) + 0.02, 'impact'); flash(W(12, 7), 0.2)

# ================================================================== take 13 · WHAT SHOULD WE BUILD NEXT? THE NEXT PART OF THIS WORLD IS YOUR DECISION! VOTE IN THE COMMENTS ON INSTAGRAM AND TIKTOK. DAY 7 STARTS... NOW!
a = start[13] - 0.06; b = W(13, 5) - 0.08; e = W(13, 22) - 0.05
V13 = lambda s: A(0, 0, -30, 270, 520, s)
AFT2 = M(AFT, egEye=0, kz=KTOP['kz'], kFly=0)
dcut(a, K3((0, V13(11.2), 11.2, None), (b - a, V13(12.2), 12.2, 'sine')), M(AFT2, dgGhost=g(a + 0.1, a + 0.8, 0, 2), dgQ=1, dgGmax=2, dgOrd=0, dgGLab=PLAT, tilt23=2.2), cy=820)
cards.append({'type': 'vote', 't0': round(a + 0.05, 2), 't1': round(b - 0.08, 2), 'y': 300, 'l1': 'WHAT DO WE', 'l2': '*BUILD NEXT?*', 'pill': 'YOU DECIDE'})
fx(a, 'pops'); fx(W(13, 3), 'pop')
dcut(b, K3((0, EGC(70), 70, None), (e - b, EGC(84), 84, 'sine')), M(AFT2, zx=ZH5[0], zy=ZH5[1], zhug=1, zmouth=2, zears=1, zwig=1, zglow=1, kExc=0.5, tilt23=0.4), cy=780); fx(b, 'impact')
cards.append({'type': 'pill', 't0': round(W(13, 14) - 0.03, 2), 't1': round(e - 0.1, 2), 'y': 250, 'text': '2 WINNERS', 'sub': 'INSTAGRAM + TIKTOK', 'border': '#ffd43b', 'color': '#ffd43b'})
dcut(e, K3((0, EGC(54), 54, None), (D - e, EGC(60), 60, 'sine')), M(AFT2, zx=ZH5[0], zy=ZH5[1], zhug=1, tilt23=0.4), cy=820)
cards.append({'type': 'endcard', 't0': round(e + 0.02, 2), 't1': D + 0.5, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 7', 'pill': 'FOLLOW FOR DAY 7'})
flash(e, 0.7); fx(e, 'impact'); fx(e, 'boom'); fx(round(D - 0.03, 2), 'cut')
for k in (2, 3, 7): fx(start[k] - 0.06, 'whoosh')

# ------------------------------------------------------------------ the heartbeat (the Heart, then the egg)
BEAT = 60 / 104; beats = []
anchors = [(0.0, 2 * BEAT), (start[12] - 0.06, None), (SPEC2 + 0.2, 2 * BEAT)]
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
AUD = [(start[12] - 0.06, SPEC2)]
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
            else: step = 0; out.append([round(keys[i + 1][0] - 0.01, 3), l])
            if step > 0: out.append([round(keys[i + 1][0] - 0.03, 2), _lab(m0 + step)])
    return out

H0 = round(FALL0 - 0.06, 2)
ep = {
    'name': 'Infinite Dungeon · Day 6 · The egg', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': H0, 'to': round(e, 2), 'day': 6, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN', 'evoMax': 1000, 'evoUnit': 'XP', 'builds': 8, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 910], [round(W(7, 11), 2), 910], [round(W(7, 15) + 0.3, 2), 973]],
            'clock': holds([[H0, '7:10 AM'], [round(start[12] - 0.1, 2), '8:05 AM'], [round(start[12] - 0.06, 2), '10:42 PM'], [D, '10:58 PM']]),
            'villagers': [[0, 12], [round(W(6, 10), 2), 12], [round(W(6, 10) + 0.3, 2), 13], [round(W(7, 32), 2), 13], [round(W(7, 32) + 0.3, 2), 14]],
            'houses': [[0, 6], [round(W(5, 1) - 0.02, 2), 6], [round(W(5, 1) + 0.3, 2), 7], [round(W(6, 10) - 0.02, 2), 7], [round(W(6, 10) + 0.3, 2), 8]], 'dragon': [[0, 94]], 'dragonPulse': [round(W(12, 7), 2)], 'rules': [[0, 4]],
            'deltas': [{'t0': round(W(5, 1), 2), 'text': '+1 EGG', 'color': '#ff6a3a'}, {'t0': round(W(6, 10), 2), 'text': '+1 PARROT', 'color': '#ff5a3a'}, {'t0': round(W(7, 32), 2), 'text': '+1 SKELETON', 'color': '#8fd45a'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 88, 'key': 'D', 'sections': [[0, 'ambient'], [round(e, 2), 'ambient']]},
              'cave': [[round(start[2] - 0.06, 2), round(start[3] - 0.06, 2)], [round(start[6] - 0.06, 2), round(W(6, 19) - 0.08, 2)], [round(W(7, 25) - 0.08, 2), round(start[12] - 0.06, 2)]],
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}' + ('t' if k == 12 else '') + '.wav', start[k]] + ([VGAIN[k]] if k in VGAIN else []) for k in range(1, NT + 1) if k not in SKIP]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· fire at {SPEC0:.1f} s, the egg lands at {SPEC0B:.1f} s, fireball at {SPEC:.1f} s ({100 * SPEC / D:.0f}%), the egg moves at {SPEC2:.1f} s', '· takes', {k: start[k] for k in start})
