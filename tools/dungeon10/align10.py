"""Day 10 word times (pocketsphinx forced alignment). python3 -I tools/dungeon10/align10.py episodes/dungeon10/voice -> words.json. Take 10 is optional (it was not in the first batch)."""
import json, os, re, subprocess, sys
from pocketsphinx import Decoder, get_model_path
TXT = {
 1: "i'm a millionaire my family still thinks i'm a loser and you voted to keep it that way",
 2: "blank on instagram fifty eight likes stay hidden thomas on tiktok same answer blank also wanted a forge with dwarves as the smiths",
 3: "so last night i didn't say a word i rode home and logged in",
 4: "my necromancer led me through a wall i'd never noticed behind it every bone my dungeon ever lost",
 5: "the hunter from the pit the ashes from the urn so that's who's been emptying it",
 6: "and the two dwarves from night five he said one word get up",
 7: "green fire two hammers right next to the armory they built the forge",
 8: "their first strike shook the walls and what came out of the fire nobody ordered a key with a red crystal",
 9: "i logged out one million dollars on my screen i smiled haven't done that in a long time",
 10: "morning university jacket same old scooter",
 11: "the car dealership the real estate agency the mall i could buy all of it i didn't even slow down",
 12: "in class i'm still the broke guy perfect",
 13: "every new follower puts a hundred dollars in my account every hundred shares a new skeleton joins my patrol",
 14: "so what do i buy a house a car something crazy tell me how to spend it without getting caught the most liked idea wins",
 15: "and my dwarves what do they forge next your call",
}
ADD = {'tiktok': 'T IH K T AA K', 'instagram': 'IH N S T AH G R AE M', 'necromancer': 'N EH K R AH M AE N S ER', 'dwarves': 'D W AO R V Z', 'armory': 'AA R M ER IY', 'dungeon': 'D AH N JH AH N', 'millionaire': 'M IH L Y AH N EH R', 'dealership': 'D IY L ER SH IH P'}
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
