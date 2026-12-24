import math

# ------------------------------------------------------------------ Day 12 helpers: the 5 % zoom, speakers, freeze frames
import re as _re
Z5 = 1.05
_rcut, _scut = rcut, scut
def rcut(t0, t1, P, s, z0, z1=None, *a, **kw):                                      # close-ups: the face above the captions
    if z0 >= 110 and 'sms12' not in str(kw.get('st', '')): s = (s[0], s[1] - 80)
    return _rcut(t0, t1, P, s, z0 * Z5, (z1 or z0) * Z5, *a, **kw)
def scut(t0, t1, X, Y, Z, sx, sy, z0, z1, *a, **kw): return _scut(t0, t1, X, Y, Z, sx, sy, z0 * Z5, z1 * Z5, *a, **kw)
def rtrack(t0, keys, st=None, life=''):                                                # a camera that follows a path: keys = [(t, (X, Y, Z), (sx, sy), z)]
    ks = []
    for i, (t, P, sc, z) in enumerate(keys):
        z5 = z * Z5; sc = (sc[0], sc[1] - 80) if z >= 110 else sc; c_ = RCAM(P[0], P[1], sc[0], sc[1], z5)
        ks.append([round(t - t0, 3), c_[0], c_[1], round(z5, 2)] + (['sine'] if i else []))
    S = M(dict(real9=1, icz9=keys[0][1][2]), LIFE, dict(lifeT9=life) if life else {}, st or {})
    cut(t0, ks, noHud=True, drift=0, push=0, cy=760, set=S)
_capt = capt
SPK = {'P': ('#ff9b6a', 'PRESTON'), 'E': ('#ff9ad5', 'THE EX'), 'M': ('#8cff9a', 'THE MANAGER'), 'H': ('#ffffff', None), 'ME': ('#ffffff', 'ME'), 'Z': ('#c9a6ff', 'ZERO')}
def capt(k, groups, who='H'):
    fix = lambda x: _re.sub(r'([*!])([^*!]+?)\1', lambda m: ' '.join(m.group(1) + w + m.group(1) for w in m.group(2).split()), x)
    n0 = len(caps); _capt(k, [(fix(t), n) for t, n in groups]); col, tag = SPK[who]
    for c in caps[n0:]:
        c['col'] = col
        if tag: c['who'] = tag
def freeze(t0, t1, P, s, z, st, name, sub, col, side='left', y=330, life=None):   # a freeze frame with the character's card
    S = M(st, dict(tfz=round(t0, 2), fz12=K((t0, 0), (t0 + 0.12, 1))))
    rcut(t0, t1, P, s, z, z * 1.02, st=S, life=life, drift=0)
    cards.append({'type': 'intro', 't0': round(t0 + 0.05, 2), 't1': round(t1, 2), 'y': y, 'name': name, 'sub': sub, 'col': col, 'side': side})
    fxg(t0, 'impact', 0.55); fxg(t0 + 0.05, 'whoosh', 0.4)

# ------------------------------------------------------------------ Day 12 states and places
# the money (Tony, 9 Dec): Day 11 ended at $1,003,112.40 before the investments; market $50,000, the cafe $300,000 -> $653,112.40.
# Day 12: +$900 (6 Instagram + 3 TikTok followers) -> $654,012.40; the chandelier and the coffee station cost $20,000 -> $634,012.40.
BAL0, BAL1, BAL2 = 653112.4, 654012.4, 634012.4
LIFE.update(bal9=BAL2, rew9=3700, balL9='BALANCE')
NIGHT = dict(set9='cafe', night12=1, sign11=1, ch12=1, chL12=1, cs12=1, ban12=1, steam11=1)
HERO = dict(who='hero', bag=1)                                                        # the hero comes straight from a delivery: red hoodie, the FOOD bag
PR0 = (4.55, 3.15); HR0 = (5.6, 3.35); EXS = (5.25, 2.2); MG0 = (1.3, 2.6); MG1 = (3.75, 4.05)
CROWD = dict(c1=dict(who='dinA', x=6.35, y=2.4, f=1, sit=1, e='smile', af='cup'), c2=dict(who='dinB', x=7.65, y=2.4, f=-1, sit=1, e='smile'),
             c3=dict(who='dinC', x=4.15, y=5.4, f=1, sit=1, e='smile', af='phone'), c4=dict(who='dinD', x=5.45, y=5.4, f=-1, sit=1, e='smile', af='cup'),
             c5=dict(who='bro', x=6.75, y=5.8, f=1, sit=1, e='smile'), c6=dict(who='dinA', x=8.05, y=5.8, f=-1, sit=1, e='smile', af='cup'))
def cast(**over):                                                                     # the reopening night: Preston, the ex, the hero, the manager, the crowd
    c = dict(CROWD, pres=dict(who='bf', x=PR0[0], y=PR0[1], f=1, e='smug', af='cup'), ex=dict(who='ex', x=EXS[0], y=EXS[1], f=-1, sit=1, e='smile'),
             hero=dict(HERO, x=HR0[0], y=HR0[1], f=-1, e='neutral', stain=1), mgr=dict(who='barista', x=MG0[0], y=MG0[1], f=1, e='smile'))
    for k, v in over.items(): c[k] = dict(c.get(k, {}), **v) if isinstance(v, dict) else v
    return c
TONIGHT = 'TONIGHT · 9:40 PM'; MORN12 = 'THIS MORNING · 9:00 AM'; DAYC = 'TODAY · 2:00 PM'; NIGHT12 = 'THAT NIGHT · 11:58 PM'
PCOL, ECOL, MCOL = '#ff9b6a', '#ff9ad5', '#8cff9a'
HZF = round(-39.18 - 9.4, 2); EGG = [-45.9, -1.6, HZF]
HEARTS = M(BASE10, FG1, ZERO, SH, fgB=1, fgDw=0, fgFire=0.6, mtB=1, mtDw=1, mtFire=1, zx=-47.6, zy=-0.9, zz=HZF, zf=1)
EGV = (-46.2, -1.4, HZF + 1.0)                                                         # the egg, close
RING = (-47.0, -2.4, HZF + 1.2)                                                        # the chamber: the Heart, the egg, Zero, the spirits
ZC = (-47.4, -0.9, HZF + 1.1)                                                          # Zero, close

# ------------------------------------------------------------------ 1 · cold open: the coffee, in slow motion
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.4, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 12', 'border': '#ffd43b', 'color': '#ffd43b'})
SA = [PR0[0] + 0.35, PR0[1], 1.08]; SB = [HR0[0] - 0.24, HR0[1] + 0.14, 0.92]
a, b = 0.0, W(1, 1) - 0.06; tp = 0.3; tl = 1.0                                         # the cup tips, the coffee arcs in slow motion and lands on him, then "Oops."
rcut(a, b, (5.05, 3.25, 1.3), (270, 600), 158, 176, st=M(NIGHT, c9=cast(), spillA=SA, spillB=SB, spill12=K((a, 0), (tp, 0), (tp + 1.2, 1, 'linear')),
     c9_pres=K((a, {'pour': 0}), (tp, {'pour': 0}), (tp + 0.35, {'pour': 1})), c9_hero=K((a, {'stain': 0, 'e': 'neutral'}), (tl - 0.03, {'stain': 0, 'e': 'neutral'}), (tl + 0.2, {'stain': 1, 'e': 'shock'})),
     mood12=K((a, 0), (tl, 0), (tl + 0.6, 0.8))), life=TONIGHT, shakes=[[round(tl - a, 2), 0.05]])
fxg(tp, 'whoosh', 0.6); fxg(tl, 'impact', 0.75); fxg(tl + 0.05, 'pop', 0.4)
c = T[2] - 0.06
rcut(b, c, (PR0[0], PR0[1], 1.6), (270, 560), 165, 180, st=M(NIGHT, c9=cast(pres=dict(e='smug', talk=1, af='cup', pour=1)), mood12=0.8), life=TONIGHT)
capt(1, [("OOPS.", 1), ("DELIVERY BOYS", 2), ("DON'T DRINK HERE.", 3)], 'P')
freeze(c - (GAP[1] - 0.06), c, (PR0[0], PR0[1], 1.6), (270, 560), 180, M(NIGHT, c9=cast(pres=dict(e='smug', af='cup', pour=1)), mood12=0.8), 'PRESTON', 'HER NEW BOYFRIEND. RICH. LOUD.', PCOL, 'right')
# 2 · the ex laughs
a, b = T[2] - 0.06, T[3] - 0.06
rcut(a, END(2) + 0.04, (EXS[0], EXS[1], 1.2), (270, 600), 160, 172, st=M(NIGHT, c9=cast(ex=dict(e='laugh', talk=1)), mood12=0.8), life=TONIGHT)
capt(2, [("BABE, STOP.", 2), ("HE'LL CRY.", 2)], 'E')
freeze(END(2) + 0.04, b, (EXS[0], EXS[1], 1.2), (270, 600), 172, M(NIGHT, c9=cast(ex=dict(e='laugh')), mood12=0.8), 'THE EX', 'LEFT ME FOR A RICHER GUY.', ECOL, 'left')
# 3 · him: calm, stained, a small smile
a = T[3] - 0.06; b = END(3) + 0.05
rcut(a, b, (HR0[0], HR0[1], 1.7), (270, 560), 170, 190, st=M(NIGHT, c9=cast(hero=dict(e='neutral')), mood12=K((a, 0.8), (W(3, 4), 0.8), (W(3, 4) + 0.6, 0.3)),
     c9_hero=K((a, {'e': 'neutral', 'glint': 0}), (W(3, 4) - 0.05, {'e': 'smug', 'glint': 1}))), life=TONIGHT)
fxg(W(3, 4), 'sparkle', 0.5)
capt(3, [("FUNNY THING IS...", 3), ("HE'S STANDING", 2), ("IN MY *CAFÉ*.", 3)], 'H')
c = b + 1.0
freeze(b, c, (HR0[0], HR0[1], 1.7), (270, 560), 190, M(NIGHT, c9=cast(hero=dict(e='smug')), mood12=0.3), 'ME', 'THE DELIVERY BOY. I OWN THIS PLACE.', '#ffd43b', 'right')
# the rewind: 12 HOURS EARLIER
d = T[4] - 0.06
rcut(c, d, (5.0, 4.0, 1.2), (270, 560), 60, 52, st=M(NIGHT, c9=cast(), gray9=K((c, 0), (c + 0.2, 1)), glitch9=K((c, 0.6), (c + 0.3, 0.2), (d, 0.6))), life=TONIGHT, drift=0)
cards.append({'type': 'pill', 't0': round(c + 0.1, 2), 't1': round(d, 2), 'y': 420, 'text': '12 HOURS EARLIER', 'border': '#ffffff', 'color': '#ffffff'})
fxg(c, 'rewind', 0.8); flash(d - 0.02, 0.5)

# ------------------------------------------------------------------ 4-6 · this morning: two orders, +$600
ROOM = dict(set9='room', day9=1, monitor9=0)
a, b = T[4] - 0.06, W(4, 7) - 0.06
rcut(a, b, (1.9, 1.3, 1.25), (270, 640), 150, 165, st=M(ROOM, bal9=BAL0, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smile', phoneGlow=1)}), life=MORN12)
c = T[5] - 0.06
rcut(b, c, (4.4, 3.0, 1.5), (270, 560), 58, 64, st=M(NIGHT, night12=0, bal9=BAL0, c9=dict(barista=dict(who='barista', x=MG0[0], y=MG0[1], f=1, e='smile')), ch12=0, chL12=0, cs12=0, ban12=0,
     dgLab=[bub((5.0, 2.75, 2.6), 'A CUP CHANDELIER?', W(4, 11) - 0.05, c + 0.1, dx=0, dy=-10, size=20, bg='#ffffff', col='#1a1c24'), bub((2.4, 1.8, 2.2), 'NEW COFFEE STATION?', W(4, 18) - 0.05, c + 0.1, dx=0, dy=-10, size=20, bg='#ffffff', col='#1a1c24')]), life=MORN12)
cards.append({'type': 'comment', 't0': round(W(4, 7) - 0.05, 2), 't1': round(T[5] - 0.15, 2), 'y': 236, 'user': 'Andrizzz', 'plat': 'TIKTOK', 'noAt': 1, 'text': 'Make an interesting cup chandelier design and a new coffee station PLSSS!'})
fxg(W(4, 7) - 0.05, 'pop', 0.6); fxg(W(4, 11) - 0.05, 'pop', 0.5); fxg(W(4, 18) - 0.05, 'pop', 0.5)
capt(4, [("THIS MORNING,", 2), ("YOU GAVE ME", 3), ("TWO *ORDERS*.", 2), ("*ANDRI* ON TIKTOK:", 3), ("A CHANDELIER", 2), ("MADE OF *CUPS*...", 3), ("AND A BRAND-NEW", 4), ("*COFFEE STATION*.", 2)])
a, b = T[5] - 0.06, W(5, 11) - 0.06
scut(a, b, *EGV, 270, 600, 80, 92, M(HEARTS, egGlow=1, egHalo=0.8, egCrack=0.7, egWob=0.3), cy=760)
cards.append({'type': 'comment', 't0': round(T[5] - 0.05, 2), 't1': round(T[6] - 0.15, 2), 'y': 236, 'user': 'jacopo.dm12', 'plat': 'INSTAGRAM', 'likes': 18,
              'text': 'Day 2 of asking to make the egg of the dragon hatch,and then add a make zero the king of the spirits'})
fxg(T[5] - 0.05, 'pop', 0.6)
c = T[6] - 0.06
scut(b, c, *ZC, 270, 600, 110, 124, M(HEARTS, egGlow=1, egCrack=0.7, zlook=0, zcast=K((b, 0), (W(5, 16), 0), (W(5, 17) + 0.3, 1))), cy=760)
fxg(W(5, 17), 'sparkle', 0.6)
capt(5, [("AND *JACOPO*", 2), ("ON INSTAGRAM,", 2), ("*18* LIKES,", 2), ("SECOND DAY IN A ROW:", 5), ("!HATCH! THE !EGG!...", 3), ("AND MAKE ZERO", 3), ("*KING* OF THE *SPIRITS*.", 4)])
a, b = T[6] - 0.06, T[7] - 0.06; td = W(6, 5)
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 220, 240, st=M(ROOM, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smug', phoneGlow=1)},
     bank9=K((a, 0.3), (td - 0.1, 0.45), (td + 0.35, 1)), rew9=K((a, 2800), (td + 0.2, 2800), (W(6, 7) + 0.4, 3700)), bkLbl='BALANCE', bkBal0='$653,112.40', bkBal1='$654,012.40', bkDep='+$900.00', bkDepL='9 NEW FOLLOWERS \u00b7 FOLLOWER REWARDS',
     bal9=K((a, BAL0), (td + 0.3, BAL0), (td + 0.35, BAL1))), life=None)
cards.append({'type': 'pill', 't0': round(W(6, 3) - 0.05, 2), 't1': round(td - 0.1, 2), 'y': 110, 'text': '+6 INSTAGRAM \u00b7 +3 TIKTOK \u00b7 +9 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
cards.append({'type': 'pill', 't0': round(W(6, 8) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 110, 'text': '5 SHARES · 57 / 100 TO THE NEXT SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(td, 'ding', 0.8); fxg(td + 0.2, 'coins', 0.8)
capt(6, [("*9* OF YOU", 3), ("FOLLOWED ME.", 2), ("*$900*.", 3), ("LET'S SPEND IT", 3), ("*WELL*.", 1)])

# ------------------------------------------------------------------ 7-9 · the orders, signed ZERO HOLDINGS; the manager reads them
a, b = T[7] - 0.06, T[8] - 0.06                                                        # the orders, typed on the phone
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 230, 246, st=M(ROOM, bal9=BAL1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='neutral', phoneGlow=1)},
     mail12=K((a, 0), (a + 0.35, 1)), mailT12=K((a, 0), (W(7, 0), 0), (END(7), 0.62, 'linear'))), life=MORN12)
fxg(a + 0.05, 'whoosh', 0.4)
c = T[9] - 0.06; ts = round(W(8, 8) - 0.05, 2)                                         # "and one rule": his face, then SEND on "the owner"
rcut(b, c, (1.9, 1.3, 1.25), (270, 600), 176, 192, st=M(ROOM, bal9=BAL1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smug', phoneGlow=1)},
     c9_hero=K((b, {'glint': 0}), (W(8, 7) - 0.03, {'glint': 0}), (W(8, 7), {'glint': 1}))), life=MORN12)
cards.append({'type': 'pill', 't0': ts, 't1': round(c - 0.05, 2), 'y': 150, 'text': 'SENT \u00b7 FROM ZERO HOLDINGS LLC', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(W(8, 7), 'sparkle', 0.5); fxg(ts, 'click', 0.8); fxg(ts + 0.1, 'whoosh', 0.5); fxg(ts + 0.3, 'notif', 0.6)
capt(7, [("CLOSE THE *CAFÉ* TODAY.", 4), ("HANG A *CHANDELIER*", 3), ("MADE OF CUPS.", 3), ("INSTALL A NEW", 3), ("*COFFEE STATION*.", 2), ("!REOPEN TONIGHT!.", 2)])
capt(8, [("AND *ONE RULE*:", 3), ("TREAT EVERY CUSTOMER", 3), ("LIKE HE'S", 2), ("*THE OWNER*.", 2)])
a, b = T[9] - 0.06, END(9) + 0.05
rcut(a, b, (1.4, 2.7, 1.5), (270, 600), 150, 160, st=M(NIGHT, night12=0, bal9=BAL1, ch12=0, chL12=0, cs12=0, ban12=0, c9=dict(mgr=dict(who='barista', x=1.4, y=2.7, f=1, e='shock', af='phone', phoneGlow=1))), life=MORN12)
capt(9, [("WHO *IS*", 2), ("THIS GUY?", 2)], 'M')
c = b + 0.9
freeze(b, c, (1.4, 2.7, 1.5), (270, 600), 160, M(NIGHT, night12=0, bal9=BAL1, ch12=0, chL12=0, cs12=0, ban12=0, c9=dict(mgr=dict(who='barista', x=1.4, y=2.7, f=1, e='shock', af='phone'))), 'THE MANAGER', 'HAS NEVER MET HER BOSS.', MCOL, 'right')
# the montage: the chandelier goes up, the copper station, the banner; the city sign
d = c + 2.3
WORK = dict(w1=dict(who='dinB', x=5.75, y=2.3, f=-1, e='smile', af='up'), w2=dict(who='dinD', x=4.35, y=3.35, f=1, e='smile', af='up'), mgr=dict(who='barista', x=3.6, y=2.4, f=1, e='smile', af='point'))
tpay = round(c + 0.5, 2)
rcut(c, d, (5.0, 2.9, 2.6), (270, 520), 72, 84, st=M(NIGHT, night12=0, bal9=K((c, BAL1), (tpay, BAL1), (tpay + 0.6, BAL2, 'out')), c9=WORK, ch12=K((c, 0), (d - 0.3, 1, 'linear')), chL12=K((c, 0), (d - 0.5, 0), (d - 0.1, 1)), cs12=K((c, 0), (c + 0.8, 0), (c + 1.6, 1)), ban12=K((c, 0), (c + 1.4, 0), (c + 1.9, 1))), life=DAYC)
cards.append({'type': 'pill', 't0': tpay, 't1': round(d - 0.1, 2), 'y': 150, 'text': '-$20,000 \u00b7 CUP CHANDELIER + COFFEE STATION', 'border': '#ff6b6b', 'color': '#ff6b6b'})
fxg(tpay, 'coins', 0.7)
for i in range(5): fxg(c + 0.1 + i * 0.42, 'click', 0.35)
fxg(d - 0.4, 'sparkle', 0.8)
e = T[10] - 0.06 - 1.0
rcut(d, e, (46.4, 53.5, 1.6), (270, 560), 50, 56, st=dict(set9='city', cafeSign11='reopen'), life=DAYC)
fxg(d + 0.05, 'whoosh', 0.5); fxg(d + 0.3, 'pop', 0.6)
f = T[10] - 0.06
rcut(e, f, (5.0, 4.0, 1.2), (270, 560), 52, 58, st=M(NIGHT, c9=cast(), glitch9=K((e, 0.5), (e + 0.3, 0)), mood12=0.8), life=TONIGHT, drift=0)
cards.append({'type': 'pill', 't0': round(e + 0.05, 2), 't1': round(f, 2), 'y': 420, 'text': 'BACK TO TONIGHT', 'border': '#ffffff', 'color': '#ffffff'})
fxg(e, 'rewind', 0.6)

# ------------------------------------------------------------------ 10-14 · tonight: "Who let you in?" "The owner."
a, b = T[10] - 0.06, T[11] - 0.06
rcut(a, b, (5.1, 3.2, 1.3), (270, 600), 118, 126, st=M(NIGHT, c9=cast(pres=dict(e='angry', talk=1, af='point')), mood12=0.8), life=TONIGHT)
capt(10, [("SERIOUSLY.", 1), ("WHO LET YOU IN?", 4)], 'P')
a, b = T[11] - 0.06, T[12] - 0.06
rcut(a, b, (HR0[0], HR0[1], 1.7), (270, 560), 190, 205, st=M(NIGHT, c9=cast(hero=dict(e='smug')), mood12=0.5), life=TONIGHT)
capt(11, [("*THE OWNER*.", 2)], 'ME')
fxg(END(11) + 0.1, 'hush', 0.4)
a, b = T[12] - 0.06, T[13] - 0.06
rcut(a, b, (4.9, 2.7, 1.5), (270, 600), 140, 150, st=M(NIGHT, c9=cast(pres=dict(e='laugh', talk=1, af='point'), ex=dict(e='laugh')), mood12=0.8), life=TONIGHT)
capt(12, [("THE OWNER?", 2), ("I *KNOW* THE OWNER.", 4), ("ONE CALL", 2), ("AND YOU'RE !OUT!.", 3)], 'P')
a, b = T[13] - 0.06, T[14] - 0.06
rcut(a, b, (4.6, 3.6, 1.2), (270, 600), 92, 98, st=M(NIGHT, c9=cast(mgr=dict(x=MG1[0], y=MG1[1], f=1, e='neutral', walk=1)), c9_mgr=K((a, {'x': 2.6, 'y': 3.8, 'walk': 1}), (a + 0.9, {'x': MG1[0], 'y': MG1[1], 'walk': 0})), mood12=0.8), life=TONIGHT)
capt(13, [("IS THERE", 2), ("A PROBLEM?", 2)], 'M')
a, b = T[14] - 0.06, END(14) + 0.1
rcut(a, b, (PR0[0], PR0[1], 1.6), (270, 560), 170, 182, st=M(NIGHT, c9=cast(pres=dict(e='smug', talk=1, af='point'), mgr=dict(x=MG1[0], y=MG1[1], f=1)), mood12=0.8), life=TONIGHT)
capt(14, [("TELL YOUR BOSS", 3), ("*PRESTON* SAYS HI.", 3)], 'P')
# the text, under the table
c = T[15] - 0.06; tr = b + 0.5; tt0 = b + 1.1; tt1 = c - 0.65; tsd = c - 0.45
rcut(b, c, (HR0[0], HR0[1], 1.3), (270, 640), 160, 172, st=M(NIGHT, c9=cast(hero=dict(e='smug', af='phone', phoneGlow=1), mgr=dict(x=MG1[0], y=MG1[1], f=1, af='phone', phoneGlow=1)), mood12=0.6,
     sms12=K((b, 0), (tr, 0), (tr + 0.3, 1)), smsIn12=K((tr, 0), (tr + 0.25, 1)), smsT12=K((tt0, 0), (tt1, 1, 'linear')), smsSend12=K((tsd, 0), (tsd + 0.2, 1))), life=TONIGHT)
fxg(tr, 'notif', 0.8); fxg(tt0, 'tick', 0.3); fxg(tsd, 'click', 0.7)
# ------------------------------------------------------------------ 15-18 · "Please leave." "Do you know who I am?" "No. Neither does the owner."
a, b = T[15] - 0.06, W(15, 8) - 0.06
rcut(a, b, (MG1[0], MG1[1], 1.5), (270, 600), 150, 160, st=M(NIGHT, c9=cast(mgr=dict(x=MG1[0], y=MG1[1], f=1, e='neutral', af='phone', phoneGlow=1, talk=1))), life=TONIGHT)
c = T[16] - 0.06; tq = W(15, 8)
crowd_turn = {f'c9_{n}': K((b, {'f': CROWD[n]['f'], 'e': 'smile', 'look': 0}), (tq + 0.05 * j, {'f': CROWD[n]['f'], 'e': 'smile', 'look': 0}), (tq + 0.05 * j + 0.04, {'f': -1 if CROWD[n]['x'] > PR0[0] else 1, 'e': 'shock', 'look': 1})) for j, n in enumerate(CROWD)}
rcut(b, c, (5.0, 3.7, 1.1), (270, 560), 84, 96, st=M(NIGHT, c9=cast(mgr=dict(x=MG1[0], y=MG1[1], f=1, talk=1), pres=dict(e='shock')), spot12=[PR0[0], PR0[1], 1.0], spotA12=K((b, 0), (tq, 0), (tq + 0.5, 1)), mood12=K((b, 0.8), (W(15, 15), 0.8), (END(15), 0.2)),
     dgLab=[bub((CROWD[n]['x'], CROWD[n]['y'], 1.75), '!', round(tq + 0.05 * j, 2), c + 0.1, dx=0, dy=-20, size=20, bg='#ffffff', col='#c8283c') for j, n in enumerate(CROWD)], **crowd_turn), life=TONIGHT)
fxg(tq, 'hush', 0.7)
capt(15, [("THE OWNER HAS", 3), ("!NEVER HEARD! OF YOU,", 4), ("SIR.", 1), ("AND YOU JUST BROKE", 4), ("HIS *ONLY RULE*.", 3), ("PLEASE *LEAVE*.", 2)], 'M')
a, b = T[16] - 0.06, T[17] - 0.06
rcut(a, b, (PR0[0], PR0[1], 1.6), (270, 560), 180, 196, st=M(NIGHT, c9=cast(pres=dict(e='angry', talk=1, af='point')), spot12=[PR0[0], PR0[1], 1.0], spotA12=1), life=TONIGHT, shakes=[[0.3, 0.04]])
capt(16, [("DO YOU KNOW", 3), ("!WHO I AM?!", 3)], 'P')
a, b = T[17] - 0.06, END(17) + 0.1
rcut(a, b, (MG1[0], MG1[1], 1.5), (270, 600), 160, 168, st=M(NIGHT, c9=cast(mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile', talk=1)), spotA12=0), life=TONIGHT)
capt(17, [("*NO*.", 1), ("NEITHER DOES", 2), ("*THE OWNER*.", 2)], 'M')
# Preston storms out (Tony, 10 Dec: redone). He turns on his heel, then stomps between the tables to the door, the camera on his heels;
# the whole room turns to watch him, two customers film him, the manager smiles. The bell over the door, the slam. Then the ex, frozen, and the hidden clue.
c = T[18] - 0.06; tA = b; tB = round(b + 0.5, 2)
PATH = [PR0, (4.35, 4.45), (3.45, 5.15), (3.5, 7.25), (4.45, 7.85), (4.5, 8.55)]
SPD = 2.4; tw = [tB]
for p0, p1 in zip(PATH, PATH[1:]): tw.append(round(tw[-1] + math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / SPD, 2))
tDoor = round(tw[4] + (8.0 - 7.85) / 0.7 * (tw[5] - tw[4]), 2); tOut = tw[5]
pk = [(tA, {'x': PR0[0], 'y': PR0[1], 'f': 1, 'walk': 0, 'e': 'angry'}), (tA + 0.2, {'x': PR0[0], 'y': PR0[1], 'f': 1, 'walk': 0, 'e': 'angry'}),
      (tA + 0.23, {'x': PR0[0], 'y': PR0[1], 'f': -1, 'walk': 0, 'e': 'angry'}), (tB, {'x': PR0[0], 'y': PR0[1], 'f': -1, 'walk': 1, 'e': 'angry'})]
for (px, py), tt in zip(PATH[1:], tw[1:]): pk.append((tt, {'x': px, 'y': py, 'f': -1, 'walk': 1, 'e': 'angry'}, 'linear'))
WATCH = {n: dict(CROWD[n], f=-1, look=1, e=('laugh' if n in ('c2', 'c5') else 'smile')) for n in CROWD}
WATCH['c4'].update(af='phone', phoneGlow=1); WATCH['c6'].update(af='phone', phoneGlow=1)
turn = {f'c9_{n}': K((tB, {'f': CROWD[n]['f'], 'look': 0}), (tB + 0.25 + 0.07 * j, {'f': CROWD[n]['f'], 'look': 0}), (tB + 0.28 + 0.07 * j, {'f': -1, 'look': 1})) for j, n in enumerate(CROWD)}
X1 = dict(NIGHT, c9=cast(pres=dict(e='angry', af=None), mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile'), ex=dict(e='shock')), c9_pres=K(*pk), mood12=0.25)
rcut(tA, tB, (PR0[0], PR0[1], 1.4), (270, 600), 150, 158, st=dict(X1, dgLab=[bub((PR0[0], PR0[1], 1.95), 'UGH!', tA + 0.15, tB, dx=-30, dy=-24, size=24, bg='#ffffff', col='#c8283c', rot=-6)]), life=TONIGHT)
X2 = dict(X1, c9=cast(pres=dict(e='angry', af=None), mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile'), ex=dict(e='shock'), **WATCH), **turn)
ZT = [124, 120, 116, 112, 110, 110]                                                    # the camera on his heels: on him at every turn of the path
rtrack(tB, [(tB, (PR0[0], PR0[1], 1.1), (270, 560), ZT[0])] + [(tt, (px, py, 1.1), (270, 560), z) for (px, py), tt, z in zip(PATH[1:5], tw[1:5], ZT[1:5])]
       + [(tOut, (4.47, 8.0, 1.1), (270, 560), ZT[5])], st=X2, life=TONIGHT)
fxg(tA + 0.15, 'whoosh', 0.5)
for k in range(int((tw[4] - tB) / 0.21)): fxg(tB + 0.05 + k * 0.21, 'click', 0.18)             # his heels on the floor
fxg(tDoor, 'bell', 0.45); fxg(tOut, 'clash', 0.4); fxg(tOut + 0.02, 'impact', 0.45)                  # the bell over the door, then the slam on the cut
t2 = tOut; tg = round(t2 + 0.55, 2)
rcut(t2, c, (5.4, 2.8, 1.3), (270, 600), 120, 132, st=M(NIGHT, c9=cast(pres=dict(a=0), ex=dict(e='shock', f=1, look=1), hero=dict(e='smug', af='cup'), mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile'), **WATCH),
     c9_ex=K((t2, {'e': 'shock', 'look': 0}), (tg - 0.03, {'e': 'shock', 'look': 0}), (tg, {'e': 'shock', 'look': 1}), (tg + 0.5, {'e': 'shock', 'look': 1}), (tg + 0.53, {'e': 'shock', 'look': 0})),
     dgLab=[bub((HR0[0] - 0.2, HR0[1] + 0.3, 0.95), 'ZERO HOLDINGS', tg - 0.05, tg + 0.55, dx=0, dy=-8, size=14, bg='#1a3a8a', col='#ffffff')]), life=TONIGHT)
fxg(tg - 0.05, 'notif', 0.4)
a, b = T[18] - 0.06, T[19] - 0.06
rcut(a, b, (5.45, 3.15, 1.9), (270, 600), 132, 104, st=M(NIGHT, c9=cast(pres=dict(a=0), hero=dict(e='wink', af='cup', glint=1), ex=dict(e='shock', look=1), mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile'))), life=TONIGHT)
fxg(T[18], 'sparkle', 0.7)
capt(18, [("NICE *CHANDELIER*.", 2)], 'ME')

# ------------------------------------------------------------------ 19-22 · that night: the egg hatches, the spirits, "Kneel."
SITB = {'x': 1.9, 'y': 1.3, 'z': 0.0, 'sit': 1, 'lie': 0}; LIEB = {'x': 0.85, 'y': 1.95, 'z': 0.58, 'sit': 0, 'lie': 1}
a, b = T[19] - 0.06, W(19, 5) - 0.06
rcut(a, b, (1.25, 1.35, 0.9), (270, 520), 118, 128, st=dict(set9='room', monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='headset', ab='headset', e='smile', noShadow=1)},
     c9_hero=K((a, M(SITB, vr=1)), (a + 0.15, M(SITB, vr=1)), (a + 0.5, M(SITB, vr=0)), (a + 0.6, M(SITB, vr=0)), (a + 1.15, M(LIEB, vr=0))), blanket9=K((a, 0), (a + 1.0, 0), (a + 1.25, 1))), life=NIGHT12)
fxg(a + 0.6, 'click', 0.6); fxg(b - 0.3, 'riser', 0.5)
c = T[20] - 0.06; th = round(END(19) + 0.5, 2)                                         # the burst
HB = K((b, 0), (W(19, 9), 0.1), (th - 0.1, 0.45, 'linear'), (th + 0.12, 0.55), (c - 0.2, 0.9, 'out'))
scut(b, c, *EGV, 270, 600, 84, 104, M(HEARTS, egGlow=1, egHalo=0.8, egCrack=K((b, 0.6), (th, 1)), egWob=K((b, 0.3), (th, 1)), egA=K((b, 1), (th, 1), (th + 0.05, 0)), htB=HB, htT=K((b, 0), (th, 0), (th + 2.4, 1.2, 'out')),
     kFly=K((b, 0), (th - 0.1, 0), (th, 1)), ky=EGG[1], kf=-1, kz=K((b, EGG[2] + 1.55), (th, EGG[2] + 1.55), (th + 0.8, EGG[2] + 2.8, 'out')), kx=K((b, EGG[0]), (th + 0.8, EGG[0] + 0.9, 'out')), bdLook=K((b, 0), (c - 0.6, 0), (c - 0.2, 1))), cy=760, shakes=[[round(th - b, 2), 7]])
flash(th, 0.9); fxg(W(19, 10), 'riser', 0.6); fxg(th, 'boom', 0.9); fxg(th + 0.1, 'impact', 0.6); fxg(th + 0.6, 'sparkle', 0.6)
cards.append({'type': 'label', 't0': round(th + 0.6, 2), 't1': round(c, 2), 'y': 150, 'text': 'THE DRAGON KING · REBORN', 'sub': 'IDEA BY @JACOPO.DM12', 'color': '#ffd43b'}) if False else None
capt(19, [("THAT NIGHT,", 2), ("I *LOGGED IN*.", 3), ("AND THE *EGG*...", 3), ("WAS ALREADY", 2), ("!CRACKING!.", 1)])
a, b = T[20] - 0.06, T[21] - 0.06; tz = round(END(20) + 0.3, 2)
POST = dict(egA=0, htB=1, htT=3.5, egGlow=1)
scut(a, b, *EGV, 270, 600, 104, 116, M(HEARTS, POST, bdLook=1, bdF=K((a, -1), (tz - 0.05, -1), (tz, 1)), kf=-1, kFly=K((a, 1), (tz - 0.3, 1), (tz, 0)), kx=K((a, EGG[0] + 0.9), (tz, EGG[0] + 0.95)), ky=EGG[1], kz=K((a, EGG[2] + 2.8), (tz, EGG[2] + 0.9, 'out')),
     bdSneeze=K((a, 0), (tz + 0.2, 0), (tz + 0.35, 0.8), (tz + 1.0, 0)), kBurn=K((a, 0), (tz + 0.4, 0), (tz + 0.6, 1)),
     dgLab=[lab8((EGG[0], EGG[1], EGG[2] + 2.3), 'THE DRAGON KING', 'IDEA BY @JACOPO.DM12', T[20] + 0.3, '#ffd43b', dy=-40, size=24, subSize=10),
            bub((EGG[0] + 0.95, EGG[1], EGG[2] + 1.7), 'HOT! HOT!', tz + 0.6, b + 0.1, dx=20, dy=-30, size=22, bg='#ffffff', col='#c8283c', rot=-4)]), cy=760)
fxg(T[20] + 0.3, 'bell', 0.35); fxg(tz + 0.3, 'zap', 0.5); fxg(tz + 0.6, 'pop', 0.6)
capt(20, [("THE *DRAGON KING*.", 3), ("*BORN AGAIN*...", 2), ("IN MY DUNGEON.", 3)])
a, b = T[21] - 0.06, T[22] - 0.06
scut(a, b, *RING, 270, 600, 50, 66, M(HEARTS, POST, bdLook=1, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, kBurn=1, spB=K((a, 0), (W(21, 8), 1, 'linear')), spAtk=K((a, 0), (W(21, 9), 0), (W(21, 11), 1))), cy=760)
fxg(a + 0.1, 'hush', 0.6); fxg(W(21, 2), 'riser', 0.6); fxg(W(21, 9), 'clash', 0.5)
capt(21, [("THEN *EVERY HERO*", 3), ("WHO EVER !DIED!", 3), ("DOWN HERE", 2), ("CAME BACK.", 2), ("!FOR HIM!.", 2)])
a = T[22] - 0.06; b = END(22) + 0.15; tk = W(22, 0)
scut(a, b, *ZC, 270, 600, 120, 132, M(HEARTS, POST, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, kBurn=1, zcast=1, zglow=2, spB=1, spAtk=1), cy=760)
capt(22, [("!KNEEL!.", 1)], 'Z')
c = T[23] - 0.06
scut(b, c, *RING, 270, 600, 56, 84, end=(-47.4, -1.0, HZF + 1.35, 270, 620), st=M(HEARTS, POST, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, kBurn=K((b, 1), (c, 0.3)), zcast=1, spB=1, spAtk=K((b, 1), (b + 0.2, 0)), spK=K((b, 0), (b + 0.5, 1)), knW=K((b, 0), (b + 1.0, 1, 'linear')),
     crB=K((b, 0), (b + 0.6, 0), (b + 1.4, 1)), bdSh=K((b, 0), (c - 0.9, 0), (c - 0.2, 1)), bdSleep=K((b, 0), (c - 0.4, 0), (c - 0.1, 1)),
     dgLab=[lab8((-47.6, -0.9, HZF + 2.3), 'ZERO · KING OF THE SPIRITS', 'IDEA BY @JACOPO.DM12', b + 1.3, '#7fd8ff', dy=-40, size=22, subSize=10),
            bub((EGG[0] + 0.95, EGG[1], EGG[2] + 1.6), 'KING! KING!', b + 1.6, c + 0.1, dx=-50, dy=-36, size=22, bg='#ffffff', col='#1a3a8a', rot=4)]), cy=760, shakes=[[0.05, 8]])
flash(b + 0.02, 0.7); fxg(b, 'boom', 0.9); fxg(b + 1.3, 'bell', 0.7); fxg(b + 1.6, 'pop', 0.6)

# ------------------------------------------------------------------ 23-24 · her room: the search. The vote.
EXR = dict(set9='exroom', c9={'ex': dict(who='ex', x=1.2, y=3.0, z=0.7, f=1, lie=1, lieA=1.0, e='neutral', af='phone', phoneGlow=1)})
a, b = T[23] - 0.06, T[24] - 0.06; tr2 = END(23) + 0.15
rcut(a, b, (1.6, 3.0, 1.1), (270, 640), 150, 165, st=M(EXR, search12=K((a, 0), (a + 0.9, 0), (a + 1.2, 1)), srT12=K((a + 1.25, 0), (END(23) + 0.35, 1, 'linear')), srRes12=K((tr2 + 0.4, 0), (tr2 + 0.65, 1))), life=NIGHT12)
fxg(a + 1.3, 'tick', 0.3); fxg(tr2 + 0.4, 'notif', 0.7); fxg(b - 0.15, 'hush', 0.6)
capt(23, [("SHE'S *LOOKING*", 2), ("FOR ME.", 2)])
D = round(END(24) + 2.6, 2)
a = T[24] - 0.06
scut(a, D, *ZC, 270, 600, 122, 112, M(HEARTS, POST, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, kBurn=0.3, spB=1, spK=1, crB=1, bdSh=1, bdSleep=1), cy=760)
cards.append({'type': 'vote', 't0': round(W(24, 0) - 0.05, 2), 't1': round(W(24, 8) - 0.1, 2), 'y': 300, 'l1': 'NAME MY DRAGON', 'l2': '*MOST LIKED NAME WINS*', 'pill': 'COMMENT BELOW'})
cards.append({'type': 'pill', 't0': round(W(24, 8) - 0.05, 2), 't1': round(END(24) + 0.2, 2), 'y': 300, 'text': 'AND HER... SHOULD SHE FIND OUT?', 'border': ECOL, 'color': ECOL})
cards.append({'type': 'endcard', 't0': round(END(24) + 0.25, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 12', 'pill': 'FOLLOW FOR DAY 13'})
fxg(W(24, 0) - 0.05, 'impact', 0.5); fxg(END(24) + 0.25, 'impact', 0.6)
capt(24, [("NAME MY *DRAGON*.", 3), ("THE MOST LIKED NAME", 4), ("*WINS*.", 1), ("AND HER...", 2), ("SHOULD SHE", 2), ("!FIND OUT?!", 2)])
