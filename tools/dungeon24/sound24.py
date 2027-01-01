"""Infinite Dungeon · Day 12 soundtrack (copy of the Day 11 one: audio.music.style == "groove" uses groove11.py next to this file, a continuous lo-fi groove under the whole episode). Day 9 soundtrack (copy of the Infinite Wood sound.py with webtoon sfx and per-scene ambience, 3 Dec 2026).

python3 -I tools/sound.py episodes/day5/episode.json out/day5/mix.wav [takes_dir]

Three buses at 48 kHz stereo:
  music   original, chords per section (hook, build, battle, sad, silence, end), pad + bass + toms + heartbeat
  ambience night forest: wind, crickets, distant owl
  sfx     synthesized one-shots placed on episode "audio.sfx" times
Voice: episode "audio.voice" = [[file, t0], ...] (ElevenLabs takes, MP3/WAV). Background ducks under the voice.
Prints voice-to-background margin per voice block (target > 8 dB) because the mix is checked by numbers, not by ear.
"""
import json, os, subprocess, sys
import numpy as np
from scipy import signal

SR = 48000
rng = np.random.default_rng(4)


def t_(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.005, r=0.2, sustain=None):
    e = np.ones(n)
    na = max(1, min(n, int(a * SR))); e[:na] = np.linspace(0, 1, na)
    if sustain is None:
        e *= np.exp(-np.arange(n) / SR / max(r, 1e-3))
    else:
        nr = max(1, min(n, int(r * SR))); e[-nr:] *= np.linspace(1, 0, nr)
    return e


def lp(x, f, o=2):
    return signal.sosfilt(signal.butter(o, f, 'low', fs=SR, output='sos'), x)


def hp(x, f, o=2):
    return signal.sosfilt(signal.butter(o, f, 'high', fs=SR, output='sos'), x)


def bp(x, f0, f1, o=2):
    return signal.sosfilt(signal.butter(o, [f0, f1], 'band', fs=SR, output='sos'), x)


def noise(d):
    return rng.standard_normal(int(d * SR))


# ------------------------------------------------------------------ one-shots
KIT = os.environ.get('SFX_KIT', '/home/claude/sfx-kit-sounds')                                # Day 22: the CC0 SFX Kit by Wyzowl (git clone https://github.com/wyzowl/sfx-kit.git), sounds named 'k:<id>'
_KIT = {}
KFALL = {'whoosh': 'whoosh', 'swish': 'whoosh', 'zip': 'whoosh', 'riser': 'riser_s', 'reverse': 'riser_s', 'shimmer': 'sparkle', 'boom': 'boom', 'bass': 'boom', 'cinematic': 'boom', 'impact': 'impact', 'appear': 'pop', 'foley': 'click', 'writing': 'hush', 'transform': 'hush'}
def kit(name):
    """-> (samples at SR, mono, peak 0.5; seconds from the start of the file to its sync point). Falls back to a synth sound if the kit is not there."""
    if name not in _KIT:
        try:
            idx = _KIT.get('#') or {x['id']: x for x in json.load(open(os.path.join(KIT, 'sounds.json')))['sounds']}; _KIT['#'] = idx; it = idx[name]
            x = load_audio(os.path.join(KIT, it['file'])); x = x / max(1e-9, np.abs(x).max()) * 0.5; _KIT[name] = (x, float(it['sync']['at']))
        except Exception as e_:
            fb = next((v for k_, v in KFALL.items() if name.startswith(k_)), 'pop'); print('  SFX Kit sound not found:', name, '->', fb, f'({type(e_).__name__})'); _KIT[name] = (sfx(fb), 0.0)
    return _KIT[name]


def sfx(name):
    if name == 'thud2':                                                    # Day 22: a book shut
        d = 0.25; t = t_(d); return (np.sin(2 * np.pi * 95 * t) * 0.5 + lp(noise(d), 900) * 0.3) * env(len(t), 0.002, 0.06)
    if name == 'roar':                                                     # Day 17: the hydra roars (several throats)
        d = 1.8; t = t_(d); e = env(len(t), 0.08, 0.9, sustain=True); x = np.zeros(len(t))
        for f0, a in [(70, 0.5), (93, 0.4), (118, 0.3)]: x += np.sign(np.sin(2 * np.pi * (f0 + 12 * np.sin(2 * np.pi * 6 * t)) * t)) * a
        return lp(x, 900) * e * 0.5 + bp(noise(d), 300, 2500) * e * 0.35
    if name == 'march':                                                    # many feet walking on stone, far away
        d = 2.4; t = t_(d); x = np.zeros(len(t))
        for j in range(16):
            i0 = int((0.05 + 0.15 * j + 0.04 * rng.random()) * SR); n = int(0.08 * SR); tt = np.arange(n) / SR
            if i0 + n < len(t): x[i0:i0 + n] += lp(rng.standard_normal(n), 700) * np.exp(-tt * 45) * (0.6 + 0.4 * rng.random())
        return x * 0.9
    if name == 'chain':                                                    # Day 16: a chain rattles against the lever
        d = 0.9; t = t_(d); x = np.zeros(len(t))
        for j in range(7):
            i0 = int((0.02 + 0.11 * j + 0.03 * rng.random()) * SR); n = int(0.09 * SR); tt = np.arange(n) / SR
            if i0 + n < len(t): x[i0:i0 + n] += sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * 55) for f in (2300 + 400 * rng.random(), 3900, 5200)) * (0.5 - 0.05 * j)
        return x * 0.8 + bp(noise(d), 3000, 9000) * env(len(t), 0.002, 0.25) * 0.15
    if name == 'lockclick':                                                # a padlock: a hard metal click
        d = 0.4; t = t_(d); x = bp(noise(d), 2000, 8000) * env(len(t), 0.0003, 0.012) * 2.5
        return x + sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 40) for f in (1850, 3100)) * 0.35
    if name == 'orb':                                                      # the scrying orb wakes: a glassy hum that rises and rings
        d = 2.6; t = t_(d); e = env(len(t), 0.25, 1.6, sustain=True)
        x = sum(np.sin(2 * np.pi * f * t + 0.6 * np.sin(2 * np.pi * 5 * t)) * a for f, a in [(523, 0.22), (784, 0.16), (1046, 0.12), (1568, 0.07)]) * e
        return x + bp(noise(d), 4000, 10000) * e * 0.05
    if name == 'heartbeat':                                                # tension: two low beats
        d = 0.9; t = t_(d); x = np.zeros(len(t))
        for t0, a in [(0.0, 1.0), (0.28, 0.7)]:
            m = t >= t0; tt = t[m] - t0; x[m] += np.sin(2 * np.pi * (55 * np.exp(-tt * 10) + 38) * tt) * np.exp(-tt * 14) * a
        return lp(x, 400) * 1.6
    if name == 'splash':                                                   # Day 15: something heavy falls into the acid
        d = 1.6; t = t_(d); x = lp(noise(d), 1800, 2) * env(len(t), 0.002, 0.35) * 1.6 + bp(noise(d), 300, 4000) * env(len(t), 0.01, 0.6) * 0.6
        return x + np.sin(2 * np.pi * 70 * t) * env(len(t), 0.002, 0.25) * 0.6
    if name == 'sizzle':                                                   # the acid eats it
        d = 3.0; t = t_(d); cr = (rng.random(len(t)) > 0.9965).astype(float); x = bp(noise(d), 2500, 9000) * 0.35 + lp(cr, 6000) * 4.0
        return x * env(len(t), 0.05, 1.4, sustain=True)
    if name == 'lever':                                                    # an iron lever thrown
        d = 0.8; t = t_(d); x = bp(noise(d), 800, 5000) * np.clip(1 - t / 0.18, 0, 1) * 0.6
        x += sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) * (t > 0.16) for f, a, k in [(420, 0.5, 9), (980, 0.3, 12), (1730, 0.15, 16)])
        return x + lp(noise(d), 300) * env(len(t), 0.001, 0.08) * (t > 0.16) * 2.0
    if name == 'creak':                                                    # the hinges of the trap door
        d = 0.9; t = t_(d); f = 180 + 120 * t; x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.12 * np.sin(np.pi * np.clip(t / d, 0, 1))
        return bp(x, 300, 3000) * 1.4
    if name == 'portal':                                                   # stepping through the portal
        d = 1.5; t = t_(d); e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5; f = 200 + 900 * t / d
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * e * 0.25 + bp(noise(d), 1500, 7000) * e * 0.25
        return x + sum(np.sin(2 * np.pi * h * t) * e * 0.05 for h in [1320, 1760, 2640])
    if name == 'thud':                                                     # landing on wood
        d = 0.6; t = t_(d); x = np.sin(2 * np.pi * (80 * np.exp(-t * 8) + 50) * t) * env(len(t), 0.001, 0.12) * 1.2
        return x + bp(noise(d), 150, 1200) * env(len(t), 0.0005, 0.04) * 1.2
    if name == 'knock':                                                    # Day 15: a fist on a huge oak door
        d = 0.9; t = t_(d); x = np.sin(2 * np.pi * (95 * np.exp(-t * 6) + 62) * t) * env(len(t), 0.001, 0.16) * 1.1
        x += bp(noise(d), 140, 900) * env(len(t), 0.0005, 0.05) * 1.6 + np.sin(2 * np.pi * 182 * t) * env(len(t), 0.001, 0.09) * 0.5
        return lp(x, 2500) * 1.2
    if name == 'hammer':                                                   # a dwarf's hammer on stone
        d = 0.5; t = t_(d); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in [(1650, 0.35, 18), (2480, 0.25, 22), (3900, 0.15, 30)])
        return (x + bp(noise(d), 600, 3000) * env(len(t), 0.0005, 0.02) * 0.9) * 0.8
    if name == 'rumble':                                                   # stones rising, grinding
        d = 2.6; t = t_(d); x = lp(noise(d), 220, 4) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 3.1 * t))) * 2.2 + bp(noise(d), 300, 1200) * 0.15
        return x * env(len(t), 0.4, 0.7, sustain=True)
    if name == 'clang':                                                    # swords drawn together
        d = 1.4; t = t_(d); sc = bp(noise(d), 2500, 8000) * np.clip(1 - t / 0.35, 0, 1) * 0.5
        ring = sum(np.sin(2 * np.pi * f * t + rng.random() * 6) * np.exp(-t * 3.5) for f in [880, 1320, 2210, 2950]) * 0.16
        return (sc + ring * (t > 0.3)) * env(len(t), 0.01, 99)
    if name == 'slam':                                                     # the doors shut
        d = 2.4; t = t_(d); x = lp(noise(d), 180, 4) * env(len(t), 0.002, 0.5) * 3.2 + np.sin(2 * np.pi * 44 * t) * env(len(t), 0.002, 0.7) * 0.9
        return x + bp(noise(d), 200, 1500) * env(len(t), 0.0005, 0.04) * 1.2
    if name == 'ghost':                                                    # a spirit flies past
        d = 1.2; t = t_(d); e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
        x = bp(noise(d), 500, 3200) * e * 0.35 + np.sin(2 * np.pi * (660 + 220 * np.sin(2 * np.pi * 1.3 * t)) * t) * e * 0.08
        return x
    if name == 'shing':                                                    # Day 20: a sword drawn, ringing
        d = 1.4; t = t_(d); x = bp(noise(d), 3000, 9000) * env(len(t), 0.002, 0.08) * 0.5
        x += sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * dc) for f, a, dc in [(2093, 0.25, 2.0), (3136, 0.15, 2.6), (4186, 0.08, 3.4)])
        return x * 0.8
    if name == 'horn':                                                     # Day 20: a war horn, far away
        d = 2.6; t = t_(d); e = np.clip(t / 0.25, 0, 1) * np.clip((d - t) / 0.8, 0, 1); f = 98 * (1 + 0.01 * np.sin(2 * np.pi * 5 * t))
        x = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in [(1, 0.6), (2, 0.35), (3, 0.2), (4, 0.1)])
        return lp(x, 1400) * e * 0.5
    if name == 'crack':                                                    # Day 20: an eggshell cracks (sharp snaps, then a glassy ring)
        d = 1.6; t = t_(d); x = np.zeros(len(t))
        for j, (t0, a) in enumerate([(0.0, 1.0), (0.07, 0.7), (0.16, 0.85), (0.3, 0.5), (0.42, 0.6)]):
            i0 = int(t0 * SR); n = int(0.035 * SR); tt = np.arange(n) / SR
            if i0 + n < len(t): x[i0:i0 + n] += hp(rng.standard_normal(n), 2500) * np.exp(-tt * 140) * a
        x += sum(b * np.sin(2 * np.pi * f * t) * np.exp(-t * dc) for f, b, dc in [(1568, 0.12, 2.5), (2349, 0.08, 3.2), (3136, 0.05, 4.0)]) * (t > 0.16)
        return x * 0.9
    if name == 'toll':                                                     # the midnight bell, low
        d = 5.0; t = t_(d); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * dcy) for f, a, dcy in [(130.8, 0.7, 0.5), (261.6, 0.3, 0.8), (392.4, 0.18, 1.2), (523.2, 0.1, 1.6), (155.6, 0.12, 0.7)])
        return x * env(len(t), 0.003, 99) * 0.75
    if name == 'impact':
        d = 1.6; t = t_(d); f = 50 * np.exp(-t * 3) + 32
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.002, 0.5) * 1.0 + lp(noise(d), 900) * env(len(t), 0.001, 0.12) * 0.8
        return x
    if name == 'boom':
        d = 2.2; t = t_(d); x = lp(noise(d), 160, 4) * env(len(t), 0.003, 0.7) * 3.0 + np.sin(2 * np.pi * 38 * t) * env(len(t), 0.002, 0.6) * 0.6
        return x
    if name == 'whoosh':
        d = 0.7; t = t_(d); n = noise(d); e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
        return bp(n, 400, 3000) * e * 0.35
    if name == 'pop':
        d = 0.25; t = t_(d); return np.sin(2 * np.pi * (900 - 500 * t / d) * t) * env(len(t), 0.002, 0.05) * 0.5
    if name == 'tick':
        d = 0.08; t = t_(d); return (np.sin(2 * np.pi * 2400 * t) * env(len(t), 0.0005, 0.01)) * 0.6
    if name == 'bell':
        d = 4.0; t = t_(d); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * dcy) for f, a, dcy in [(392, 0.6, 0.9), (784, 0.25, 1.5), (1176, 0.12, 2.2), (523.3, 0.15, 1.2)])
        return x * env(len(t), 0.002, 99) * 0.6
    if name == 'zap':
        d = 0.45; t = t_(d); f = 1800 * np.exp(-t * 7) + 300
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25 + bp(noise(d), 2000, 7000) * 0.3
        return lp(x, 6000) * env(len(t), 0.002, 0.12)
    if name == 'clash':
        d = 1.2; t = t_(d); x = sum(np.sin(2 * np.pi * f * t + rng.random() * 6) for f in [1730, 2410, 3170, 4020]) * 0.18
        return (x + hp(noise(d), 3000) * 0.4) * env(len(t), 0.001, 0.18)
    if name in ('growl', 'growl_low'):
        d = 1.8; t = t_(d); base = 70 if name == 'growl' else 42
        f = base * (1 + 0.08 * np.sin(2 * np.pi * 7 * t)); saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
        x = lp(saw * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 11 * t))), 700) + lp(noise(d), 300) * 0.3
        return x * env(len(t), 0.15, 0.6, sustain=True) * 0.7
    if name == 'march':
        d = 2.4; x = np.zeros(int(d * SR))
        for k in range(10):
            s0 = int(k * 0.24 * SR); n = int(0.12 * SR); x[s0:s0 + n] += lp(noise(0.12), 500) * env(n, 0.002, 0.03) * 0.8
        return x
    if name == 'hush':
        d = 2.0; t = t_(d); return lp(noise(d), 300) * env(len(t), 0.4, 1.2, sustain=True) * 0.25
    if name == 'cut':
        return np.zeros(10)
    if name == 'ding':
        d = 1.6; t = t_(d); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in [(1318.5, 0.5, 3), (2637, 0.15, 5), (1975.5, 0.35, 3.5)])
        x[int(0.12 * SR):] += (np.sin(2 * np.pi * 1975.5 * t[:len(t) - int(0.12 * SR)]) * np.exp(-t[:len(t) - int(0.12 * SR)] * 3) * 0.45)
        return x * env(len(t), 0.002, 99) * 0.7
    if name == 'notif':
        d = 0.6; x = np.zeros(int(d * SR))
        for k, f in enumerate((880, 1320)):
            tt = t_(0.14); s0 = int(k * 0.16 * SR); x[s0:s0 + len(tt)] += np.sign(np.sin(2 * np.pi * f * tt)) * env(len(tt), 0.002, 0.08) * 0.18
        return lp(x, 5000)
    if name == 'click':
        d = 0.06; t = t_(d); return (hp(noise(d), 2000) * 0.5 + np.sin(2 * np.pi * 1800 * t) * 0.4) * env(len(t), 0.0005, 0.012)
    if name == 'glitch':
        d = 0.5; x = np.zeros(int(d * SR))
        for k in range(9):
            s0 = int(rng.random() * (d - 0.06) * SR); n = int((0.01 + 0.04 * rng.random()) * SR); tt = np.arange(n) / SR
            x[s0:s0 + n] += (np.sign(np.sin(2 * np.pi * (200 + 2000 * rng.random()) * tt)) * 0.3 + rng.standard_normal(n) * 0.3)
        return lp(x, 8000) * 0.8
    if name == 'coins':
        d = 1.4; x = np.zeros(int(d * SR))
        for k in range(26):
            s0 = int((rng.random() ** 1.6) * (d - 0.2) * SR); tt = t_(0.12); f = 3000 + 3500 * rng.random()
            x[s0:s0 + len(tt)] += (np.sin(2 * np.pi * f * tt) + 0.6 * np.sin(2 * np.pi * f * 1.47 * tt)) * env(len(tt), 0.0005, 0.03) * (0.12 + 0.12 * rng.random())
        return x
    if name == 'rewind':
        d = 0.95; t = t_(d); f = 300 + 2600 * (t / d) ** 2
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15 + bp(noise(d), 1500, 6000) * 0.25 * (0.6 + 0.4 * np.sin(2 * np.pi * 24 * t))
        return x * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.5
    if name in ('riser', 'riser_s'):
        d = 2.6 if name == 'riser' else 0.6; t = t_(d); u = t / d
        x = bp(noise(d), 600, 7000) * u ** 2 * 0.35 + np.sin(2 * np.pi * np.cumsum(200 + 900 * u ** 2) / SR) * u ** 2 * 0.12
        return x
    if name == 'sparkle':
        d = 1.2; x = np.zeros(int(d * SR))
        for k, f in enumerate((2093, 2637, 3136, 4186)):
            tt = t_(0.9); s0 = int(k * 0.06 * SR); x[s0:s0 + len(tt)] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 5) * 0.12
        return x
    if name == 'powerdown':
        d = 0.9; t = t_(d); f = 900 * np.exp(-t * 4) + 40
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35 + lp(noise(d), 600) * 0.15) * env(len(t), 0.005, 0.5)
    raise ValueError(name)


# ------------------------------------------------------------------ music
NOTE = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}
PROG = {   # chord roots (semitones from key) and minor/major per section
    'hook': [(0, 'm'), (0, 'm')], 'build': [(0, 'm'), (8, 'M'), (3, 'M'), (10, 'M')], 'battle': [(0, 'm'), (10, 'M'), (8, 'M'), (7, 'M')],
    'sad': [(8, 'M'), (3, 'M'), (10, 'M'), (0, 'm')], 'silence': [(0, 'm')], 'end': [(0, 'm'), (8, 'M'), (10, 'M'), (7, 'M')],
}
LEVEL = {'hook': 0.7, 'build': 0.55, 'battle': 0.9, 'sad': 0.45, 'silence': 0.06, 'end': 0.75}


def music(spec, dur):
    bpm, key = spec.get('bpm', 84), NOTE[spec.get('key', 'D')]
    beat, bar = 60 / bpm, 4 * 60 / bpm
    out = np.zeros((int(dur * SR) + SR, 2))
    secs = spec['sections'] + [[dur, None]]
    for (s0, name), (s1, _) in zip(secs, secs[1:]):
        if name is None:
            continue
        prog, lvl = PROG[name], LEVEL[name]
        nb = int(np.ceil((s1 - s0) / bar))
        for b in range(nb):
            tb = s0 + b * bar
            if tb >= s1:
                break
            root, q = prog[b % len(prog)]
            f0 = 110 * 2 ** ((key + root - 9) / 12)
            third = 3 if q == 'm' else 4
            L = min(bar, s1 - tb); t = t_(L); n = len(t)
            pad = sum(np.sin(2 * np.pi * f0 * 2 * 2 ** (iv / 12) * t * (1 + dt)) for iv in (0, third, 7, 12) for dt in (-0.002, 0.002)) / 8
            pad = lp(pad, 1800) * env(n, 0.25, min(0.4, L / 3), sustain=True)
            bass = np.sin(2 * np.pi * f0 / 2 * t) * env(n, 0.01, min(0.3, L / 3), sustain=True) * 0.55
            seg = pad * 0.5 + bass
            if name in ('battle', 'build', 'end', 'hook'):           # toms on the beat, denser in battle
                per = beat / (2 if name == 'battle' else 1)
                for k in range(int(L / per)):
                    s = int(k * per * SR); m = int(0.25 * SR); tt = t_(0.25)
                    tom = np.sin(2 * np.pi * (95 * np.exp(-tt * 9) + 55) * tt) * env(m, 0.002, 0.12) * (0.8 if k % 4 == 0 else 0.45)
                    seg[s:s + m] += tom[:len(seg[s:s + m])]
            if name == 'sad' or name == 'silence':                   # heartbeat under the quiet
                for k in range(int(L / 0.9)):
                    for off, a in ((0, 0.5), (0.18, 0.35)):
                        s = int((k * 0.9 + off) * SR); m = int(0.15 * SR); tt = t_(0.15)
                        hb = np.sin(2 * np.pi * 48 * tt) * env(m, 0.003, 0.05) * a
                        seg[s:s + m] += hb[:len(seg[s:s + m])]
            i0 = int(tb * SR)
            out[i0:i0 + n, 0] += seg * lvl * (1 + 0.1 * np.sin(b))
            out[i0:i0 + n, 1] += seg * lvl * (1 - 0.1 * np.sin(b))
    return out[:int(dur * SR)]


def amb_seg(kind, d):
    n = int(d * SR); t = np.arange(n) / SR
    if kind == 'resto':      # Day 12: a real café murmur (a few distant voices that talk in syllables, vowels that change) + cups and spoons; no white noise
        return babble(n) + clinks(n, d)
    if kind == 'rain':
        return (hp(rng.standard_normal(n), 1200) * 0.06 + lp(rng.standard_normal(n), 500) * 0.05)
    if kind == 'city':       # morning traffic, far cars passing, a few birds
        x = lp(rng.standard_normal(n), 300) * 0.07
        for k in range(int(d * 0.35)):
            c0 = rng.random() * d; env = np.exp(-((t - c0) / 1.2) ** 2); x += bp(rng.standard_normal(n), 80, 900) * env * 0.09
        for k in range(int(d * 0.6)):
            s0 = int(rng.random() * max(1, n - SR // 3)); tt = np.arange(int(0.12 * SR)) / SR; f0 = 3200 + 1800 * rng.random()
            x[s0:s0 + len(tt)] += np.sin(2 * np.pi * (f0 + 900 * np.sin(2 * np.pi * 18 * tt)) * tt) * np.exp(-tt * 22) * 0.02
        return x
    if kind == 'room':
        return lp(rng.standard_normal(n), 180) * 0.06 + np.sin(2 * np.pi * 50 * t) * 0.003
    if kind == 'dungeon':
        x = lp(rng.standard_normal(n), 400) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t) ** 2) * 0.22
        for k in range(int(d * 0.8)):
            s0 = int(rng.random() * max(1, n - SR // 4)); tt = np.arange(int(0.15 * SR)) / SR
            x[s0:s0 + len(tt)] += np.sin(2 * np.pi * (1200 + 900 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 30) * 0.05
        return x
    return np.zeros(n)


def babble(n, voices=8, seed=12):
    """Distant voices: sawtooth glottal buzz at a wandering pitch, three formant bands mixed per syllable (vowels), syllables of 0.12-0.3 s
    grouped in phrases with pauses, a short room reverb, low-passed. Level: about -32 dB RMS."""
    r = np.random.default_rng(seed); t = np.arange(n) / SR; out = np.zeros(n)
    for v in range(voices):
        f0b = r.choice([105, 118, 132, 150, 195, 210, 228, 245]); tp = np.arange(0, n / SR + 0.2, 0.15)
        f0 = np.interp(t, tp, f0b * (1 + 0.1 * r.standard_normal(len(tp))))
        ph = np.cumsum(f0 / SR); buzz = lp(2 * (ph % 1) - 1, 3500)
        bands = [bp(buzz, 300, 750), bp(buzz, 850, 1400), bp(buzz, 1600, 2600)]
        envv = np.zeros(n); wts = [np.zeros(n) for _ in bands]; k = int(r.random() * 2 * SR)
        while k < n:
            if r.random() < 0.35: k += int((0.6 + 2.2 * r.random()) * SR); continue        # a pause between phrases
            for _ in range(r.integers(4, 14)):                                               # a phrase: syllables
                L = int((0.12 + 0.18 * r.random()) * SR); g = int(0.03 * SR * r.random())
                if k + L >= n: break
                w = np.sin(np.linspace(0, np.pi, L)) ** 1.5 * (0.6 + 0.4 * r.random()); envv[k:k + L] = w
                for b in range(3): wts[b][k:k + L] = 0.25 + r.random() * (1.0 if b < 2 else 0.5)
                k += L + g
            k += int(0.15 * SR)
        envv = lp(envv, 25, 1); vo = sum(lp(w_, 20, 1) * b_ for w_, b_ in zip(wts, bands)) * envv
        out += vo * (0.35 + 0.65 * r.random())
    ir_t = np.arange(int(0.5 * SR)) / SR; ir = r.standard_normal(len(ir_t)) * np.exp(-ir_t * 9); ir = lp(ir, 2500); ir /= np.sqrt(np.sum(ir ** 2))
    out = 0.55 * out + 0.45 * signal.fftconvolve(out, ir)[:n]
    out = lp(hp(out, 140), 3000)
    return out * (10 ** (-32 / 20) / (np.sqrt(np.mean(out ** 2)) + 1e-12))


def clinks(n, d):
    r = np.random.default_rng(31); x = np.zeros(n)
    for k in range(int(d * 0.9)):                                                              # a cup on a saucer, a spoon, now and then
        s0 = int(r.random() * max(1, n - SR // 4)); tt = np.arange(int(0.25 * SR)) / SR; f = 2200 + 2600 * r.random()
        x[s0:s0 + len(tt)] += (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.51 * tt)) * np.exp(-tt * 30) * 0.012 * (0.4 + 0.6 * r.random())
    return x


def ambience(dur, secs=None):
    n = int(dur * SR); out = np.zeros(n)
    secs = (secs or [[0, 'none']]) + [[dur, None]]
    for (a, kind), (b, _) in zip(secs, secs[1:]):
        if kind is None or b <= a:
            continue
        i0, i1 = int(a * SR), min(n, int(b * SR)); seg = amb_seg(kind, (i1 - i0) / SR)[:i1 - i0]
        f = min(len(seg), int(0.08 * SR)); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f); out[i0:i0 + len(seg)] += seg
    return np.stack([out, np.roll(out, 400) * 0.95], 1)


def load_audio(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def main(ep_path, out_wav, takes_dir=None):
    ep = json.load(open(ep_path)); dur = ep['duration']; A = ep.get('audio', {})
    n = int(dur * SR)
    G = A.get('music', {}).get('style') == 'groove'
    if G:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dungeon12')); from groove11 import groove
        mus = groove(A['music'], dur); MG, MD = A['music'].get('gain', 0.35), A['music'].get('duck', 0.62)
    else:
        mus = music(A['music'], dur) if 'music' in A else np.zeros((n, 2)); MG, MD = 0.15, 0.85
    amb = ambience(dur, A.get('amb'))
    fx = np.zeros((n + 4 * SR, 2))
    for i, it in enumerate(A.get('sfx', [])):
        t0, name = it[0], it[1]; g_ = it[2] if len(it) > 2 else 1.0
        if name.startswith('k:'): s, sy = kit(name[2:]); s = s * g_; i0 = int((t0 - sy) * SR)
        else: s = sfx(name) * g_; i0 = int(t0 * SR)
        if i0 < 0: s = s[-i0:]; i0 = 0
        pan = 0.5 + 0.25 * np.sin(i * 2.4)
        fx[i0:i0 + len(s), 0] += s * (1 - pan) * 0.7; fx[i0:i0 + len(s), 1] += s * pan * 0.7
    fx = fx[:n]
    voice = np.zeros(n); blocks = []
    base = takes_dir or os.path.dirname(ep_path)
    for f, t0 in A.get('voice', []):
        v = load_audio(os.path.join(base, f)); g = 10 ** (0.5 * (-23 - rms_db(v[np.abs(v) > 1e-3] if np.any(np.abs(v) > 1e-3) else v)) / 20)
        v = v * g; v = v + 0.45 * bp(v, 2000, 5000); i0 = int(t0 * SR); v = v[:max(0, n - i0)]
        voice[i0:i0 + len(v)] += v; blocks.append((t0, t0 + len(v) / SR))
    # ducking: 40 ms RMS envelope of the voice, smoothed at 4 Hz
    if blocks:
        w = int(0.04 * SR); e = np.sqrt(np.convolve(voice ** 2, np.ones(w) / w, 'same')); e = lp(e, 4, 1); e = np.clip(e / (e.max() + 1e-9) * 6, 0, 1)
    else:
        e = np.zeros(n)
    FD = A.get('sfxDuck', 0.55)                                                                 # Day 23: how far the sound effects duck under the voice
    mix = mus * (1 - MD * e)[:, None] * MG + amb * (1 - 0.6 * e)[:, None] + fx * (1 - FD * e)[:, None] + voice[:, None] * 1.0
    # first 10 ms fade-in, hard 4 ms cut at the very end
    k = int(0.01 * SR); mix[:k] *= np.linspace(0, 1, k)[:, None]; k = int(0.004 * SR); mix[-k:] *= np.linspace(1, 0, k)[:, None]
    mix /= max(1e-9, np.abs(mix).max() / 0.89)
    for (a, b) in blocks:
        i0, i1 = int(a * SR), int(b * SR)
        print(f'voice {a:6.2f}-{b:6.2f}s  voice {rms_db(voice[i0:i1]):6.1f} dB  bg {rms_db((mus[i0:i1] * MG * (1 - MD * e[i0:i1, None]) + amb[i0:i1] * (1 - 0.6 * e[i0:i1, None]) + fx[i0:i1] * (1 - FD * e[i0:i1, None])).mean(1)):6.1f} dB')
    pcm = (np.clip(mix, -1, 1) * 32767).astype('<i2')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', out_wav], input=pcm.tobytes(), check=True)
    print('mix', out_wav, f'{dur:.2f}s')


if __name__ == '__main__':
    main(*sys.argv[1:])
