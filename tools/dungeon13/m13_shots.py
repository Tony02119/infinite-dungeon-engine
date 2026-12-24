
# ------------------------------------------------------------------ Day 13 · places and states
DAYC13 = dict(set9='cafe', night12=0, sign11=1, ch12=1, chL12=0.3, cs12=1, ban12=0, steam11=1)
ROOM = dict(set9='room', day9=1, monitor9=0)
PENT = dict(set9='pent13', pentN13=0); PENTN = dict(set9='pent13', pentN13=1)
DOOR = (4.5, 7.9); HT = (6.15, 2.8); EXT = (5.25, 2.2)                                 # the door, where he stops at her table, her chair
DAYCROWD = dict(c4=dict(CROWD['c4']), c6=dict(CROWD['c6']))
def day13(**over):                                                                     # the cafe, 2:58 PM: the ex at her table, the manager, a few customers
    c = dict(DAYCROWD, ex=dict(who='ex', x=EXT[0], y=EXT[1], f=-1, sit=1, e='neutral', af='cup'), mgr=dict(who='barista', x=MG0[0], y=MG0[1], f=1, e='neutral'),
             hero=dict(HERO, x=HT[0], y=HT[1], f=-1, e='neutral', af='bag'))
    for k, v in over.items(): c[k] = dict(c.get(k, {}), **v) if isinstance(v, dict) else v
    return c
MORN13 = 'TODAY · 9:02 AM'; AFT13 = 'TODAY · 2:59 PM'; NIGHT13 = 'TONIGHT · 11:58 PM'
SLEEP = M(HEARTS, egA=0, htB=1, htT=3.5, egGlow=1, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, spB=1, spK=1, crB=1, bdSh=1, bdSleep=1)   # Day 12's last image
TQ = [[-46.9, -4.2, HZF], [-48.4, -4.9, HZF], [-50.3, -5.2, HZF], [-52.0, -4.6, HZF], [-52.6, -2.9, HZF], [-51.9, -1.2, HZF]]
CARVE = [HC[0] + 0.95, HC[1] + 0.95, HZF + 0.35]

# ------------------------------------------------------------------ 1 · cold open, 2:59 PM: she has his phone
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 13', 'border': '#ffd43b', 'color': '#ffd43b'})
a, b = 0.0, END(1) + 0.35
rcut(a, b, (5.6, 2.8, 1.35), (270, 600), 150, 166, st=M(DAYC13, c9=day13(ex=dict(sit=0, x=5.1, y=2.75, f=1, e='angry', af='phone', phoneGlow=1, talk=1), hero=dict(e='shock', af=None))), life=AFT13)
cards.append({'type': 'pill', 't0': 0.15, 't1': round(b, 2), 'y': 250, 'text': "YOU VOTED: SHE CAN'T FIND OUT.", 'border': ECOL, 'color': ECOL})
capt(1, [("IF IT'S NOT YOU...", 4), ("SHOW ME", 2), ("YOUR *PHONE*.", 2)], 'E')
fxg(0.0, 'impact', 0.5); fxg(0.05, 'hush', 0.3)
c = T[2] - 0.06
rcut(b, c, (5.0, 4.0, 1.2), (270, 560), 60, 52, st=M(DAYC13, c9=day13(ex=dict(sit=0, x=5.1, y=2.75, f=1, af='phone')), gray9=K((b, 0), (b + 0.2, 1)), glitch9=K((b, 0.6), (b + 0.3, 0.2), (c, 0.6))), life=AFT13, drift=0)
cards.append({'type': 'pill', 't0': round(b + 0.1, 2), 't1': round(c, 2), 'y': 420, 'text': '6 HOURS EARLIER', 'border': '#ffffff', 'color': '#ffffff'})
fxg(b, 'rewind', 0.8); flash(c - 0.02, 0.4)

# ------------------------------------------------------------------ 2-7 · this morning: the votes, the manager's text, the plan
BED = {'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smile', phoneGlow=1)}
a, b = T[2] - 0.06, T[3] - 0.06
rcut(a, b, (1.9, 1.3, 1.25), (270, 640), 160, 172, st=M(ROOM, c9=BED), life=MORN13)
cards.append({'type': 'comment', 't0': round(T[2] - 0.02, 2), 't1': round(b - 0.05, 2), 'y': 236, 'user': 'AJ', 'plat': 'TIKTOK', 'noAt': 1, 'text': 'Let her ahh not find out'})
fxg(T[2] - 0.02, 'pop', 0.6)
capt(2, [("*AJ* ON TIKTOK:", 3), ("LET HER", 2), ("!NOT! FIND OUT.", 3), ("*EASY*.", 1)])
c = T[4] - 0.06
rcut(b, c, (1.9, 1.3, 1.25), (270, 700), 230, 246, st=M(ROOM, c9=BED, sms13=K((b, 0), (b + 0.35, 1)), smsIn13=K((b, 0), (b + 0.45, 0), (b + 0.75, 1))), life=MORN13)
fxg(b + 0.4, 'notif', 0.8)
capt(3, [("A WOMAN CAME IN", 4), ("ASKING WHO", 2), ("OWNS THE CAFÉ.", 3), ("SHE'LL BE BACK", 3), ("AT *THREE*.", 2), ("SHE SAYS", 2), ("SHE !KNOWS!", 2), ("!SOMETHING!.", 1)], 'M')
d = T[5] - 0.06
rcut(c, d, (1.9, 1.3, 1.25), (270, 600), 186, 196, st=M(ROOM, c9={'hero': dict(BED['hero'], e='neutral')}), life=MORN13)
capt(4, [("NOT *EASY*.", 2)])
a, b = T[5] - 0.06, T[6] - 0.06                                                        # One, still asleep on Zero's shoulder (Day 12's last image)
scut(a, b, *ZC, 270, 600, 118, 128, SLEEP, cy=760)
cards.append({'type': 'comment', 't0': round(T[5] - 0.02, 2), 't1': round(b - 0.05, 2), 'y': 236, 'user': 'will_le_sculpteur', 'plat': 'INSTAGRAM', 'likes': 40, 'text': 'Name him "one"'})
fxg(T[5] - 0.02, 'pop', 0.6)
capt(5, [("AND *WILL*", 2), ("ON INSTAGRAM,", 2), ("*40* LIKES:", 2), ("NAME HIM *ONE*.", 3), ("*TONIGHT*.", 1)])
a, b = T[6] - 0.06, T[7] - 0.06
rcut(a, b, (1.9, 1.3, 1.25), (270, 640), 160, 170, st=M(ROOM, c9={'hero': dict(BED['hero'], e='smug')}), life=MORN13)
cards.append({'type': 'pill', 't0': round(T[6], 2), 't1': round(W(6, 6) - 0.1, 2), 'y': 150, 'text': '0 NEW FOLLOWERS · +$0', 'border': '#ff9b6a', 'color': '#ff9b6a'})
cards.append({'type': 'pill', 't0': round(W(6, 6) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 150, 'text': '2 SHARES · 59 / 100 TO THE NEXT SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
capt(6, [("*ZERO* NEW FOLLOWERS", 3), ("YESTERDAY.", 1), ("*ZERO* DOLLARS.", 2), ("ZERO...", 1), ("MY *FAVORITE* NUMBER.", 3)])
a, b = T[7] - 0.06, T[8] - 0.06; tm = round(END(7) + 0.15, 2)                          # the plan: an email with its words blurred, and for half a second, the schedule menu
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 230, 246, st=M(ROOM, c9={'hero': dict(BED['hero'], e='smug', glint=1)}, sched13=K((a, 0), (a + 0.35, 1), (b - 0.2, 1), (b, 0)), schedBody13=0, schedMenu13=K((tm - 0.03, 0), (tm, 1), (tm + 0.55, 1), (tm + 0.58, 0))), life=MORN13)
fxg(a + 0.05, 'whoosh', 0.4); fxg(tm, 'click', 0.5)
capt(7, [("SHE WANTS THE OWNER", 4), ("AT *THREE*?", 2), ("FINE.", 1), ("THE OWNER", 2), ("WILL *BE THERE*.", 3)])

# ------------------------------------------------------------------ 8 · Preston, the clip everywhere
a, b = T[8] - 0.06, W(8, 6) - 0.06
PRES = {'pres': dict(who='bf', x=0.8, y=3.0, f=1, sit=1, e='angry', af='phone', phoneGlow=1)}
rcut(a, b, (0.9, 3.0, 1.2), (270, 700), 220, 236, st=M(PENT, c9=PRES, viral13=K((a, 0), (a + 0.35, 1)), viralV13=K((a, 1.2e6), (b, 2.1e6, 'linear')), viralC13=K((a + 0.4, 0), (b - 0.2, 4, 'linear'))), life=None)
fxg(a + 0.05, 'whoosh', 0.4); fxg(a + 0.6, 'pop', 0.3); fxg(a + 1.0, 'pop', 0.3)
c = round(END(8) + 0.2, 2)
rcut(b, c, (1.4, 3.0, 1.3), (270, 600), 150, 166, st=M(PENT, c9={'pres': dict(who='bf', x=1.1, y=3.0, f=1, e='angry', af='cup', pour=0)}, c9_pres=K((b, {'x': 0.8, 'sit': 1}), (b + 0.45, {'x': 1.5, 'sit': 0})), mood12=0.3), life=None)
capt(8, [("TWO MILLION PEOPLE", 3), ("!LAUGHING! AT ME.", 3), ("HE WANTS TO *HIDE*?", 4), ("FINE.", 1), ("I'LL *WAIT*.", 2)], 'P')
fxg(W(8, 7), 'clash', 0.3)
# 2:58 PM, the street: he parks and walks in with the bag; across the street, by the university, a man in a navy suit is waiting (hidden in plain sight)
d = T[9] - 0.06
rcut(c, d, (49.4, 55.6, 1.0), (270, 560), 54, 60, st=dict(set9='city', scoot10=[48.9, 56.0, 1], clock10=14.97, cafeSign11='reopen',
     c9={'hero': dict(who='hero', x=48.6, y=55.8, f=-1, bag=1, af='bag', walk=1, e='neutral'), 'pres': dict(who='bf', x=51.6, y=57.6, f=-1, af='phone', phoneGlow=1, e='smug')},
     c9_hero=K((c, {'x': 48.6, 'y': 55.8}), (d, {'x': 47.15, 'y': 53.7}, 'linear'))), life='TODAY · 2:58 PM')
cards.append({'type': 'pill', 't0': round(c + 0.1, 2), 't1': round(d - 0.1, 2), 'y': 420, 'text': '2:58 PM', 'border': '#ffffff', 'color': '#ffffff'})
fxg(c + 0.05, 'whoosh', 0.4)

# ------------------------------------------------------------------ 9-14 · 2:59 PM: the trap. She ordered the delivery herself
CLK = lambda t0, t1: dict(count13=K((t0, 0), (t0 + 0.3, 1)), cnt13=K((t0, 60 - (T3 - t0)), (T3, 60.0, 'linear'), (T3 + 5, 60.0)))
T3 = round(T[18] - 0.05, 2)                                                            # 3:00:00 PM sharp
a, b = T[9] - 0.06, T[10] - 0.06
rcut(a, b, (4.9, 5.2, 1.1), (270, 560), 96, 104, st=M(DAYC13, c9=day13(hero=dict(walk=1, e='neutral')), c9_hero=K((a, {'x': DOOR[0], 'y': DOOR[1] - 0.2}), (b, {'x': HT[0] - 0.3, 'y': HT[1] + 1.2, 'walk': 0}, 'out'))), life=AFT13)
fxg(a, 'bell', 0.4)
capt(9, [("DELIVERY FOR...", 2), ("THE *CAFÉ*?", 2)])
c = T[11] - 0.06
rcut(b, c, (MG0[0], MG0[1], 1.5), (270, 600), 150, 160, st=M(DAYC13, c9=day13(hero=dict(x=HT[0] - 0.3, y=HT[1] + 1.2), mgr=dict(e='shock', talk=1))), life=AFT13)
capt(10, [("WE DIDN'T ORDER", 3), ("*ANYTHING*.", 1)], 'M')
d = END(11) + 0.15
rcut(c, d, (EXT[0], EXT[1], 1.2), (270, 600), 170, 182, st=M(DAYC13, c9=day13(hero=dict(x=HT[0] - 0.3, y=HT[1] + 1.2), ex=dict(e='smug', talk=1))), life=AFT13)
capt(11, [("*I* DID.", 2)], 'E')
e = T[12] - 0.06
freeze(d, e, (EXT[0], EXT[1], 1.2), (270, 600), 182, M(DAYC13, c9=day13(hero=dict(x=HT[0] - 0.3, y=HT[1] + 1.2), ex=dict(e='smug'))), 'THE EX', 'SHE SAW SOMETHING LAST NIGHT.', ECOL, 'right', life=AFT13)
a, b = T[12] - 0.06, W(12, 6) - 0.06; tz = W(12, 6)                                    # "Zero Holdings": a flash of last night (Day 12's hidden clue)
TWO = (5.6, 2.8, 1.3)
rcut(a, b, TWO, (270, 600), 140, 148, st=M(DAYC13, c9=day13(hero=dict(x=HT[0], y=HT[1], e='neutral'), ex=dict(e='angry', talk=1))), life=AFT13)
f = END(12) + 0.1
rcut(b, f, (5.4, 2.8, 1.3), (270, 600), 128, 134, st=M(NIGHT, c9=cast(pres=dict(a=0), ex=dict(e='shock', f=1, look=1), hero=dict(e='smug', af='cup')), fz12=0.55,
     dgLab=[bub((HR0[0] - 0.2, HR0[1] + 0.3, 0.95), 'ZERO HOLDINGS', b - 0.1, f + 0.1, dx=0, dy=-8, size=16, bg='#1a3a8a', col='#ffffff')]), life='LAST NIGHT')
flash(b - 0.02, 0.35); fxg(b, 'rewind', 0.4); fxg(b + 0.1, 'notif', 0.5)
capt(12, [("LAST NIGHT", 2), ("YOUR PHONE LIT UP.", 4), ("!ZERO! !HOLDINGS!.", 2), ("I *SAW* IT.", 3)], 'E')
a = f; b = T[14] - 0.06
rcut(a, b, (HT[0], HT[1], 1.7), (270, 560), 176, 186, st=M(DAYC13, c9=day13(hero=dict(x=HT[0], y=HT[1], e='smile', af='bag'))), life=AFT13)
capt(13, [("IT'S THE *DELIVERY APP*.", 4), ("THEY TEXT", 2), ("*EVERYONE*.", 1)])

# ------------------------------------------------------------------ 14-18 · the phone in her hand, the clock, the temptation
a, b = T[14] - 0.06, T[15] - 0.06; tg = W(14, 1)
rcut(a, b, TWO, (270, 600), 140, 150, st=M(DAYC13, CLK(a, b), c9=day13(hero=dict(x=HT[0], y=HT[1], e='neutral', af=None), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='angry', af=None, talk=1)),
     c9_ex=K((a, {'af': None}), (tg - 0.03, {'af': None}), (tg, {'af': 'phone'})), c9_hero=K((a, {'af': 'phone'}), (tg - 0.03, {'af': 'phone'}), (tg, {'af': None}))), life=AFT13, shakes=[[round(tg - a, 2), 0.03]])
fxg(tg, 'whoosh', 0.5); fxg(a + 0.3, 'tick', 0.4)
capt(14, [("THEN *SHOW* ME.", 3)], 'E')
c = T[16] - 0.06
rcut(b, c, (5.1, 2.75, 1.35), (270, 600), 176, 188, st=M(DAYC13, CLK(a, b), c9=day13(hero=dict(x=HT[0], y=HT[1]), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='sad', af='phone', phoneGlow=1, talk=1)), mood12=-0.0), life=AFT13)
capt(15, [("IF IT'S *YOU*...", 3), ("I'LL SAY IT.", 3), ("I WAS *WRONG*", 3), ("ABOUT YOU.", 2)], 'E')
d = T[17] - 0.06                                                                        # his inner voice: the camera holds on him, the room goes still
rcut(c, d, (HT[0], HT[1], 1.7), (270, 560), 190, 214, st=M(DAYC13, CLK(a, b), c9=day13(hero=dict(x=HT[0], y=HT[1], e='sad'), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='sad', af='phone')), fz12=0.35), life=AFT13, drift=0)
capt(16, [("*FOR ONE SECOND*...", 3), ("I WANTED HER", 3), ("TO *KNOW*.", 2)])
e = T3
rcut(d, e, TWO, (270, 600), 150, 158, st=M(DAYC13, CLK(a, b), c9=day13(hero=dict(x=HT[0], y=HT[1], e='smile'), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='neutral', af='phone'))), life=AFT13)
capt(17, [("THEN IT'S GOOD", 3), ("IT'S *NOT ME*.", 3)])
for k in range(int(T3 - a) - 1): fxg(a + 0.5 + k, 'tick', 0.35 if T3 - (a + 0.5 + k) > 5 else 0.6)
# 3:00:00: the proof, side by side (her hand: his phone, black; the manager's phone: ZERO HOLDINGS)
f = round(T3 + 2.6, 2)
rcut(e, f, TWO, (270, 600), 158, 162, st=M(DAYC13, count13=K((e, 1), (e + 0.25, 1), (e + 0.45, 0)), cnt13=60.0, split13=K((e, 0), (e + 0.15, 0), (e + 0.5, 1), (f - 0.25, 1), (f, 0)), splitN13=K((e + 0.05, 0), (e + 0.3, 1)),
     c9=day13(hero=dict(x=HT[0], y=HT[1], e='neutral'), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='shock', af='phone'))), life=AFT13, shakes=[[0.05, 0.03]])
flash(e, 0.5); fxg(e, 'ding', 1.0); fxg(e + 0.05, 'notif', 0.8); fxg(e + 0.1, 'impact', 0.4)
g = T[19] - 0.06
rcut(f, g, (MG0[0], MG0[1], 1.5), (270, 600), 150, 158, st=M(DAYC13, c9=day13(hero=dict(x=HT[0], y=HT[1]), mgr=dict(e='shock', af='phone', phoneGlow=1, talk=1), ex=dict(sit=0, x=5.1, y=2.75, f=-1, e='shock', af='phone'))), life=AFT13)
capt(18, [("IT'S *HIM*.", 2), ("I DON'T MEET PEOPLE", 4), ("WHO THREATEN", 2), ("MY STAFF.", 2), ("HER COFFEE", 2), ("IS *ON ME*.", 3)], 'M')
# she hands the phone back, leaves the coffee, and walks out
a, b = T[19] - 0.06, T[20] - 0.06; tw = END(19) + 0.2
rcut(a, b, (5.2, 4.0, 1.2), (270, 600), 104, 96, st=M(DAYC13, c9=day13(hero=dict(x=HT[0], y=HT[1], e='neutral', af='phone'), ex=dict(sit=0, x=5.1, y=2.75, f=-1, e='sad', af=None, talk=1)),
     c9_ex=K((a, {'x': 5.1, 'y': 2.75, 'walk': 0}), (tw, {'x': 5.1, 'y': 2.75, 'walk': 1}), (b, {'x': DOOR[0], 'y': DOOR[1], 'walk': 1}, 'linear'))), life=AFT13)
capt(19, [("KEEP THE *COFFEE*.", 3)], 'E')
fxg(b - 0.4, 'bell', 0.4)

# ------------------------------------------------------------------ 20 · how: "6 HOURS EARLIER", the email scheduled for 3:00 PM sharp
a, b = T[20] - 0.06, T[21] - 0.06; to = round(a + 1.3, 2)
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 230, 246, st=M(ROOM, c9={'hero': dict(BED['hero'], e='smug', glint=1)}, sched13=K((a, 0), (a + 0.3, 1)), schedBody13=1, schedMenu13=K((a, 1), (to - 0.1, 1), (to, 0)), schedOk13=K((to, 0), (to + 0.25, 1)),
     glitch9=K((a, 0.5), (a + 0.3, 0))), life=MORN13)
cards.append({'type': 'pill', 't0': round(a + 0.02, 2), 't1': round(a + 1.0, 2), 'y': 110, 'text': '6 HOURS EARLIER', 'border': '#ffffff', 'color': '#ffffff'})
fxg(a, 'rewind', 0.6); fxg(to, 'impact', 0.6); fxg(to + 0.05, 'sparkle', 0.5)
capt(20, [("RULE ONE", 2), ("OF BEING *NOBODY*:", 3), ("BE IN THE ROOM...", 4), ("WHEN THE OWNER", 3), ("DOESN'T *SHOW UP*.", 3)])

# ------------------------------------------------------------------ 21-23 · that night: the naming of One. His first real fire lights the chamber
DARK = M(SLEEP, torch13=[v for q in TQ for v in q], carveP=CARVE, trq13=0, dark13=0.85)
a, b = T[21] - 0.06, T[22] - 0.06
scut(a, b, *RING, 270, 600, 54, 62, M(DARK, bdSleep=K((a, 1), (END(21) - 0.2, 1), (END(21) + 0.1, 0))), cy=760)
fxg(a + 0.1, 'hush', 0.5)
capt(21, [("THAT NIGHT,", 2), ("MY DRAGON", 2), ("GOT HIS *NAME*.", 3)])
tn = W(22, 3); c = round(T[22] + LEN[22] + 1.1, 2)                                       # "Your name... is One.": he lifts him up
scut(b, c, *ZC, 270, 600, 112, 104, M(DARK, bdSleep=0, bdLook=1, zcast=K((b, 0), (b + 0.4, 1)), bdSh=K((b, 1), (b + 0.6, 0.6)), bdUp=K((b, 0), (b + 0.2, 0), (tn - 0.2, 1, 'out')), bdFlap=K((tn, 0), (tn + 0.3, 1)),
     dgLab=[lab8((-47.6, -0.9, HZF + 3.2), '[ SYSTEM ] NAME ACCEPTED', 'ONE', tn + 0.25, '#7fd8ff', dy=-40, size=22, subSize=16),
            bub((EGG[0] + 0.95, EGG[1], EGG[2] + 1.6), 'ONE?! ONE?!', tn + 0.7, c + 0.1, dx=-110, dy=-40, size=22, bg='#ffffff', col='#1a3a8a', rot=-4)]), cy=760)
capt(22, [("YOUR NAME...", 2), ("IS !ONE!.", 2)], 'Z')
fxg(tn, 'bell', 0.8); fxg(tn + 0.05, 'sparkle', 0.7); fxg(tn + 0.7, 'pop', 0.6)
d = c
cards.append({'type': 'intro', 't0': round(tn + 0.35, 2), 't1': round(c, 2), 'y': 470, 'name': 'ONE', 'sub': 'THE DRAGON. YOU NAMED HIM.', 'col': '#ff6a5a', 'side': 'left'})
# the fire: a jet sweeps the chamber, the torches catch one by one, the spirits raise their swords; in the light, for half a second, the carving on the dais
e = T[23] - 0.06; NTQ = len(TQ); tj = d + 0.15; tc = tj + 1.25
scut(d, e, -48.6, -2.9, HZF + 1.3, 270, 600, 76, 64, M(DARK, bdSleep=0, bdLook=1, zcast=1, bdSh=0.6, bdUp=1, bdFlap=1, bdF=1, jetT13=[TQ[0][0], TQ[0][1], HZF + 1.8], jetT13b=[TQ[-1][0], TQ[-1][1], HZF + 1.8],
     bdJet13=K((d, 0), (tj, 0), (tj + 2.2, 1, 'linear')), jetS13=K((tj, 0), (tj + 2.1, 1, 'linear')), trq13=K((tj + 0.3, 0), (tj + 2.3, NTQ, 'linear')), dark13=K((d, 0.85), (tj + 2.4, 0.25)),
     spAtk=K((tj + 1.6, 0), (tj + 2.1, 1)), carve13=K((tc - 0.03, 0), (tc, 1), (tc + 0.5, 1), (tc + 0.55, 0))), cy=760, shakes=[[round(tj - d, 2), 5]])
fxg(tj, 'boom', 0.8); fxg(tj + 0.1, 'riser', 0.5)
for i in range(NTQ): fxg(tj + 0.3 + i * 2.0 / NTQ, 'zap', 0.35)
fxg(tj + 1.7, 'clash', 0.5)
a, b = T[23] - 0.06, T[24] - 0.06
scut(a, b, *ZC, 270, 600, 116, 124, M(DARK, bdSleep=0, bdLook=1, zcast=0, bdSh=1, bdUp=0, trq13=NTQ, dark13=0.25, spAtk=1,
     dgLab=[lab8((-47.6, -0.9, HZF + 2.6), 'ONE', 'IDEA BY @WILL_LE_SCULPTEUR', T[23] + 0.2, '#ff6a5a', dy=-40, size=24, subSize=10)]), cy=760)
fxg(T[23] + 0.2, 'bell', 0.5)
capt(23, [("*ZERO*...", 1), ("AND *ONE*.", 2), ("LIKE IT WAS", 3), ("WRITTEN *SOMEWHERE*.", 2)])

# ------------------------------------------------------------------ 24-25 · that night, Preston's notes: the timing gives him away
a, b = T[24] - 0.06, T[25] - 0.06
rcut(a, b, (3.4, 1.2, 1.3), (270, 700), 220, 232, st=M(PENTN, c9={'pres': dict(who='bf', x=3.4, y=1.2, f=1, e='smug', af='phone', phoneGlow=1)}, notes13=K((a, 0), (a + 0.9, 0), (a + 1.25, 1)), notesT13=K((W(24, 8), 0), (END(24), 1, 'linear'))), life=None)
fxg(a + 0.05, 'whoosh', 0.4)
capt(24, [("WALKED IN AT *2:59*.", 6), ("EMAIL AT *THREE*.", 3), ("NOBODY'S", 1), ("THAT !LUCKY!.", 2)], 'P')
c = T[26] - 0.06
rcut(b, c, (3.4, 1.2, 1.3), (270, 700), 232, 240, st=M(PENTN, c9={'pres': dict(who='bf', x=3.4, y=1.2, f=1, e='smug', af='phone', phoneGlow=1)}, notes13=1, notesT13=1, notesC13=K((b, 0), (b + 0.6, 1)), mood12=0.5), life=None)
capt(25, [("FOLLOW", 1), ("THE !DELIVERY BOY!.", 3)], 'P')
fxg(b + 0.1, 'impact', 0.6); fxg(END(25) + 0.2, 'hush', 0.6)

# ------------------------------------------------------------------ 26 · the vote
D = round(END(26) + 2.6, 2)
a = T[26] - 0.06
scut(a, D, *ZC, 270, 600, 126, 114, M(DARK, bdSleep=0, bdLook=1, bdSh=1, trq13=NTQ, dark13=0.25, spAtk=0, spK=1), cy=760)
cards.append({'type': 'vote', 't0': round(W(26, 3) - 0.05, 2), 't1': round(END(26) + 0.2, 2), 'y': 300, 'l1': 'PRESTON KNOWS.', 'l2': '*WHAT DO I DO?*', 'pill': 'MOST LIKED IDEA WINS'})
cards.append({'type': 'endcard', 't0': round(END(26) + 0.25, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 13', 'pill': 'FOLLOW FOR DAY 14'})
fxg(W(26, 3) - 0.05, 'impact', 0.5); fxg(END(26) + 0.25, 'impact', 0.6)
capt(26, [("*PRESTON* KNOWS", 2), ("SOMETHING.", 1), ("WHAT DO I DO?", 4), ("THE MOST LIKED IDEA", 4), ("*WINS*.", 1)])
