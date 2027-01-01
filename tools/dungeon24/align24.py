"""Day 24 word times (pocketsphinx forced alignment). python3 -I tools/dungeon24/align24.py episodes/dungeon24/voice -> words.json."""
import json, os, re, subprocess, sys
from pocketsphinx import Decoder, get_model_path
TXT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'takes24.json')))['TXT']
TXT = {int(k): v for k, v in TXT.items()}
ADD = {'jacopo': 'Y AA K OW P OW', 'evolves': 'IH V AA L V Z', 'slimes': 'S L AY M Z', 'minotaur': 'M IH N AH T AO R', 'hydra': 'HH AY D R AH', 'rewrote': 'R IY R OW T', 'nik': 'N IH K', 'razini': 'R AH Z IY N IY', 'minuses': 'M AY N AH S IH Z', 'batfreak': 'B AE T F R IY K', 'jerv': 'JH ER V', 'juggler': 'JH AH G L ER', 'incubator': 'IH N K Y AH B EY T ER', 'luutje': 'L UW T Y AH', 'darkazanli': 'D AA R K AH Z AE N L IY', 'jadd': 'JH AE D', 'tiarnan': 'T IH R N AH N', 'albert': 'AE L B ER T', 'scrying': 'S K R AY IH NG', 'golem': 'G OW L AH M', 'piet': 'P IY T', 'tiktok': 'T IH K T AA K', 'instagram': 'IH N S T AH G R AE M', 'necromancer': 'N EH K R AH M AE N S ER', 'dwarves': 'D W AO R V Z', 'armory': 'AA R M ER IY', 'dungeon': 'D AH N JH AH N', 'millionaire': 'M IH L Y AH N EH R', 'dealership': 'D IY L ER SH IH P', 'xad': 'Z AE D', 'cafe': 'K AH F EY', 'brochure': 'B R OW SH UH R', 'andri': 'AA N D R IY', 'jacopo': 'Y AA K OW P OW', 'tiktok': 'T IH K T AA K', 'preston': 'P R EH S T AH N', 'aj': 'EY JH EY', 'nobody\'s': 'N OW B AA D IY Z'}
vd = sys.argv[1]; out = {}
mp = get_model_path()
for k, txt in TXT.items():
    if not os.path.exists(os.path.join(vd, f'take-{k:02d}.wav')): print('no take', k); continue
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(vd, f'take-{k:02d}.wav'), '-af', 'apad=pad_dur=0.5', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    d = Decoder(hmm=os.path.join(mp, 'en-us/en-us'), dict=os.path.join(mp, 'en-us/cmudict-en-us.dict'), loglevel='FATAL')
    for w, p in ADD.items():
        if d.lookup_word(w) is None: d.add_word(w, p)
    words = txt.split(); ws = None
    for drop in range(0, 5):                                                     # a whispered end can defeat the aligner: align the start, spread the rest to the end of the take
        d = Decoder(hmm=os.path.join(mp, 'en-us/en-us'), dict=os.path.join(mp, 'en-us/cmudict-en-us.dict'), loglevel='FATAL')
        for w, p in ADD.items():
            if d.lookup_word(w) is None: d.add_word(w, p)
        d.set_align_text(' '.join(words[:len(words) - drop])); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
        sg = d.seg()
        if sg is None: continue
        ws = [(s_.word, s_.start_frame / 100, (s_.end_frame + 1) / 100) for s_ in sg if s_.word not in ('<s>', '</s>', '<sil>', '(NULL)') and not s_.word.startswith('[')]
        if len(ws) != len(words) - drop: ws = None; continue
        if drop:
            end = len(pcm) / 32000 - 0.55; t0 = ws[-1][2] + 0.25; step = (end - t0) / drop
            for n_, w in enumerate(words[len(words) - drop:]): ws.append((w, round(t0 + n_ * step, 2), round(t0 + (n_ + 1) * step - 0.03, 2)))
            print('take', k, f'the last {drop} words spread to the end of the take (whispered)')
        break
    ws = [(re.sub(r'\(\d+\)', '', w), a, b) for w, a, b in ws]
    if len(ws) == len(txt.split()) - 1: ws.append((txt.split()[-1], ws[-1][2], round(len(pcm) / 32000 - 0.5 - 0.05, 2))); print('take', k, 'last word to the end of the take (whispered)')
    assert len(ws) == len(txt.split()), (k, len(ws), len(txt.split()), ws)
    out[k] = ws; print(k, ' '.join(f'{i}{w}:{a:.2f}' for i, (w, a, b) in enumerate(ws)))
json.dump(out, open(os.path.join(vd, 'words.json'), 'w'))
