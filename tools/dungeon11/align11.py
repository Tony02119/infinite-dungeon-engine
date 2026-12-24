"""Day 11 word times (pocketsphinx forced alignment). python3 -I tools/dungeon11/align11.py episodes/dungeon11/voice -> words.json."""
import json, os, re, subprocess, sys
from pocketsphinx import Decoder, get_model_path
TXT = {
 1: "yesterday i was the broke guy in class today i own the cafe across the street",
 2: "xad on instagram forty three likes start investing watch your money grow and stay hidden",
 3: "twenty eight of you followed me two thousand eight hundred dollars my first follower money",
 4: "so i walked into the bank private advisor black card champagne i said no to all of it i didn't want to look rich i wanted to get richer",
 5: "most of the million went into the market one click now it works while i sleep",
 6: "then he said it out loud in front of everyone your million",
 7: "the whole bank turned around i've never read a brochure so carefully in my life",
 8: "that afternoon a sign on the cafe across from campus for sale the owner was retiring",
 9: "i bought it through a company my name is nowhere on the papers",
 10: "next morning i ordered a coffee in my own cafe and paid for it",
 11: "the guy from my class laughed can't even afford a large every coffee he buys there now pays me",
 12: "that night i logged in if my money grows out there my gold should too",
 13: "next to the forge my dwarves built a mint every night they strike new coins and the red key it fits nothing down here it opens something else",
 14: "every new follower a hundred dollars every hundred shares a new skeleton",
 15: "i own a cafe now what do i change first the most liked idea wins",
}
ADD = {'tiktok': 'T IH K T AA K', 'instagram': 'IH N S T AH G R AE M', 'necromancer': 'N EH K R AH M AE N S ER', 'dwarves': 'D W AO R V Z', 'armory': 'AA R M ER IY', 'dungeon': 'D AH N JH AH N', 'millionaire': 'M IH L Y AH N EH R', 'dealership': 'D IY L ER SH IH P', 'xad': 'Z AE D', 'cafe': 'K AH F EY', 'brochure': 'B R OW SH UH R'}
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
