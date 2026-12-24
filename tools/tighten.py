"""Tighten each take: cap pauses between phrases, trim edges. Writes tight-NN.wav and phrases.json (phrase times inside each tight take)."""
import sys, subprocess, json, numpy as np
SR = 48000
PH = {
 1: ["DAY 5.", "*17,000* OF YOU!", "YESTERDAY...", "WE !BLED!.", "TONIGHT...", "WE *PARTY*!"],
 2: ["THIS MORNING?", "*1,600* NEW VILLAGERS!", "A BRAND NEW *RING*... AROUND THE VILLAGE!"],
 3: ["MOST LIKED COMMENT.", "*242* LIKES.", "\"CAN WE MAKE *A BAR*...", "AND I AM THE *BARTENDER*?\"", "*COLIN*.", "*TOBIAS*.", "YOU'RE *HIRED*!"],
 4: ["WHERE THE GOBLINS !BURNED! OUR HOMES...", "WE BUILD *A BAR*!", "NO.", "*TWO* BARS!"],
 5: ["THEN...", "NO MORE *WOOD*.", "THE FOUNDER'S HOUSE?", "*STONE*!", "TEDDY'S FORGE?", "*STONE*!", "BENCE'S KITCHEN!", "PINTO'S CAMP!", "*STONE*, *STONE*, *STONE*!"],
 6: ["AND AT *SUNSET*...", "JIMMY'S *WALL*.", "THE WALL THAT *SAVED* US.", "MADE OF *WOOD*."],
 7: ["NOT ANYMORE!", "GATE AFTER *GATE*!", "TOWER AFTER *TOWER*!", "ALL THE WAY *AROUND*!"],
 8: ["*16,191* OF US...", "BEHIND *STONE*."],
 9: ["NIGHT FALLS.", "THE BARS *OPEN*.", "*COLIN* POURS!", "*TOBIAS* POURS!", "TO *DAY 5*!"],
 10: ["EVERYONE'S SINGING...", "NOBODY'S !WATCHING!.", "ON THE EAST WALL...", "A !SHADOW! CLIMBS.", "OVER THE TOP...", "AND !IN!.", "*16,191* OF US.", "!PLUS ONE!.", "*95* DAYS LEFT."],
 11: ["SAME RULES!", "ONE SUB...", "ONE *HOUSE*.", "TOP COMMENT...", "WE *BUILD* IT.", "SO...", "WHAT'S NEXT?", "YOU *DECIDE*!", "DAY 6 STARTS...", "!NOW!!"],
}
MAXP = float(sys.argv[1]) if len(sys.argv) > 1 else 0.42
import os
if os.path.exists('text.json'): PH = {int(k): v for k, v in json.load(open('text.json')).items()}
EXTRA = {tuple(map(int, k.split(','))): v for k, v in (json.load(open('extra.json')).items() if os.path.exists('extra.json') else [])}
def load(p):
    raw = subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)
def segs(x):
    w = int(0.02*SR); n = len(x)//w; e = 20*np.log10(np.sqrt((x[:n*w].reshape(n,w)**2).mean(1))+1e-9)
    thr = max(e.max()-38, -55); on = e > thr; out=[]; i=0
    while i<n:
        if on[i]:
            j=i
            while j<n and (on[j] or (j+1<n and on[j+1])): j+=1
            out.append([i*0.02,j*0.02]); i=j
        else: i+=1
    m=[]
    for s in out:
        if m and s[0]-m[-1][1] < 0.18: m[-1][1]=s[1]
        else: m.append(s)
    return [s for s in m if s[1]-s[0]>0.06]
res = {}
for k in sorted(PH):
    x = load(f'take-{k:02d}.mp3'); S = segs(x)
    assert len(S) == len(PH[k]), (k, len(S), len(PH[k]))
    pad = 0.04; parts=[]; times=[]; t=0.0
    for i,(a,b) in enumerate(S):
        a0 = max(0, a - pad); b0 = min(len(x)/SR, b + pad + 0.03)
        if i: gap = min(MAXP, S[i][0] - S[i-1][1]) + (EXTRA.get((k, i), 0) if os.path.exists('text.json') else (0.45 if (k, i) == (10, 6) else 0)); g = np.zeros(int(max(0, gap - 0.1) * SR)); parts.append(g); t += len(g)/SR
        seg = x[int(a0*SR):int(b0*SR)]; times.append([round(t + (a - a0), 3), round(t + (b - a0), 3), PH[k][i]]); parts.append(seg); t += len(seg)/SR
    y = np.concatenate(parts); f = np.ones(len(y)); n=int(0.004*SR); f[:n]=np.linspace(0,1,n); f[-n:]=np.linspace(1,0,n); y*=f
    subprocess.run(['ffmpeg','-v','error','-y','-f','f64le','-ar',str(SR),'-ac','1','-i','-',f'tight-{k:02d}.wav'], input=y.tobytes(), check=True)
    res[k] = {'dur': round(len(y)/SR, 3), 'phrases': times}
    print(k, f'{len(x)/SR:.2f} -> {len(y)/SR:.2f}s')
json.dump(res, open('phrases.json','w'), indent=1)
print('total voice', round(sum(r['dur'] for r in res.values()),2))
