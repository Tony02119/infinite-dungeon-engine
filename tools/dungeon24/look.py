"""python3 -I tools/dungeon24/look.py n0 n1 [fracs]  ->  times inside the shots n0..n1-1"""
import json, sys
E = json.load(open('/home/claude/d8/iw-engine/episodes/dungeon24/episode.json')); a, b = int(sys.argv[1]), int(sys.argv[2]); fr = [float(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '0.3,0.85').split(',')]
print(' '.join(f"{s['t0'] + (s['t1'] - s['t0']) * f:.3f}" for s in E['shots'][a:b] for f in fr))
