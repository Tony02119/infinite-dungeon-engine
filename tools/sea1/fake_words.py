"""Provisional word times for Infinite Sea Day 1 (until the real takes are aligned): about 2.75 words a second, longer words take longer."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
TXT = {int(k): v for k, v in json.load(open(os.path.join(HERE, 'takes_sea1.json')))['TXT'].items()}
out = {}
for k, txt in TXT.items():
    t = 0.05; ws = []
    for w in txt.split():
        d = 0.16 + 0.055 * len(w); ws.append((w, round(t, 2), round(t + d - 0.03, 2))); t += d + (0.25 if w in ('ship', 'up', 'dungeon', 'away', 'key', 'creature', 'goblin', 'door', 'game', 'hull', 'attacking', 'zero', 'left', 'tomorrow', 'first', 'decide') else 0.0)
    out[k] = ws
dst = os.path.join(ROOT, 'episodes', 'sea1', 'voice', 'words.json')
if os.path.exists(dst) and json.load(open(dst)).get('real'): raise SystemExit('real words.json present: not overwritten')
json.dump(out, open(dst, 'w')); print('provisional words.json', {k: v[-1][2] for k, v in out.items()})
