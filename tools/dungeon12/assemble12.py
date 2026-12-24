import re
L = open('/home/claude/d8/iw-engine/tools/make_dungeon10.py').read().split('\n')
idx = lambda pat: next(i for i, l in enumerate(L) if l.startswith(pat))
head = L[:idx('# ------------------------------------------------------------------ the takes on the timeline')]
helpers = L[idx('LEN = {k: round'):idx('DGL10 = []') + 1]
helpers = [l for l in helpers if not l.startswith('LEN = ') and not l.startswith('for a_, b_ in zip(KS')]
rest = L[idx('BEAT = 60 / 104'):idx('S = lambda k: round(T[k] - 0.02, 2)')]
doc = '''"""Infinite Dungeon · Day 12 · "The Reopening" (9 Dec 2026), a short drama, about 2:20.
Votes of Day 11: Instagram @jacopo.dm12 (18 likes): "Day 2 of asking to make the egg of the dragon hatch,and then add a make zero the king of the spirits".
TikTok Andrizzz: "Make an interesting cup chandelier design and a new coffee station PLSSS!". 6 new followers on Instagram (24,034) and 3 on TikTok (2,358 on Day 9 -> 2,361): +$900, XP 144 -> 153. 5 shares (Day 11): skeletons 57 / 100.
Money (Tony): market $50,000 and the cafe $300,000 (Day 11), the chandelier and the coffee station $20,000: BALANCE $653,112.40 -> $654,012.40 -> $634,012.40.
Cold open: the café's night reopening under the cup chandelier; Preston spills coffee on the delivery boy, the ex laughs. "Funny thing is, he's standing in my café."
12 hours earlier: the two orders, +$600, the email to the manager signed ZERO HOLDINGS, the montage. Back to tonight: "The owner." The text under the table,
"Never heard of him." Preston is thrown out. The hidden clue: his phone lights up ZERO HOLDINGS and her eyes stop on it (0.5 s). That night the egg hatches, the baby dragon
sneezes fire on Kars, the dead heroes come back, "Kneel.", Zero is crowned king of the spirits. Her room: "ZERO HOLDINGS LLC owner", 1 result. Vote: name the dragon; should she find out?
Voice: 24 ElevenLabs takes (Adam + Preston, the ex, the manager), aligned in episodes/dungeon12/voice/words.json (provisional estimated times until the MP3s arrive).
python3 -I tools/make_dungeon12.py  ->  episodes/dungeon12/episode.json
"""'''
h = '\n'.join(head)
h = h[h.index('import json, math'):]
h = h.replace("EP = os.path.join(ROOT, 'episodes', 'dungeon10')", "EP = os.path.join(ROOT, 'episodes', 'dungeon12')")
out = doc + '\n' + h + '\n' + open('/tmp/t12/m12_body.py').read() + '\n'.join(helpers) + '\n' + open('/tmp/t12/m12_shots.py').read() + '\n' + '\n'.join(rest) + '\n' + open('/tmp/t12/m12_tail.py').read()
open('/home/claude/d8/iw-engine/tools/make_dungeon12.py', 'w').write(out); print('ok', len(out.split(chr(10))))
