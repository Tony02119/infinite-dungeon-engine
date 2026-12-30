"""Day 23 voice with Kokoro (free, local): the ElevenLabs account had 44 credits left on 30 Dec 2026. All 20 takes in one voice (am_fenrir, like Day 19).
When the credits are back: one ElevenLabs file of Adam with the 20 lines, then prep23.py <folder> and align23.py (same takes23.json), and everything re-times itself.
python3 -I tools/dungeon23/kokoro23.py /home/claude/kokoro"""
import os, re, subprocess, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'episodes', 'dungeon23', 'voice'); os.makedirs(OUT, exist_ok=True)
MD = sys.argv[1]; K = Kokoro(os.path.join(MD, 'kokoro-v1.0.onnx'), os.path.join(MD, 'voices-v1.0.bin'))
V, SP = (sys.argv[2] if len(sys.argv) > 2 else 'am_fenrir'), float(sys.argv[3]) if len(sys.argv) > 3 else 1.1
TAKES = {
    1: [("At midnight...", 0.22), ("the Legendary Hero's sword touched my Heart.", 0)],
    2: [("Eight minutes earlier...", 0.2), ("he cut my barrier in half.", 0)],
    3: [("But Jerv on Instagram changed my rules:", 0.25), ("every share since day one counts again...", 0.12), ("times two.", 0.3), ("And fifty shares...", 0.1), ("is one dark knight.", 0)],
    4: [("That's thirty dark knights!", 0)],
    5: [("He cut through all thirty...", 0.2), ("in one move.", 0)],
    6: [("Then he walked.", 0)], 7: [("Past my guards.", 0)], 8: [("My pit.", 0)], 9: [("My skeletons.", 0)], 10: [("My arrows.", 0)], 11: [("My Minotaur.", 0)], 12: [("My hydra.", 0)],
    13: [("He never even ran.", 0)],
    14: [("He hunts dragons.", 0.3), ("And Minus...", 0.14), ("is half dragon.", 0)],
    15: [("Jerv picked the chapter: Reality.", 0.25), ("The strongest of them all.", 0.32), ("But every chapter needs a key...", 0.2), ("and I only had one.", 0)],
    16: [("So Minus rewrote one line.", 0)],
    17: [("Eleven fifty-two.", 0.18), ("Again.", 0.4), ("He's outside.", 0.25), ("My knights are back.", 0.25), ("My Heart is beating.", 0)],
    18: [("It cost me my only key.", 0.45), ("And Doctor Doom on TikTok wanted chaos...", 0.32), ("Chaos doesn't need a key.", 0)],
    19: [("It's open.", 0.3), ("What does it do?", 0.32), ("You decide.", 0.2), ("The most liked comment wins.", 0)],
    20: [("Seventy-nine likes:", 0.14), ("one thousand two hundred nineteen X P.", 0.38), ("New here? Follow.", 0.2), ("Tomorrow, you decide.", 0)],
}
TRIM = 'silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03'
for k, parts in TAKES.items():
    chunks = []
    for text, gap in parts:
        a, sr = K.create(text, voice=V, speed=SP, lang='en-us'); chunks += [a, np.zeros(int(sr * gap), dtype=a.dtype)]
    raw = os.path.join(OUT, f'k-{k:02d}.wav'); sf.write(raw, np.concatenate(chunks), sr)
    dst = os.path.join(OUT, f'take-{k:02d}.wav'); tmp = dst + '.tmp.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f'{TRIM},areverse,{TRIM},areverse', '-ar', '48000', '-ac', '1', tmp], check=True)
    vd = subprocess.run(['ffmpeg', '-v', 'info', '-i', tmp, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
    mean = float(re.search(r'mean_volume: (-?[\d.]+)', vd).group(1)); peak = float(re.search(r'max_volume: (-?[\d.]+)', vd).group(1)); gain = min(-20.0 - mean, -1.0 - peak)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'volume={gain:.2f}dB', '-ar', '48000', '-ac', '1', dst], check=True); os.remove(tmp); os.remove(raw)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst], capture_output=True, text=True).stdout)
    print(f'take {k:2d} {d:5.2f} s  {gain:+5.1f} dB  ' + ' '.join(t for t, _ in parts))
