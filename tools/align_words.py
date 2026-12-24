"""Word-by-word timing of the voice takes (forced alignment with pocketsphinx; pip install pocketsphinx).
Run it in an episode's voice folder, after tools/tighten.py:  python3 -I ../../../tools/align_words.py
Reads spoken.json ({"1": "the words of take 1, lower case, numbers spelled out", ...}) and tight-NN.wav; writes words.json ({"1": [[word, t0, t1], ...]}, seconds in the tight take).
The montage script puts each caption, cut and effect on the word it belongs to (see tools/make_dungeon1.py: W(take, index))."""
import json, re, subprocess, sys
from pocketsphinx import Decoder
ADD = {'kars': 'K AA R Z', 'forddenbow': 'F AO R D AH N B OW', "ginger's": 'JH IH N JH ER Z', "king's": 'K IH NG Z', 'fireballs': 'F AY ER B AO L Z', 'tiktok': 'T IH K T AA K', 'instagram': 'IH N S T AH G R AE M', 'ligon': 'L IY G AH N', 'slimes': 'S L AY M Z', 'orc': 'AO R K', 'goblin': 'G AA B L IH N', 'cecile': 'S EH S IY L', 'stompie': 'S T AA M P IY', 'honour': 'AA N ER', 'gotta': 'G AA T AH', 'axev': 'AE K S EH V', "moto's": 'M OW T OW Z', "skeletons'": 'S K EH L AH T AH N Z', 'trapdoor': 'T R AE P D AO R', 'xp': 'EH K S P IY', "tiktok's": 'T IH K T AA K S', "zero's": 'Z IH R OW Z', "heart's": 'HH AA R T S', 'gedits': 'G EH D IH T S', 'minotaur': 'M IH N AH T AO R', 'labyrinth': 'L AE B ER IH N TH', 'hobgoblin': 'HH AA B G AA B L IH N', 'shaman': 'SH AA M AH N', 'armory': 'AA R M ER IY', 'mage': 'M EY JH', 'toni': 'T OW N IY', "toni's": 'T OW N IY Z', 'tonijosha': 'T OW N IY JH OW SH AH'}       # words missing from the dictionary: add their phonemes here (ARPAbet)
def align(path, text):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    d = Decoder(samprate=16000, loglevel='FATAL'); words = re.findall(r"[a-z']+", text.lower())
    for w in set(words):
        if d.lookup_word(w) is None:
            if w in ADD: d.add_word(w, ADD[w], True)
            else: raise SystemExit('missing word (add it to ADD): ' + w)
    d.set_align_text(' '.join(words)); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
    return [(s.word, round(s.start_frame / 100, 2), round((s.end_frame + 1) / 100, 2)) for s in d.seg() if not s.word.startswith('<') and s.word != '(NULL)']
if __name__ == '__main__':
    T = json.load(open('spoken.json')); res = {}
    for k, txt in sorted(T.items(), key=lambda kv: int(kv[0])):
        w = align(f'tight-{int(k):02d}.wav', txt); ws = txt.split(); n = len(ws)
        if len(w) < n:                                   # the aligner sometimes swallows the last word(s): split the last span by letters
            miss = ws[len(w) - 1:]; a, b, c = w[-1]; w = w[:-1]; tot = sum(len(x) for x in miss); t = b
            for x in miss: dd = (c - b) * len(x) / tot; w.append((x, round(t, 2), round(t + dd, 2))); t += dd
            print('  (padded', miss, ')')
        assert len(w) == n, (k, len(w), n)
        res[k] = [[a.split('(')[0], b, c] for a, b, c in w]; print(k, ' '.join(f"{a.split('(')[0]}@{b}" for a, b, c in w))
    json.dump(res, open('words.json', 'w'))
