"""Day 12 voices: ElevenLabs MP3 -> episodes/dungeon12/voice/take-NN.wav (silence trimmed at both ends, atempo 1.05, 48 kHz mono, each take brought to a mean of -20 dB).
python3 -I tools/dungeon12/prep12.py <mp3 folder> <map.json: {"take": "file.mp3"}>"""
import json, os, re, subprocess, sys
src, mp = sys.argv[1], json.load(open(sys.argv[2]))
out = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'episodes', 'dungeon12', 'voice')
os.makedirs(out, exist_ok=True)
TRIM = 'silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03'
for k, f in sorted(mp.items(), key=lambda x: int(x[0])):
    dst = os.path.join(out, f'take-{int(k):02d}.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(src, f), '-af', f'{TRIM},areverse,{TRIM},areverse,atempo=1.05', '-ar', '48000', '-ac', '1', dst], check=True)
    vd = subprocess.run(['ffmpeg', '-v', 'info', '-i', dst, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr   # every take at the same level (mean -20 dB, peak under -1 dB)
    mean = float(re.search(r'mean_volume: (-?[\d.]+)', vd).group(1)); peak = float(re.search(r'max_volume: (-?[\d.]+)', vd).group(1)); gain = min(-20.0 - mean, -1.0 - peak)
    tmp = dst + '.tmp.wav'; os.replace(dst, tmp); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'volume={gain:.2f}dB', '-ar', '48000', '-ac', '1', dst], check=True); os.remove(tmp)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst], capture_output=True, text=True).stdout)
    print(f'take {int(k):2d}  {d:5.2f} s  {gain:+5.1f} dB  <- {f}')
