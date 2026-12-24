"""Day 17 word times (pocketsphinx forced alignment). python3 -I tools/dungeon17/align17.py episodes/dungeon17/voice -> words.json."""
import json, os, re, subprocess, sys
from pocketsphinx import Decoder, get_model_path
TXT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'takes17.json')))['TXT']
TXT = {int(k): v for k, v in TXT.items()}
ADD = {'albert': 'AE L B ER T', 'scrying': 'S K R AY IH NG', 'golem': 'G OW L AH M', 'piet': 'P IY T', 'tiktok': 'T IH K T AA K', 'instagram': 'IH N S T AH G R AE M', 'necromancer': 'N EH K R AH M AE N S ER', 'dwarves': 'D W AO R V Z', 'armory': 'AA R M ER IY', 'dungeon': 'D AH N JH AH N', 'millionaire': 'M IH L Y AH N EH R', 'dealership': 'D IY L ER SH IH P', 'xad': 'Z AE D', 'cafe': 'K AH F EY', 'brochure': 'B R OW SH UH R', 'andri': 'AA N D R IY', 'jacopo': 'Y AA K OW P OW', 'tiktok': 'T IH K T AA K', 'preston': 'P R EH S T AH N', 'aj': 'EY JH EY', 'nobody\'s': 'N OW B AA D IY Z'}
vd = sys.argv[1]; out = {}
mp = get_model_path()
for k, txt in TXT.items():
    if not os.path.exists(os.path.join(vd, f'take-{k:02d}.wav')): print('no take', k); continue
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(vd, f'take-{k:02d}.wav'), '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    d = Decoder(hmm=os.path.join(mp, 'en-us/en-us'), dict=os.path.join(mp, 'en-us/cmudict-en-us.dict'), loglevel='FATAL')
    for w, p in ADD.items():
        if d.lookup_word(w) is None: d.add_word(w, p)
    d.set_align_text(txt); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
    ws = [(s.word, s.start_frame / 100, (s.end_frame + 1) / 100) for s in d.seg() if s.word not in ('<s>', '</s>', '<sil>', '(NULL)') and not s.word.startswith('[')]
    ws = [(re.sub(r'\(\d+\)', '', w), a, b) for w, a, b in ws]
    assert len(ws) == len(txt.split()), (k, len(ws), len(txt.split()), ws)
    out[k] = ws; print(k, ' '.join(f'{i}{w}:{a:.2f}' for i, (w, a, b) in enumerate(ws)))
json.dump(out, open(os.path.join(vd, 'words.json'), 'w'))
