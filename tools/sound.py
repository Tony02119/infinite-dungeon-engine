"""Infinite Wood · procedural soundtrack (rebuilt 2 Nov 2026).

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
    na = min(n, max(1, int(a * SR))); e[:na] = np.linspace(0, 1, na)
    if sustain is None:
        e *= np.exp(-np.arange(n) / SR / max(r, 1e-3))
    else:
        nr = min(n, max(1, int(r * SR))); e[-nr:] *= np.linspace(1, 0, nr)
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
def sfx(name):
    # ---- Infinite Dungeon (22 Nov 2026)
    if name in ('heart', 'heart1'):                           # the Heart of the dungeon: lub-dub (or one soft thump)
        d = 0.7; t = t_(d); x = np.zeros(len(t))
        for off, a, f in (((0, 1.0, 54), (0.17, 0.72, 47)) if name == 'heart' else ((0, 0.8, 50),)):
            i0 = int(off * SR); tt = t_(0.34); th = np.sin(2 * np.pi * np.cumsum(f + 46 * np.exp(-tt * 28)) / SR) * env(len(tt), 0.004, 0.11) * a
            x[i0:i0 + len(th)] += th[:len(x) - i0]
        return lp(x, 260) * 2.2
    if name == 'bones':                                       # a pile of bones rattling and standing up
        d = 1.3; x = np.zeros(int(d * SR))
        for k in range(22):
            i0 = int((0.02 + 1.1 * rng.random() ** 1.3) * SR); f = 900 + 2600 * rng.random(); tt = t_(0.07)
            c = np.sin(2 * np.pi * f * tt) * env(len(tt), 0.0005, 0.012) * (0.35 + 0.4 * rng.random())
            x[i0:i0 + len(c)] += c[:len(x) - i0]
        return x + bp(noise(d), 1500, 5000) * env(len(x), 0.01, 0.4) * 0.05
    if name == 'squeak':                                      # a goblin yelp
        d = 0.32; t = t_(d); f = 520 + 700 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.6 * (1 + 0.04 * np.sin(2 * np.pi * 28 * t))
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.2 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5
        return bp(x, 500, 3200) * env(len(t), 0.01, 0.1, sustain=True) * 0.6
    if name == 'ignite':                                      # a torch catching fire
        d = 0.9; t = t_(d); return (bp(noise(d), 300, 2600) * np.exp(-t * 6) * 0.7 + hp(noise(d), 3500) * (rng.random(len(t)) > 0.985) * np.exp(-t * 3) * 0.8) * env(len(t), 0.01, 0.5)
    if name == 'coins':                                       # gold coins
        d = 1.1; x = np.zeros(int(d * SR))
        for k in range(12):
            i0 = int((0.03 + 0.07 * k + 0.03 * rng.random()) * SR); tt = t_(0.25); f = 3200 + 2600 * rng.random()
            c = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.51 * tt)) * np.exp(-tt * 22) * 0.16
            x[i0:i0 + len(c)] += c[:len(x) - i0]
        return x
    if name == 'shing':                                       # a sword drawn
        d = 0.9; t = t_(d); f = 2600 + 2400 * np.clip(t / 0.25, 0, 1)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 + hp(noise(d), 5000) * 0.35) * env(len(t), 0.02, 0.28)
    if name == 'thud':                                        # a heavy step overhead
        d = 0.5; t = t_(d); return (np.sin(2 * np.pi * (58 * np.exp(-t * 14) + 36) * t) * 1.2 + lp(noise(d), 500) * np.exp(-t * 30) * 0.6) * env(len(t), 0.002, 0.14)
    if name == 'glitch':                                      # the GAME OVER vision
        d = 0.7; t = t_(d); x = np.sign(np.sin(2 * np.pi * 110 * t)) * 0.3 * (np.sin(2 * np.pi * 23 * t) > 0) + bp(noise(d), 800, 5000) * (rng.random(len(t)) > 0.6) * 0.4
        return lp(x, 5000) * env(len(t), 0.002, 0.25, sustain=True)
    if name == 'evolve':                                      # a new form: rising shimmer
        d = 0.8; t = t_(d); f = 300 * 2 ** (2.2 * t / d)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3 + np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * 0.2 + hp(noise(d), 6000) * 0.12) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    if name == 'drip':                                        # a drop of water in a cave
        d = 0.5; t = t_(d); return np.sin(2 * np.pi * (1400 + 900 * np.exp(-t * 40)) * t) * env(len(t), 0.001, 0.05) * 0.4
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
    if name == 'steps':                                       # a few quick footfalls in a stone corridor
        d = 0.9; x = np.zeros(int(d * SR))
        for k in range(5):
            s0 = int(k * 0.17 * SR); n = int(0.08 * SR); x[s0:s0 + n] += lp(noise(0.08), 900) * env(n, 0.002, 0.03) * 0.5
        return x
    if name == 'march':
        d = 2.4; x = np.zeros(int(d * SR))
        for k in range(10):
            s0 = int(k * 0.24 * SR); n = int(0.12 * SR); x[s0:s0 + n] += lp(noise(0.12), 500) * env(n, 0.002, 0.03) * 0.8
        return x
    if name == 'hush':
        d = 2.0; t = t_(d); return lp(noise(d), 300) * env(len(t), 0.4, 1.2, sustain=True) * 0.25
    if name == 'cut':
        return np.zeros(10)
    if name == 'hammer':                                      # four wooden knocks
        d = 1.3; x = np.zeros(int(d * SR))
        for k, a in enumerate((1, 0.8, 0.9, 0.7)):
            s0 = int(k * 0.3 * SR); n = int(0.09 * SR); tt = t_(0.09)
            x[s0:s0 + n] += (bp(noise(0.09), 700, 2600) * 0.7 + np.sin(2 * np.pi * 380 * tt) * 0.5) * env(n, 0.001, 0.025) * a
        return x
    if name == 'stone':                                       # grinding rumble + stone thuds
        d = 2.0; t = t_(d); x = lp(noise(d), 220, 3) * env(len(t), 0.25, 0.9, sustain=True) * 1.4
        for k in range(6):
            s0 = int((0.1 + k * 0.28) * SR); n = int(0.18 * SR); tt = t_(0.18)
            x[s0:s0 + n] += (np.sin(2 * np.pi * (80 * np.exp(-tt * 12) + 50) * tt) + lp(noise(0.18), 900) * 0.5) * env(n, 0.002, 0.06) * 0.7
        return x
    if name == 'chime':                                       # bright sparkle on a finished building
        d = 1.8; t = t_(d); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * dc) for f, a, dc in [(1568, 0.4, 2.2), (2093, 0.3, 2.8), (2637, 0.22, 3.4), (3136, 0.15, 4.0)])
        return x * env(len(t), 0.003, 99) * 0.55
    if name == 'clink':                                       # mugs together
        d = 0.8; t = t_(d); x = sum(np.sin(2 * np.pi * f * t + rng.random() * 6) * np.exp(-t * dc) for f, dc in [(2210, 9), (3460, 12), (4980, 16), (1630, 7)]) * 0.22
        return x + hp(noise(d), 4000) * env(len(t), 0.0005, 0.01) * 0.3
    if name in ('cheers', 'crowd'):                           # a tavern full of voices (filtered noise formants), cheers swells
        d = 2.2 if name == 'cheers' else 3.5; t = t_(d); x = np.zeros(len(t))
        for k in range(14):
            f0 = 300 + 900 * rng.random(); m = 0.5 + 0.5 * np.sin(2 * np.pi * (2 + 4 * rng.random()) * t + rng.random() * 6)
            x += bp(noise(d), f0, f0 * 1.35) * m * 0.22
        e = env(len(t), 0.08 if name == 'cheers' else 0.6, 0.7 if name == 'cheers' else 0.8, sustain=True)
        if name == 'cheers':
            e *= 1 + 1.4 * np.exp(-((t - 0.35) / 0.25) ** 2)
        return x * e * (1.0 if name == 'cheers' else 0.5)
    if name == 'riser':                                       # 2 s rising noise sweep into a hit
        d = 2.0; t = t_(d); x = np.zeros(len(t)); seg = int(0.05 * SR)
        for i in range(0, len(t), seg):
            f = 300 * (12 ** (i / len(t))); x[i:i + seg] = bp(noise(seg / SR), f, f * 1.6)[:len(x[i:i + seg])]
        return x * (t / d) ** 2 * 0.9
    if name == 'pops':                                        # houses popping up, fast
        d = 1.6; x = np.zeros(int(d * SR))
        for k in range(12):
            s0 = int((k * 0.12 + 0.03 * rng.random()) * SR); tt = t_(0.12); f0 = 700 + 500 * rng.random()
            p = np.sin(2 * np.pi * (f0 - 300 * tt / 0.12) * tt) * env(len(tt), 0.001, 0.04) * 0.4; x[s0:s0 + len(p)] += p[:len(x[s0:s0 + len(p)])]
        return x
    if name == 'roar':                                        # a troll: deep growl with a vocal formant
        d = 2.2; t = t_(d); f = 55 * (1 + 0.12 * np.sin(2 * np.pi * 5 * t)); saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
        x = bp(saw, 80, 900) * (0.7 + 0.3 * np.abs(np.sin(2 * np.pi * 9 * t))) + bp(noise(d), 200, 1200) * 0.4
        return x * env(len(t), 0.12, 0.8, sustain=True) * 1.1
    if name == 'smash':                                       # a house crushed: thud + wood cracks
        d = 1.4; t = t_(d); x = lp(noise(d), 180, 4) * env(len(t), 0.002, 0.3) * 2.4 + np.sin(2 * np.pi * 45 * t) * env(len(t), 0.002, 0.25)
        for k in range(7):
            s0 = int((0.03 + 0.07 * k + 0.02 * rng.random()) * SR); n = int(0.05 * SR); x[s0:s0 + n] += hp(noise(0.05), 1500) * env(n, 0.001, 0.015) * 0.5
        return x
    if name == 'arrows':                                      # a volley: many short whistles
        d = 1.6; x = np.zeros(int(d * SR))
        for k in range(22):
            s0 = int(rng.random() * 0.8 * SR); n = int(0.35 * SR); tt = t_(0.35); f0 = 900 + 900 * rng.random()
            w = bp(noise(0.35), f0, f0 * 1.3) * np.sin(np.pi * tt / 0.35) * 0.18; x[s0:s0 + n] += w[:len(x[s0:s0 + n])]
        return x
    if name == 'hoof':                                        # Day 7: one heavy cloven hoof on stone (a low thud and a hard clack)
        d = 0.7; t = t_(d); x = np.sin(2 * np.pi * (52 * np.exp(-t * 10) + 30) * t) * env(len(t), 0.002, 0.22) * 1.3 + lp(noise(d), 420) * np.exp(-t * 26) * 0.7
        x[:int(0.04 * SR)] += bp(noise(0.04), 1200, 3800) * env(int(0.04 * SR), 0.0005, 0.012) * 0.8
        return x
    if name == 'snort':                                       # Day 7: a bull breathing out hard through its nose
        d = 0.9; t = t_(d); return bp(noise(d), 250, 1400) * np.sin(np.pi * np.clip(t / 0.6, 0, 1)) ** 0.7 * (t < 0.6) * 0.75
    if name == 'bellow':                                      # Day 7: the Minotaur: a long bull bellow, low and rising, with a rough throat
        d = 2.8; t = t_(d); f = 62 + 26 * np.sin(np.pi * np.clip(t / 2.2, 0, 1)) + 4 * np.sin(2 * np.pi * 6 * t); saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
        x = bp(saw, 90, 1100) * (0.75 + 0.25 * np.abs(np.sin(2 * np.pi * 13 * t))) + bp(noise(d), 150, 900) * 0.45 + lp(saw, 220) * 0.5
        return x * env(len(t), 0.1, 0.9, sustain=True) * 1.2
    if name == 'ward':                                        # Day 7: the anti-magic armor: a glassy shimmer that rings
        d = 1.6; t = t_(d); x = sum(a * np.sin(2 * np.pi * f * t + rng.random() * 6) * np.exp(-t * dcy) for f, a, dcy in [(1318, 0.3, 2.5), (1975, 0.22, 3.2), (2637, 0.16, 4.0), (3520, 0.1, 5.0)])
        return (x + hp(noise(d), 7000) * np.exp(-t * 9) * 0.25) * env(len(t), 0.002, 99)
    if name == 'slash':                                       # Day 7: a sword of dark magic: a swish and a hiss
        d = 0.6; t = t_(d); e = np.sin(np.pi * np.clip(t / 0.3, 0, 1)) ** 2 * (t < 0.3)
        return bp(noise(d), 900, 5200) * e * 0.5 + hp(noise(d), 4000) * np.exp(-np.clip(t - 0.2, 0, None) * 8) * (t > 0.2) * 0.18
    if name == 'thunder':                                     # lightning: crack, then rumble
        d = 3.0; t = t_(d); x = hp(noise(d), 2500) * env(len(t), 0.001, 0.05) * 1.2 + lp(noise(d), 140, 3) * env(len(t), 0.05, 1.2) * 1.5
        return x
    if name == 'hooves':                                      # oxen and cart wheels
        d = 2.4; x = np.zeros(int(d * SR))
        for k in range(16):
            s0 = int((k * 0.15 + 0.02 * rng.random()) * SR); n = int(0.06 * SR); x[s0:s0 + n] += lp(noise(0.06), 700) * env(n, 0.001, 0.02) * 0.6
        t = t_(d); x += bp(noise(d), 300, 900) * 0.08 * (1 + np.sin(2 * np.pi * 1.5 * t))
        return x
    if name == 'bells':                                       # cathedral bells, three strokes
        d = 5.0; t = t_(d); x = np.zeros(len(t))
        for k, f in enumerate((293.7, 220.0, 246.9)):
            s0 = int(k * 0.75 * SR); tt = t_(d - k * 0.75); b = sum(a * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * dc) for m, a, dc in [(1, 0.6, 0.6), (2.0, 0.3, 1.0), (2.76, 0.2, 1.4), (5.4, 0.08, 2.5)])
            x[s0:s0 + len(b)] += b[:len(x) - s0]
        return x * 0.32
    if name == 'pour':
        d = 1.2; t = t_(d); x = bp(noise(d), 500, 1800) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)) * env(len(t), 0.05, 0.3, sustain=True) * 0.4
        return x
    if name == 'creak':
        d = 0.9; t = t_(d); f = 160 + 90 * np.sin(2 * np.pi * 1.2 * t); saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
        return bp(saw, 300, 2200) * env(len(t), 0.05, 0.3, sustain=True) * 0.25
    if name == 'horn':                                        # a deep dwarf war horn
        d = 3.2; t = t_(d); f = 73.4 * (1 + 0.03 * np.minimum(t / 0.4, 1)); ph = 2 * np.pi * np.cumsum(f) / SR
        x = sum(a_ * np.sin(m * ph) for m, a_ in [(1, 0.7), (2, 0.45), (3, 0.3), (4, 0.18), (5, 0.1)])
        return lp(x, 1400) * env(len(t), 0.25, 0.8, sustain=True) * 0.55
    if name == 'anvil':                                       # three forge hammer strikes
        d = 2.0; x = np.zeros(int(d * SR))
        for k in range(3):
            s0 = int(k * 0.42 * SR); tt = t_(1.2); b = sum(a_ * np.sin(2 * np.pi * f_ * tt) * np.exp(-tt * dc) for f_, a_, dc in [(1180, 0.5, 6), (2650, 0.3, 9), (4100, 0.15, 12)])
            x[s0:s0 + len(b)] += b[:len(x) - s0]
        return x * 0.45
    if name == 'door':                                        # iron doors grinding open, then a boom
        d = 3.4; t = t_(d); f = 55 + 25 * np.sin(2 * np.pi * 0.7 * t); saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
        x = bp(saw, 80, 900) * env(len(t), 0.3, 0.6, sustain=True) * 0.45 + lp(noise(d), 200, 3) * env(len(t), 0.2, 0.8, sustain=True) * 0.8
        return x
    if name == 'crossbow':                                    # many crossbows cocked: clicks and wood creaks
        d = 1.6; x = np.zeros(int(d * SR))
        for k in range(26):
            s0 = int(rng.random() * 1.3 * SR); n = int(0.03 * SR); x[s0:s0 + n] += hp(noise(0.03), 1800) * env(n, 0.0005, 0.01) * 0.5
        return x
    if name == 'fire':                                        # dragon fire: a roaring blast of flame with crackle
        d = 2.6; t = t_(d); x = lp(noise(d), 700, 2) * 1.6 + bp(noise(d), 900, 3500) * 0.35 * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * t))
        for k in range(26):
            s0 = int(rng.random() * (d - 0.06) * SR); n = int(0.03 * SR); x[s0:s0 + n] += hp(noise(0.03), 2000) * env(n, 0.001, 0.01) * 0.6
        return x * env(len(t), 0.05, 0.9, sustain=True) * 1.2
    if name == 'dragon':                                      # a great dragon: a deep roar rising into a scream
        d = 3.0; t = t_(d); f = 40 * (1 + 0.6 * np.clip(t / d, 0, 1)) * (1 + 0.08 * np.sin(2 * np.pi * 6 * t)); saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
        x = bp(saw, 60, 1400) * (0.7 + 0.3 * np.abs(np.sin(2 * np.pi * 11 * t))) + bp(noise(d), 300, 2400) * 0.55 * np.clip(t / d * 1.5, 0, 1)
        return x * env(len(t), 0.2, 1.1, sustain=True) * 1.3
    if name == 'crowd':                                       # a murmur of many people
        d = 2.5; t = t_(d); x = bp(noise(d), 250, 1100) * (0.6 + 0.4 * np.sin(2 * np.pi * 3.3 * t)) * env(len(t), 0.3, 0.8, sustain=True) * 0.6
        return x
    if name == 'wind':                                        # wind over the abyss
        d = 4.0; t = t_(d); x = bp(noise(d), 250, 1200) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.35 * t + 1)) * env(len(t), 0.6, 1.0, sustain=True) * 0.35
        return x
    raise ValueError(name)


# ------------------------------------------------------------------ music
NOTE = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}
PROG = {   # chord roots (semitones from key) and minor/major per section
    'hook': [(0, 'm'), (0, 'm')], 'build': [(0, 'm'), (8, 'M'), (3, 'M'), (10, 'M')], 'battle': [(0, 'm'), (10, 'M'), (8, 'M'), (7, 'M')],
    'sad': [(8, 'M'), (3, 'M'), (10, 'M'), (0, 'm')], 'silence': [(0, 'm')], 'end': [(0, 'm'), (8, 'M'), (10, 'M'), (7, 'M')],
    'calm': [(3, 'M'), (10, 'M'), (8, 'M'), (10, 'M')], 'tavern': [(3, 'M'), (8, 'M'), (3, 'M'), (10, 'M')], 'rise': [(3, 'M'), (10, 'M'), (0, 'm'), (8, 'M')],
    'dungeon': [(0, 'm'), (0, 'm'), (8, 'M'), (7, 'M')], 'hush': [(0, 'm')],
    'ambient': [(0, 'M'), (9, 'm'), (5, 'M'), (7, 'M'), (0, 'M'), (4, 'm'), (5, 'M'), (7, 'M')],   # Infinite Dungeon, Day 6 on: a calm music-box bed under the whole episode                 # Infinite Dungeon: Zero's march; a bare pad (the Heart is played by the effects)
}
LEVEL = {'hook': 0.7, 'build': 0.55, 'battle': float(os.environ.get('IW_BATTLE', '0.9')), 'sad': 0.45, 'silence': 0.06, 'end': 0.75, 'calm': 0.5, 'tavern': 0.7, 'rise': 0.6, 'dungeon': 0.62, 'hush': 0.1, 'ambient': float(os.environ.get('IW_AMB_MUS', '0.6'))}


def bell(f, d):
    """A soft music-box / celesta note: inharmonic partials that ring and fade."""
    t = t_(d); n = len(t)
    x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * k) for m, a, k in ((1, 1.0, 2.6), (2.0, 0.28, 4.5), (3.01, 0.12, 7.0), (4.16, 0.06, 9.0)))
    return x * env(n, 0.003, min(0.3, d / 3), sustain=True)


_BL = {}


def bl(f, d):
    k = (round(f, 1), round(d, 2))
    if k not in _BL:
        _BL[k] = bell(f, d)
    return _BL[k]


def pluck(f, d, bright=0.5):
    """Karplus-Strong plucked string (lute)."""
    n = int(d * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * (0.993 + 0.005 * bright)
    return out * env(n, 0.002, d, sustain=True)


_PL = {}


def pl(f, d):
    k = (round(f, 1), round(d, 2))
    if k not in _PL:
        _PL[k] = pluck(f, d)
    return _PL[k]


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
            if name in ('calm', 'tavern', 'rise'):                   # plucked lute: arpeggio (calm, rise) or a 6/8 jig (tavern)
                scale = [0, 2, 4, 5, 7, 9, 11, 12]; fr = lambda iv: f0 * 2 * 2 ** (iv / 12)
                tones = (0, third, 7, 12)
                if name == 'tavern':
                    step = beat / 3; pat = [0, 2, 1, 3, 2, 1, 0, 2, 3, 2, 1, 2]
                    for k in range(int(L / step)):
                        nt = pl(fr(tones[pat[k % len(pat)] % 4] + (12 if k % 12 == 9 else 0)), 0.35) * (0.55 if k % 3 == 0 else 0.35)
                        s = int(k * step * SR); seg[s:s + len(nt)] += nt[:len(seg[s:s + len(nt)])]
                    for k in range(int(L / (beat / 3))):                  # tambourine on the off-beats, a hand drum on the beat
                        s = int(k * beat / 3 * SR); m = int(0.06 * SR)
                        if k % 3 == 2: seg[s:s + m] += (hp(noise(0.06), 6000) * env(m, 0.001, 0.02) * 0.25)[:len(seg[s:s + m])]
                        if k % 3 == 0: tt = t_(0.18); dr = np.sin(2 * np.pi * (140 * np.exp(-tt * 14) + 90) * tt) * env(len(tt), 0.002, 0.07) * (0.6 if k % 6 == 0 else 0.35); seg[s:s + len(dr)] += dr[:len(seg[s:s + len(dr)])]
                else:
                    step = beat / 2
                    for k in range(int(L / step)):
                        iv = tones[[0, 1, 2, 3, 2, 1][k % 6]]; nt = pl(fr(iv), 0.8) * (0.4 if name == 'calm' else 0.5)
                        s = int(k * step * SR); seg[s:s + len(nt)] += nt[:len(seg[s:s + len(nt)])]
                    if name == 'rise':
                        for k in range(int(L / beat)):
                            s = int(k * beat * SR); m = int(0.25 * SR); tt = t_(0.25)
                            tom = np.sin(2 * np.pi * (95 * np.exp(-tt * 9) + 55) * tt) * env(m, 0.002, 0.12) * (0.7 if k % 4 == 0 else 0.35)
                            seg[s:s + m] += tom[:len(seg[s:s + m])]
            if name == 'ambient':                                    # a music box over a warm pad: a little tune that comes back every two bars, a soft lute underneath
                seg = seg * 0.7
                fr = lambda iv, o=2: f0 * o * 2 ** (iv / 12); tones = (0, third, 7, 12, 12 + third, 19)
                tune = [(0, 4, 1.0), (1, 3, 0.7), (2, 2, 0.8), (3, 3, 0.6), (4, 5, 0.9), (6, 4, 0.7)] if b % 2 == 0 else [(0, 3, 0.9), (2, 2, 0.7), (3, 1, 0.6), (4, 2, 0.8), (6, 0, 0.7)]
                step = beat / 2
                for pos, ti, a in tune:
                    s = int(pos * step * SR)
                    if s >= len(seg): continue
                    nt = bl(fr(tones[ti], 4), 1.6) * 0.32 * a; seg[s:s + len(nt)] += nt[:len(seg[s:s + len(nt)])]
                for k in range(int(L / beat)):
                    nt = pl(fr(tones[[0, 2, 1, 2][k % 4]], 1), 0.9) * 0.22; s = int(k * beat * SR); seg[s:s + len(nt)] += nt[:len(seg[s:s + len(nt)])]
            if name == 'dungeon':                                    # a goblin's march: a low drum on 1 and 3, staccato plucks in minor
                fr2 = lambda iv: f0 * 4 * 2 ** (iv / 12)
                for k in range(int(L / beat)):
                    if k % 2 == 0:
                        s = int(k * beat * SR); m = int(0.3 * SR); tt = t_(0.3)
                        tom = np.sin(2 * np.pi * (70 * np.exp(-tt * 10) + 44) * tt) * env(m, 0.002, 0.14) * 0.9
                        seg[s:s + m] += tom[:len(seg[s:s + m])]
                pat = [0, 7, 3, 7, 0, 8, 7, 3]
                for k in range(int(L / (beat / 2))):
                    iv = pat[k % 8]; iv = 4 if (iv == 3 and q == 'M') else iv
                    nt = pl(fr2(iv), 0.2) * (0.5 if k % 2 == 0 else 0.32)
                    s = int(k * beat / 2 * SR); seg[s:s + len(nt)] += nt[:len(seg[s:s + len(nt)])]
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


def ambience(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    wind = lp(rng.standard_normal(n), 400) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t) ** 2) * 0.25
    crick = np.zeros(n)
    for k in range(int(dur * 3)):
        s = int(rng.random() * (n - SR // 4)); m = int(0.08 * SR); tt = np.arange(m) / SR
        crick[s:s + m] += np.sin(2 * np.pi * 4300 * tt) * (np.sin(2 * np.pi * 30 * tt) > 0) * env(m, 0.005, 0.05) * 0.05
    return np.stack([wind + crick, wind * 0.9 + np.roll(crick, 900)], 1)


def cave(dur):
    """Infinite Dungeon: under the mountain. A low rumble, a breath of air, drops of water with an echo."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 90, 2) * 1.5 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.05 * t)) + bp(rng.standard_normal(n), 300, 900) * 0.035
    for k in range(int(dur / 2.3)):
        i0 = int((k * 2.3 + 1.6 * rng.random()) * SR); tt = t_(0.7); f = 1100 + 900 * rng.random()
        dr = np.sin(2 * np.pi * (f + 600 * np.exp(-tt * 50)) * tt) * np.exp(-tt * 14) * 0.1
        dr = dr + 0.5 * np.concatenate([np.zeros(int(0.11 * SR)), dr])[:len(dr)]
        if i0 < n:
            x[i0:i0 + len(dr)] += dr[:n - i0]
    return np.stack([x, np.roll(x, 311)], 1) * 0.5


def load_audio(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def main(ep_path, out_wav, takes_dir=None):
    ep = json.load(open(ep_path)); dur = ep['duration']; A = ep.get('audio', {})
    n = int(dur * SR)
    mus = music(A['music'], dur) if 'music' in A else np.zeros((n, 2))
    amb = ambience(dur)
    if A.get('cave'):                                          # [[t0, t1], ...]: under the mountain the forest gives way to the cave
        m = np.zeros(n)
        for a, b in A['cave']:
            m[int(a * SR):int(b * SR)] = 1
        m = lp(m, 3, 1)[:, None]; amb = amb[:n] * (1 - m) + cave(dur)[:n] * m
    fx = np.zeros((n + 4 * SR, 2))
    for i, (t0, name) in enumerate(A.get('sfx', [])):
        s = sfx(name); i0 = int(t0 * SR); pan = 0.5 + 0.25 * np.sin(i * 2.4)
        fx[i0:i0 + len(s), 0] += s * (1 - pan) * 1.4; fx[i0:i0 + len(s), 1] += s * pan * 1.4
    fx = fx[:n]
    voice = np.zeros(n); blocks = []
    base = takes_dir or os.path.dirname(ep_path)
    for f, t0, *vx in A.get('voice', []):                       # [file, start, optional gain in dB for a take spoken softly]
        v = load_audio(os.path.join(base, f)); g = 10 ** (0.5 * (-23 - rms_db(v[np.abs(v) > 1e-3] if np.any(np.abs(v) > 1e-3) else v)) / 20)
        v = v * g * 10 ** ((vx[0] if vx else 0) / 20); v = v + 0.45 * bp(v, 2000, 5000); i0 = int(t0 * SR); v = v[:max(0, n - i0)]
        voice[i0:i0 + len(v)] += v; blocks.append((t0, t0 + len(v) / SR))
    # ducking: 40 ms RMS envelope of the voice, smoothed at 4 Hz
    if blocks:
        w = int(0.04 * SR); e = np.sqrt(np.convolve(voice ** 2, np.ones(w) / w, 'same')); e = lp(e, 4, 1); e = np.clip(e / (e.max() + 1e-9) * 3, 0, 1)
    else:
        e = np.zeros(n)
    VG = float(os.environ.get('IW_VOICE_GAIN', '2.6'))
    FG = float(os.environ.get('IW_FX_GAIN', '0.65'))
    MD = float(os.environ.get('IW_MUSIC_DUCK', '0.88'))
    bg = mus * (1 - MD * e)[:, None] * 0.5 + amb * (1 - 0.8 * e)[:, None] * 0.8 + fx * (1 - 0.7 * e)[:, None] * FG
    mix = bg + voice[:, None] * VG
    # first 10 ms fade-in, hard 4 ms cut at the very end
    k = int(0.01 * SR); mix[:k] *= np.linspace(0, 1, k)[:, None]; k = int(0.004 * SR); mix[-k:] *= np.linspace(1, 0, k)[:, None]
    mix /= max(1e-9, np.abs(mix).max() / 0.89)
    for (a, b) in blocks:
        i0, i1 = int(a * SR), int(b * SR)
        vd, bd = rms_db(voice[i0:i1] * VG), rms_db(bg[i0:i1].mean(1)); print(f'voice {a:6.2f}-{b:6.2f}s  voice {vd:6.1f} dB  bg {bd:6.1f} dB  margin {vd - bd:5.1f} dB')
    pcm = (np.clip(mix, -1, 1) * 32767).astype('<i2')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', out_wav], input=pcm.tobytes(), check=True)
    print('mix', out_wav, f'{dur:.2f}s')


if __name__ == '__main__':
    main(*sys.argv[1:])
