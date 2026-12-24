"""Day 13 word times (pocketsphinx forced alignment). python3 -I tools/dungeon13/align13.py episodes/dungeon13/voice -> words.json."""
import json, os, re, subprocess, sys
from pocketsphinx import Decoder, get_model_path
TXT = {
 "1": "if it's not you show me your phone",
 "2": "aj on tiktok let her not find out easy",
 "3": "a woman came in asking who owns the cafe she'll be back at three she says she knows something",
 "4": "not easy",
 "5": "and will on instagram forty likes name him one tonight",
 "6": "zero new followers yesterday zero dollars zero my favorite number",
 "7": "she wants the owner at three fine the owner will be there",
 "8": "two million people laughing at me he wants to hide fine i'll wait",
 "9": "delivery for the cafe",
 "10": "we didn't order anything",
 "11": "i did",
 "12": "last night your phone lit up zero holdings i saw it",
 "13": "it's the delivery app they text everyone",
 "14": "then show me",
 "15": "if it's you i'll say it i was wrong about you",
 "16": "for one second i wanted her to know",
 "17": "then it's good it's not me",
 "18": "it's him i don't meet people who threaten my staff her coffee is on me",
 "19": "keep the coffee",
 "20": "rule one of being nobody be in the room when the owner doesn't show up",
 "21": "that night my dragon got his name",
 "22": "your name is one",
 "23": "zero and one like it was written somewhere",
 "24": "walked in at two fifty nine email at three nobody's that lucky",
 "25": "follow the delivery boy",
 "26": "preston knows something what do i do the most liked idea wins"
}
TXT = {int(k): v for k, v in TXT.items()}
ADD = {'tiktok': 'T IH K T AA K', 'instagram': 'IH N S T AH G R AE M', 'necromancer': 'N EH K R AH M AE N S ER', 'dwarves': 'D W AO R V Z', 'armory': 'AA R M ER IY', 'dungeon': 'D AH N JH AH N', 'millionaire': 'M IH L Y AH N EH R', 'dealership': 'D IY L ER SH IH P', 'xad': 'Z AE D', 'cafe': 'K AH F EY', 'brochure': 'B R OW SH UH R', 'andri': 'AA N D R IY', 'jacopo': 'Y AA K OW P OW', 'tiktok': 'T IH K T AA K', 'preston': 'P R EH S T AH N', 'aj': 'EY JH EY', 'nobody\'s': 'N OW B AA D IY Z'}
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
