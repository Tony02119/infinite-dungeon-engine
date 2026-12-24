"""Infinite Sea · Day 1 voices (19 Dec 2026): one ElevenLabs MP3 with the 9 lines of Adam in episode order -> 9 takes. (From the Day 19 script:) 2 ElevenLabs MP3 files (one per speaker, all of that speaker's lines in episode order) -> 11 takes; take 11 is the Day 15 take 10, copied (REUSE in takes_sea1.json).
Each file is matched to its speaker (H the hero / Zero, S the stranger) by a free decode compared with the four scripts,
force-aligned with pocketsphinx on its whole script, and cut between its lines. Each take is then trimmed, sped up 5 %, set to 48 kHz mono
and brought to a mean of -20 dB, like Day 12, into episodes/dungeon19/voice/take-NN.wav.
python3 -I tools/dungeon19/prep15.py <folder with the 4 mp3>"""
import difflib, json, os, re, subprocess, sys
from pocketsphinx import Decoder, get_model_path

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'episodes', 'sea1', 'voice'); os.makedirs(OUT, exist_ok=True)
TK = json.load(open(os.path.join(HERE, 'takes_sea1.json'))); TXT = {int(k): v for k, v in TK['TXT'].items()}; SRC = {int(k): tuple(v) for k, v in TK['SRC'].items()}
LINES = {}                                                                                       # speaker -> [take numbers in file order]
for k, (sp, i) in sorted(SRC.items(), key=lambda x: (x[1][0], x[1][1])): LINES.setdefault(sp, []).append(k)
FULL = {sp: ' '.join(TXT[k] for k in ks) for sp, ks in LINES.items()}
src = open(os.path.join(HERE, 'align_sea1.py')).read(); ns = {}; exec(src[src.index('ADD = {'):src.index('}\n', src.index('ADD = {')) + 2], ns); ADD = ns['ADD']
mp = get_model_path()
def dec(**kw):
    d = Decoder(hmm=os.path.join(mp, 'en-us/en-us'), dict=os.path.join(mp, 'en-us/cmudict-en-us.dict'), loglevel='FATAL', **kw)
    for w, p in ADD.items():
        if d.lookup_word(w) is None: d.add_word(w, p)
    return d
def pcm(f): return subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', 'apad=pad_dur=0.8', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout   # padded: a word right at the end of a file was lost
folder = sys.argv[1]; files = sorted(f for f in os.listdir(folder) if f.lower().endswith(('.mp3', '.wav', '.m4a')))
free = dec(lm=os.path.join(mp, 'en-us/en-us.lm.bin')); match = {}
for f in files:
    x = pcm(os.path.join(folder, f)); free.start_utt(); free.process_raw(x, full_utt=True); free.end_utt(); hyp = free.hyp().hypstr if free.hyp() else ''
    sc = {sp: difflib.SequenceMatcher(None, FULL[sp].split(), hyp.split()).ratio() for sp in FULL}; best = max(sc, key=sc.get)
    print(f'{f}: {len(x) / 32000:5.1f} s -> {best}  ' + ' '.join(f'{k}={v:.2f}' for k, v in sc.items()))
    match.setdefault(best, []).append(f)
for sp in FULL: assert len(match.get(sp, [])) == 1, ('need exactly one file for', sp, match.get(sp))
TRIM = 'silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03'
for sp, (f,) in match.items():
    x = pcm(os.path.join(folder, f)); d = dec(); d.set_align_text(FULL[sp]); d.start_utt(); d.process_raw(x, full_utt=True); d.end_utt()
    ws = [(re.sub(r'\(\d+\)', '', s.word), s.start_frame / 100, (s.end_frame + 1) / 100) for s in d.seg() if s.word not in ('<s>', '</s>', '<sil>', '(NULL)') and not s.word.startswith('[')]
    if len(ws) == len(FULL[sp].split()) - 1: ws.append((FULL[sp].split()[-1], ws[-1][2], len(x) / 32000 - 0.8)); print('last word', ws[-1], 'not found by the aligner (whispered): it runs to the end of the file')
    assert len(ws) == len(FULL[sp].split()), (sp, len(ws), len(FULL[sp].split()))
    i = 0; spans = []
    for k in LINES[sp]: n = len(TXT[k].split()); spans.append((k, ws[i][1], ws[i + n - 1][2])); i += n
    dur = len(x) / 32000
    for j, (k, a, b) in enumerate(spans):                                                      # cut halfway between this line and its neighbours
        a0 = 0 if j == 0 else (spans[j - 1][2] + a) / 2; b0 = dur if j == len(spans) - 1 else (b + spans[j + 1][1]) / 2
        dst = os.path.join(OUT, f'take-{k:02d}.wav'); tmp = dst + '.tmp.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a0:.3f}', '-to', f'{b0:.3f}', '-i', os.path.join(folder, f), '-af', f'{TRIM},areverse,{TRIM},areverse,atempo=1.05', '-ar', '48000', '-ac', '1', tmp], check=True)
        vd = subprocess.run(['ffmpeg', '-v', 'info', '-i', tmp, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
        mean = float(re.search(r'mean_volume: (-?[\d.]+)', vd).group(1)); peak = float(re.search(r'max_volume: (-?[\d.]+)', vd).group(1)); gain = min(-20.0 - mean, -1.0 - peak)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'volume={gain:.2f}dB', '-ar', '48000', '-ac', '1', dst], check=True); os.remove(tmp)
        print(f'take {k:2d} {sp}  {a0:6.2f}-{b0:6.2f}  {gain:+5.1f} dB  {TXT[k][:50]}')

import shutil
for k, rel in TK.get('REUSE', {}).items(): shutil.copy(os.path.join(ROOT, 'episodes', rel), os.path.join(OUT, f'take-{int(k):02d}.wav')); print('take', k, 'copied from', rel)
