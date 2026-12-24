"""Infinite Dungeon · Day 11 background music: a warm, uplifting lo-fi / trap groove that runs under the whole episode (7 Dec 2026).

Tony asked for "une musique d'ambiance de fond qui donne envie": one continuous groove instead of sparse pads, so the beat never stops between takes.
Everything is synthesized here (no samples): Rhodes-like FM electric piano, sub bass, kick, clap/snare, swung hi-hats with rolls, a bell lead,
a soft pad, vinyl crackle, a reverb send and kick sidechain.

One global bar grid from t = 0 at a constant tempo, so the groove never jumps; the episode's music sections only switch layers on and off,
event by event (a drop starts on the exact time, not on the next bar).
Sections: hook (everything + lead), build (beat + keys + bass), battle (hook + 16th hats, rolls, extra kick), sad (keys, bass, soft hats),
silence (a tension drop: low-passed keys and sub only), end (hook).
Progression in the key (default D minor): i9 - VImaj9 - IIImaj9 - VIIadd9 (Dm9, Bbmaj9, Fmaj9, Cadd9).

    from groove11 import groove; y = groove(spec, dur)   # (n, 2) float, RMS about -18 dBFS where it plays
"""
import numpy as np
from scipy import signal

SR = 48000
rng = np.random.default_rng(11)
NOTE = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}


def _t(d):
    return np.arange(max(1, int(d * SR))) / SR


def _f(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def _lp(x, f, o=2):
    return signal.sosfilt(signal.butter(o, f, 'low', fs=SR, output='sos'), x, axis=0)


def _hp(x, f, o=2):
    return signal.sosfilt(signal.butter(o, f, 'high', fs=SR, output='sos'), x, axis=0)


def _bp(x, f0, f1, o=2):
    return signal.sosfilt(signal.butter(o, [f0, f1], 'band', fs=SR, output='sos'), x, axis=0)


# ------------------------------------------------------------------ instruments (mono one-shots)
def kick(v):
    t = _t(0.45); ph = 2 * np.pi * np.cumsum(46 + 80 * np.exp(-t * 32)) / SR
    y = np.sin(ph) * np.exp(-t * 6.5); y += rng.standard_normal(len(t)) * np.exp(-t * 260) * 0.12
    return np.tanh(1.7 * y) * v


def clap(v):
    t = _t(0.42); n = rng.standard_normal(len(t)); e = np.zeros(len(t))
    for k, d in enumerate((0.0, 0.011, 0.022)):
        i = int(d * SR); e[i:] += np.exp(-(t[: len(t) - i]) * (90 if k < 2 else 16)) * (0.7 if k < 2 else 1.0)
    y = _bp(n * e, 900, 6500) * 0.9 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.35
    return y * v


def hat(v, op=False):
    t = _t(0.32 if op else 0.07); y = _hp(rng.standard_normal(len(t)), 7500, 3) * np.exp(-t * (11 if op else 70))
    return y * v * 0.36


def epiano(ms, d, v):                                                          # Rhodes-ish FM chord
    t = _t(d + 0.6); y = np.zeros(len(t))
    for i, m in enumerate(ms):
        f = _f(m); idx = 1.6 * np.exp(-t * 3.2) + 0.25
        car = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t)) * np.exp(-t * 1.1)
        tine = np.sin(2 * np.pi * f * 4.0 * t) * np.exp(-t * 9) * 0.12
        y += (car + tine) * (1 - 0.06 * i)
    a = np.minimum(1, t / 0.006); rel = np.clip(1 - (t - d) / 0.35, 0, 1)
    y *= a * rel * (1 + 0.14 * np.sin(2 * np.pi * 4.6 * t)) / len(ms)
    return y * v


def bass(m, d, v):
    t = _t(d + 0.08); f = _f(m)
    y = np.sin(2 * np.pi * f * t) + 0.22 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3)
    a = np.minimum(1, t / 0.008); rel = np.clip(1 - (t - d) / 0.07, 0, 1)
    return np.tanh(1.4 * y * a * rel) * v


def bell(m, d, v):
    t = _t(d + 0.9); f = _f(m) * (1 + 0.003 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / 0.3))
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = (np.sin(ph) + 0.35 * np.sin(2 * ph) * np.exp(-t * 5) + 0.15 * np.sin(3 * ph) * np.exp(-t * 9)) * np.exp(-t * 2.4)
    return y * np.minimum(1, t / 0.004) * v


def pad(ms, d, v):
    t = _t(d + 0.5); y = np.zeros(len(t))
    for m in ms:
        f = _f(m)
        for dt in (-0.004, 0.004):
            ph = 2 * np.pi * f * (1 + dt) * t
            y += np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
    a = np.minimum(1, t / 0.6); rel = np.clip(1 - (t - d) / 0.5, 0, 1)
    return y * a * rel / (2 * len(ms)) * v


# ------------------------------------------------------------------ the arrangement
# per section: which layers play and how loud the whole section is
LAYERS = {
    'hook':    dict(kick=1, clap=1, hat=8, keys='stab', bass=1, lead=1, pad=0.0, roll=0, lvl=1.00),
    'build':   dict(kick=1, clap=1, hat=8, keys='stab', bass=1, lead=0, pad=0.0, roll=0, lvl=0.88),
    'battle':  dict(kick=2, clap=1, hat=16, keys='stab', bass=1, lead=1, pad=0.5, roll=1, lvl=1.08),
    'end':     dict(kick=1, clap=1, hat=16, keys='stab', bass=1, lead=1, pad=0.4, roll=1, lvl=1.00),
    'sad':     dict(kick=0, clap=0, hat=4, keys='hold', bass=1, lead=0, pad=0.6, roll=0, lvl=0.72),
    'silence': dict(kick=0, clap=0, hat=0, keys='lp', bass=1, lead=0, pad=0.8, roll=0, lvl=0.55),
}
# chords: (bass midi offset from the key's root at octave 2, keys voicing as midi offsets from the key's root at octave 3)
CHORDS = [(0, [3, 7, 10, 14]), (-4, [0, 3, 7, 10]), (3, [7, 10, 14, 17]), (-2, [5, 10, 12, 14])]
STAB = [(0, 5, 0.9), (6, 2, 0.6), (10, 3, 0.75), (14, 2, 0.55)]                 # (16th step, length in steps, velocity)
BASSR = [(0, 5, 1.0), (7, 2, 0.75), (10, 4, 0.9)]
LEAD = [[(0, 7, 3), (3, 10, 3), (6, 12, 4), (10, 10, 2), (12, 7, 4)],          # 2-bar motif, minor pentatonic: (step, semitones above key at octave 4, length)
        [(0, 5, 3), (3, 7, 3), (6, 3, 2), (8, 0, 8)]]


def groove(spec, dur):
    bpm = float(spec.get('bpm', 92)); key = NOTE[spec.get('key', 'D')]
    st = 60 / bpm / 4; bar = 16 * st; n = int(dur * SR) + 2 * SR
    secs = [(float(a), b) for a, b in spec['sections']]

    def sec_at(t):
        name = secs[0][1]
        for a, b in secs:
            if a <= t + 1e-6: name = b
            else: break
        return LAYERS.get(name, LAYERS['build'])

    dry = np.zeros((n, 2)); send = np.zeros(n); duck = np.zeros(n); lpbus = np.zeros(n)
    def put(buf, y, t0, pan=0.0, ch=None):
        i0 = int(t0 * SR)
        if i0 >= n: return
        y = y[: n - i0]
        if ch is None: buf[i0:i0 + len(y)] += y
        else:
            buf[i0:i0 + len(y), 0] += y * (1 - pan) ; buf[i0:i0 + len(y), 1] += y * (1 + pan)

    root2, root3, root4 = 36 + key, 48 + key, 60 + key
    nbars = int(np.ceil(dur / bar)) + 1
    for b in range(nbars):
        tb = b * bar; bo, voic = CHORDS[b % 4]
        for s in range(16):
            t = tb + s * st + (0.14 * st if s % 2 else 0)                     # swing on the off 16ths
            if t >= dur: break
            L = sec_at(t); g = L['lvl']
            if L['kick'] and (s in (0, 10) or (s == 7 and b % 2 == 1) or (L['kick'] > 1 and s in (3, 14))):
                put(dry, kick(0.95 * g), t, 0, 1); duck[int(t * SR)] = 1
            if L['clap'] and s in (4, 12):
                y = clap(0.46 * g); put(dry, y, t + 0.004, 0, 1); put(send, y * 0.5, t)
            h = L['hat']
            if h and ((h >= 16) or (h == 8 and s % 2 == 0) or (h == 4 and s % 4 == 2)):
                v = (0.55 if s % 4 == 0 else 0.38 if s % 2 == 0 else 0.26) * g * (0.7 if h == 4 else 1)
                put(dry, hat(v), t, -0.35 if s % 4 == 2 else 0.25, 1)
            if L['roll'] and b % 4 == 3 and s in (14, 15):                     # 32nd-note hat roll into the next phrase
                for r in range(2): put(dry, hat(0.3 * g), t + r * st / 2, 0.3, 1)
            if h == 8 and s == 14 and b % 2 == 0:
                put(dry, hat(0.3 * g, True), t, -0.2, 1)
            # keys
            ms = [root3 + iv for iv in voic]
            if L['keys'] == 'stab':
                for (ss, ln, v) in STAB:
                    if s == ss:
                        y = epiano(ms, ln * st, 0.72 * v * g); put(dry, y, t, -0.15, 1); put(dry, y * 0.6, t + 0.013, 0.6, 1); put(send, y * 0.6, t)
            elif s == 0:
                y = epiano(ms, bar * 0.95, 0.62 * g)
                if L['keys'] == 'lp': put(lpbus, y, t)
                else: put(dry, y, t, -0.1, 1); put(send, y * 0.7, t)
            # bass
            if L['bass']:
                if L['keys'] == 'stab':
                    for (ss, ln, v) in BASSR:
                        if s == ss: put(dry, bass(root2 + bo, ln * st, 0.62 * v * g), t, 0, 1)
                elif s == 0:
                    put(dry, bass(root2 + bo, bar * 0.92, 0.5 * g), t, 0, 1)
            if L['pad'] and s == 0:
                y = pad([root3 + iv for iv in voic[:3]], bar, 0.28 * L['pad'] * g); put(dry, y, t, 0, 1); put(send, y * 0.5, t)
            if L['lead']:
                for (ss, iv, ln) in LEAD[b % 2]:
                    if s == ss:
                        y = bell(root4 + iv, ln * st, 0.32 * g); put(dry, y, t, 0.1, 1); put(send, y * 0.9, t)
    # the tension drop: low-passed keys
    lpb = _lp(lpbus, 650, 2) * 1.4
    dry[:, 0] += lpb; dry[:, 1] += lpb
    # kick sidechain on everything but the drums is approximated on the whole bus: a gentle pump
    k = np.zeros(n); idx = np.nonzero(duck)[0]
    pump = 1 - 0.32 * np.exp(-_t(0.3) * 14)
    gain = np.ones(n)
    for i in idx:
        m = min(len(pump), n - i); gain[i:i + m] = np.minimum(gain[i:i + m], pump[:m])
    # reverb send: exponentially decaying filtered noise, 1.8 s
    ir_t = _t(1.8); ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.2); ir = _lp(ir, 5000); ir /= np.sqrt(np.sum(ir ** 2)) * 3.2
    wet = signal.fftconvolve(send, ir)[:n]
    wetL, wetR = wet, np.roll(wet, int(0.017 * SR))
    out = dry.copy(); out[:, 0] += wetL * 0.9; out[:, 1] += wetR * 0.9
    out[:, 0] *= 0.6 + 0.4 * gain; out[:, 1] *= 0.6 + 0.4 * gain
    # vinyl: soft crackle and hiss, warm top
    cr = (rng.random(n) < 7 / SR) * rng.standard_normal(n) * 0.25; cr = _hp(cr, 1500) + _bp(rng.standard_normal(n), 3000, 9000) * 0.004
    out[:, 0] += cr; out[:, 1] += np.roll(cr, 37)
    out = _lp(out, 11000, 2)
    out = np.tanh(out * 1.2) / 1.2
    out = out[: int(dur * SR)]
    play = np.abs(out).mean(1) > 1e-4
    rms = np.sqrt(np.mean(out[play] ** 2)) if play.any() else 1.0
    return out * (10 ** (-18 / 20) / max(rms, 1e-9))


if __name__ == '__main__':
    import subprocess, sys
    spec = {'bpm': 92, 'key': 'D', 'sections': [[0, 'hook'], [8, 'build'], [16, 'silence'], [19, 'sad'], [27, 'battle'], [35, 'end']]}
    y = groove(spec, 42.0)
    pcm = (np.clip(y * 2.2, -1, 1) * 32767).astype('<i2')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[1] if len(sys.argv) > 1 else '/tmp/groove_demo.wav'], input=pcm.tobytes(), check=True)
    print('demo written')
