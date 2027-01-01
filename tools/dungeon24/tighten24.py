"""Day 24, after prep24.py: shorten the silences inside each line of Adam and speed the voice up a little, so the episode keeps its pace.
A silence longer than CAP is cut to CAP (KEEP: longer beats wanted by the story). Works on episodes/dungeon24/voice/take-NN.wav, from a copy in voice_raw/ (made once, outside the engine).
python3 -I tools/dungeon24/tighten24.py <raw folder>"""
import os, shutil, subprocess, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); V = os.path.join(ROOT, 'episodes', 'dungeon24', 'voice'); RAW = sys.argv[1]
if not os.path.isdir(RAW): os.makedirs(RAW); [shutil.copy(os.path.join(V, f), RAW) for f in os.listdir(V) if f.endswith('.wav')]
CAP, TEMPO = 0.2, 1.07
KEEP = {1: 0.34, 2: 0.24, 4: 0.3, 5: 0.24, 11: 0.28, 14: 0.34, 15: 0.3, 16: 0.34, 17: 0.3, 18: 0.28, 19: 0.26}
tot = 0
for k in range(1, 20):
    x, sr = sf.read(os.path.join(RAW, f'take-{k:02d}.wav')); h = int(sr * 0.01); n = len(x) // h
    db = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9); quiet = db < -42
    cap = KEEP.get(k, CAP); out = []; i = 0; cuts = []
    while i < n:
        j = i
        while j < n and quiet[j] == quiet[i]: j += 1
        seg = x[i * h:(j * h if j < n else len(x))]
        if quiet[i] and (j - i) * 0.01 > cap and i > 0 and j < n:                       # keep the first half of the cap after the word and the last half before the next one, with a 6 ms fade at the join
            a = int(cap * sr * 0.55); b = int(cap * sr) - a; f = int(sr * 0.006); s1 = seg[:a].copy(); s2 = seg[-b:].copy(); s1[-f:] *= np.linspace(1, 0, f); s2[:f] *= np.linspace(0, 1, f)
            cuts.append(round((j - i) * 0.01, 2)); seg = np.concatenate([s1, s2])
        out.append(seg); i = j
    y = np.concatenate(out); tmp = os.path.join(V, 'tmp.wav'); sf.write(tmp, y, sr, subtype='PCM_16'); dst = os.path.join(V, f'take-{k:02d}.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'atempo={TEMPO}', '-ar', '48000', '-ac', '1', dst], check=True); os.remove(tmp)
    d = sf.info(dst).duration; tot += d; print(f'take {k:2d} {len(x) / sr:5.2f} -> {d:5.2f} s  silences cut: {cuts}')
print('total %.1f s' % tot)
