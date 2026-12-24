"""Provisional word times for Day 20 (until the real takes are aligned): about 2.6 words a second."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
TXT = {int(k): v for k, v in json.load(open(os.path.join(HERE, 'takes20.json')))['TXT'].items()}
LONG = ('me', 'instead', 'hall', 'others', 'yesterday', 'back', 'again', 'faster', 'problem', 'egg', 'moved', 'likes', 'midnight', 'in', 'rang', 'out', 'incubator', 'inside', 'decide', 'zero', 'stronger', 'follow', 'nine', 'road', 'heroes', 'key', 'swords', 'them', 'screamed', 'run', 'doors')
out = {}
for k, txt in TXT.items():
    t = 0.05; ws = []
    for w in txt.split():
        d = 0.17 + 0.055 * len(w); ws.append((w, round(t, 2), round(t + d - 0.03, 2))); t += d + (0.3 if w in LONG else 0.0)
    out[k] = ws
dst = os.path.join(ROOT, 'episodes', 'dungeon20', 'voice', 'words.json'); os.makedirs(os.path.dirname(dst), exist_ok=True)
if os.path.exists(dst) and json.load(open(dst)).get('real'): raise SystemExit('real words.json present: not overwritten')
json.dump(out, open(dst, 'w')); print('provisional words.json', {k: v[-1][2] for k, v in out.items()})
