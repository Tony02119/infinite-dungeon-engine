"""Day 19 voices with Kokoro (free, local; the ElevenLabs account had 29 credits left on 22 Dec 2026). All 9 takes, the hero included,
so that the episode keeps one voice. Hero / Zero: am_fenrir; the wizard (take 7): bm_george.
Each take is built from pieces joined by fixed silences, trimmed, set to 48 kHz mono and brought to a mean of -20 dB (peak <= -1 dB),
like the ElevenLabs takes, into episodes/dungeon19/voice/take-NN.wav.
pip install kokoro-onnx soundfile; model files kokoro-v1.0.onnx and voices-v1.0.bin from
https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
python3 -I tools/dungeon19/kokoro19.py /path/to/model/folder"""
import os, re, subprocess, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'episodes', 'dungeon19', 'voice'); os.makedirs(OUT, exist_ok=True)
MD = sys.argv[1]
K = Kokoro(os.path.join(MD, 'kokoro-v1.0.onnx'), os.path.join(MD, 'voices-v1.0.bin'))
H, W = ('am_fenrir', 1.1), ('bm_george', 0.95)
# take: (voice, [(text, silence after in s), ...]); names spelled for the phonemizer (luutje -> Lootcha)
TAKES = {
    1: (H, [("The worm wouldn't touch him...", 0.18), ("so I sent a ghost.", 0)]),
    2: (H, [("Lootcha on TikTok wanted a ghost that scares everyone away.", 0.3), ("It worked.", 0)]),
    3: (H, [("He ran...", 0.15), ("and dropped the red key.", 0)]),
    4: (H, [("And Jad Darkazanli asked:", 0.12), ("can I be a wizard, with a mythical creature in my own room?", 0.35), ("Granted.", 0)]),
    5: (H, [("New here? I'm Zero.", 0.25), ("Every like and every follow makes me stronger.", 0.25), ("The top comment builds my dungeon.", 0)]),
    6: (H, [("Two hundred eighty-nine likes!", 0.3), ("I'm at seven hundred fifty-six X P!", 0)]),
    7: (W, [("Careful.", 0.25), ("That key is older than your dungeon.", 0)]),
    8: (H, [("Then what does it open?", 0.35), ("You tell me.", 0)]),
    9: (H, [("New here? Follow.", 0.2), ("Tomorrow, you decide.", 0)]),
}
TRIM = 'silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03'
for k, ((voice, speed), parts) in TAKES.items():
    chunks = []
    for text, gap in parts:
        a, sr = K.create(text, voice=voice, speed=speed, lang='en-us' if voice.startswith('a') else 'en-gb')
        chunks += [a, np.zeros(int(sr * gap), dtype=a.dtype)]
    raw = os.path.join(OUT, f'k-{k:02d}.wav'); sf.write(raw, np.concatenate(chunks), sr)
    dst = os.path.join(OUT, f'take-{k:02d}.wav'); tmp = dst + '.tmp.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f'{TRIM},areverse,{TRIM},areverse', '-ar', '48000', '-ac', '1', tmp], check=True)
    vd = subprocess.run(['ffmpeg', '-v', 'info', '-i', tmp, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
    mean = float(re.search(r'mean_volume: (-?[\d.]+)', vd).group(1)); peak = float(re.search(r'max_volume: (-?[\d.]+)', vd).group(1)); gain = min(-20.0 - mean, -1.0 - peak)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'volume={gain:.2f}dB', '-ar', '48000', '-ac', '1', dst], check=True); os.remove(tmp); os.remove(raw)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst], capture_output=True, text=True).stdout)
    print(f'take {k} {voice:9s} {d:5.2f} s  {gain:+5.1f} dB  ' + ' '.join(t for t, _ in parts))
