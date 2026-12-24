"""Day 12 word times (pocketsphinx forced alignment). python3 -I tools/dungeon12/align12.py episodes/dungeon12/voice -> words.json."""
import json, os, re, subprocess, sys
from pocketsphinx import Decoder, get_model_path
TXT = {
 "1": "oops delivery boys don't drink here",
 "2": "babe stop he'll cry",
 "3": "funny thing is he's standing in my cafe",
 "4": "this morning you gave me two orders andri on tiktok a chandelier made of cups and a brand new coffee station",
 "5": "and jacopo on instagram eighteen likes second day in a row hatch the egg and make zero king of the spirits",
 "6": "nine of you followed me nine hundred dollars let's spend it well",
 "7": "close the cafe today hang a chandelier made of cups install a new coffee station reopen tonight",
 "8": "and one rule treat every customer like he's the owner",
 "9": "who is this guy",
 "10": "seriously who let you in",
 "11": "the owner",
 "12": "the owner i know the owner one call and you're out",
 "13": "is there a problem",
 "14": "tell your boss preston says hi",
 "15": "the owner has never heard of you sir and you just broke his only rule please leave",
 "16": "do you know who i am",
 "17": "no neither does the owner",
 "18": "nice chandelier",
 "19": "that night i logged in and the egg was already cracking",
 "20": "the dragon king born again in my dungeon",
 "21": "then every hero who ever died down here came back for him",
 "22": "kneel",
 "23": "she's looking for me",
 "24": "name my dragon the most liked name wins and her should she find out"
}
TXT = {int(k): v for k, v in TXT.items()}
ADD = {'tiktok': 'T IH K T AA K', 'instagram': 'IH N S T AH G R AE M', 'necromancer': 'N EH K R AH M AE N S ER', 'dwarves': 'D W AO R V Z', 'armory': 'AA R M ER IY', 'dungeon': 'D AH N JH AH N', 'millionaire': 'M IH L Y AH N EH R', 'dealership': 'D IY L ER SH IH P', 'xad': 'Z AE D', 'cafe': 'K AH F EY', 'brochure': 'B R OW SH UH R', 'andri': 'AA N D R IY', 'jacopo': 'Y AA K OW P OW', 'tiktok': 'T IH K T AA K', 'preston': 'P R EH S T AH N'}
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
