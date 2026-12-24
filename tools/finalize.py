"""Infinite Wood · final assembly and quality control (rebuilt 2 Nov 2026).

python3 -I tools/finalize.py out/day5/video.mp4 out/day5/mix.wav out/day5/infinite-wood-day5.mp4

1. darkens with a curve if mean brightness > 65 (episodes sit around 50-60/255)
2. H.264 high 4.2, CRF 21, maxrate 7M, +faststart · AAC 256k
3. two-pass loudnorm to -14 LUFS / -1 dBTP, re-measures, re-limits audio alone if the AAC peak goes over
4. checks: black frames, frozen frames, mean brightness; prints a report
"""
import os, json, re, subprocess, sys


def run(*a):
    return subprocess.run(a, capture_output=True, text=True)


def yavg(path):
    r = run('ffmpeg', '-v', 'info', '-i', path, '-vf', 'fps=2,scale=270:480,signalstats,metadata=print:key=lavfi.signalstats.YAVG', '-f', 'null', '-')
    v = [float(x) for x in re.findall(r'YAVG=([\d.]+)', r.stderr)]
    return sum(v) / max(1, len(v))


def main(video, wav, out):
    y = yavg(video); vf = []
    if y > float(os.environ.get('IW_YMAX', '60')):
        vf = ['-vf', "lutyuv=y='16+219*pow(clip((val-16)/219\\,0\\,1)\\," + os.environ.get('IW_GAMMA', '1.4') + ")'"]
    m = run('ffmpeg', '-v', 'info', '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-').stderr
    j = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
          f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    r = run('ffmpeg', '-v', 'error', '-y', '-i', video, '-i', wav, *vf, '-af', ln, '-map', '0:v', '-map', '1:a',
            '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-maxrate', '7M', '-bufsize', '14M', '-profile:v', 'high', '-level', '4.2',
            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', '-shortest', out)
    if r.returncode:
        sys.exit(r.stderr)

    def loud(p):
        e = run('ffmpeg', '-v', 'info', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-').stderr
        I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]); return I, P
    I, P = loud(out)
    if P > -1.0:
        tmp = out.replace('.mp4', '.tmp.mp4')
        run('ffmpeg', '-v', 'error', '-y', '-i', out, '-c:v', 'copy', '-af', 'volume=-1.2dB,alimiter=limit=0.79:attack=1:release=60', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', tmp)
        subprocess.run(['mv', tmp, out]); I, P = loud(out)
    bl = run('ffmpeg', '-v', 'info', '-i', out, '-vf', 'blackdetect=d=0.05:pix_th=0.06', '-an', '-f', 'null', '-').stderr.count('black_start')
    fr = run('ffmpeg', '-v', 'info', '-i', out, '-vf', 'freezedetect=n=0.0008:d=0.5', '-an', '-f', 'null', '-').stderr.count('freeze_start')
    d = float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out).stdout)
    print(f'{out}\n  duration {d:.2f} s · loudness {I:.1f} LUFS (target -15.5..-14) · true peak {P:.1f} dBFS'
          f'\n  mean brightness {yavg(out):.0f}/255 (target 50-60, recap 65-78) · black segments {bl} · frozen segments {fr}')


if __name__ == '__main__':
    main(*sys.argv[1:])
