"""Infinite Sea · background music: a sea shanty groove in 6/8 that runs under the whole episode (19 Dec 2026).

Everything is synthesized here (no samples): an accordion (three detuned reeds with a musette tremolo) on the off-beats, a plucked upright bass,
a stomp and a hand clap like a crew on a wooden deck, a shaker, an original fiddle tune, a low drone for the quiet, a short reverb.
One bar grid from t = 0 (6 eighths a bar, bpm = dotted quarters a minute); the sections only switch layers on and off, note by note.
Sections: hook (everything + tune), build (accordion, bass, stomp), battle (hook + toms and a driving bass), silence (a low drone and a slow drum: tension),
sad (sustained accordion, soft bass), end (hook, the tune an octave up at the end).
Progression in D minor (dorian): Dm C Dm Am | Dm F C Dm.

    from shanty import shanty; y = shanty(spec, dur)   # (n, 2) float
"""
import numpy as np
from scipy import signal

SR = 48000
rng = np.random.default_rng(20)
CH = [[50, 53, 57], [48, 52, 55], [50, 53, 57], [45, 48, 52], [50, 53, 57], [53, 57, 60], [48, 52, 55], [50, 53, 57]]       # root triads (midi)
TUNE = [[(74, 2), (69, 1), (65, 2), (69, 1)], [(72, 2), (67, 1), (64, 2), (67, 1)], [(69, 1), (71, 1), (72, 1), (74, 2), (72, 1)], [(69, 3), (64, 3)],
        [(74, 2), (76, 1), (77, 2), (76, 1)], [(77, 1), (76, 1), (74, 1), (72, 2), (69, 1)], [(67, 2), (72, 1), (71, 2), (67, 1)], [(74, 3), (62, 3)]]
LAY = {'hook': dict(acc=1.0, bass=1.0, stomp=1.0, clap=0.8, shk=0.6, lead=0.45, tom=0.0, drone=0.0, pad=0.0),
       'build': dict(acc=0.85, bass=1.0, stomp=0.8, clap=0.5, shk=0.5, lead=0.0, tom=0.0, drone=0.0, pad=0.0),
       'battle': dict(acc=1.0, bass=1.2, stomp=1.2, clap=1.0, shk=1.0, lead=0.8, tom=1.0, drone=0.0, pad=0.0),
       'silence': dict(acc=0.0, bass=0.0, stomp=0.0, clap=0.0, shk=0.0, lead=0.0, tom=0.45, drone=1.0, pad=0.0),
       'sad': dict(acc=0.0, bass=0.35, stomp=0.0, clap=0.0, shk=0.0, lead=0.0, tom=0.0, drone=0.3, pad=1.0),
       'end': dict(acc=1.0, bass=1.0, stomp=1.0, clap=1.0, shk=0.7, lead=1.0, tom=0.3, drone=0.0, pad=0.0)}


def _f(m): return 440.0 * 2 ** ((m - 69) / 12)
def _t(d): return np.arange(max(1, int(d * SR))) / SR
def _lp(x, f, o=2): return signal.sosfilt(signal.butter(o, f, 'low', fs=SR, output='sos'), x)
def _hp(x, f, o=2): return signal.sosfilt(signal.butter(o, f, 'high', fs=SR, output='sos'), x)
def _bp(x, a, b, o=2): return signal.sosfilt(signal.butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def _saw(f, t): return 2 * ((f * t) % 1.0) - 1


def _reed(m, d, swell=0.04):                                                      # an accordion note: three reeds, a musette beat, a bellows swell
    t = _t(d); x = sum(_saw(_f(m) * (1 + c), t) for c in (-0.0035, 0.0, 0.0042)) / 3
    x = _lp(x, 2600) * (0.8 + 0.2 * np.sin(2 * np.pi * 6.2 * t))
    e = np.minimum(1, t / swell) * np.minimum(1, (d - t) / 0.05).clip(0, 1); return x * e


def _pluck(m, d):                                                                 # the upright bass
    t = _t(d); f = _f(m); x = 0.7 * np.sin(2 * np.pi * f * t) + 0.3 * np.sign(np.sin(2 * np.pi * f * t)) * 0.4
    return _lp(x, 900) * np.exp(-t * 5.5) * np.minimum(1, t / 0.004)


def _fiddle(m, d):
    t = _t(d); vib = 1 + 0.006 * np.sin(2 * np.pi * 5.6 * t) * np.minimum(1, t / 0.25); ph = np.cumsum(_f(m) * vib) / SR
    x = 0.6 * (2 * (ph % 1) - 1) + 0.4 * np.sin(2 * np.pi * ph); x = _bp(x, 300, 4200)
    e = np.minimum(1, t / 0.03) * np.exp(-t * 0.6) * np.minimum(1, (d - t) / 0.04).clip(0, 1); return x * e


def _stomp():
    d = 0.32; t = _t(d); x = np.sin(2 * np.pi * (55 + 60 * np.exp(-t * 30)) * t) * np.exp(-t * 14) + 0.35 * _lp(rng.standard_normal(len(t)), 500) * np.exp(-t * 40); return x


def _clap():
    d = 0.22; t = _t(d); n = rng.standard_normal(len(t)); e = np.zeros(len(t))
    for o in (0.0, 0.011, 0.022): e += np.exp(-np.clip(t - o, 0, None) * 60) * (t >= o)
    return _bp(n, 900, 5000) * e * 0.6


def _shk():
    d = 0.08; t = _t(d); return _hp(rng.standard_normal(len(t)), 5000) * np.exp(-t * 70) * 0.4


def _tom(f0=90):
    d = 0.45; t = _t(d); return np.sin(2 * np.pi * (f0 + 40 * np.exp(-t * 18)) * t) * np.exp(-t * 7) + 0.2 * _lp(rng.standard_normal(len(t)), 300) * np.exp(-t * 20)


def shanty(spec, dur):
    bpm = spec.get('bpm', 104); e8 = 60.0 / bpm / 3; bar = 6 * e8; n = int(dur * SR) + SR
    secs = sorted(spec.get('sections', [[0, 'hook']]), key=lambda s: s[0]) + [[dur + 10, None]]
    def lay(t):
        name = 'hook'
        for a, nm in secs:
            if nm is None or a > t + 1e-6: break
            name = nm
        return LAY.get(name, LAY['hook']), name
    dry = np.zeros(n); lead = np.zeros(n); low = np.zeros(n)
    def put(buf, x, t0, g):
        i = int(t0 * SR)
        if g <= 0 or i >= n: return
        j = min(n, i + len(x)); buf[i:j] += x[:j - i] * g
    STOMP, CLAP, SHK = _stomp(), _clap(), _shk()
    nb = int(dur / bar) + 2
    for b in range(nb):
        t0 = b * bar; chord = CH[b % 8]
        for k in range(6):
            tk = t0 + k * e8; L, name = lay(tk)
            if k in (0, 3): put(low, STOMP, tk, 0.55 * L['stomp']); put(low, _pluck(chord[0] - 12 if k == 0 else chord[2] - 12, 0.42), tk, 0.5 * L['bass'])
            if k == 3: put(dry, CLAP, tk, 0.45 * L['clap'])
            put(dry, SHK, tk, (0.25 if k % 3 else 0.4) * L['shk'])
            if k in (1, 2, 4, 5): put(dry, sum(_reed(m + 12, e8 * 0.85) for m in chord) / 3, tk, 0.32 * L['acc'])
            if L['tom'] > 0 and (name == 'battle' or k == 0): put(low, _tom(80 if k < 3 else 100), tk, 0.35 * L['tom'] * (1 if k in (0, 3) else 0.5))
            if name == 'battle' and k in (1, 2, 4, 5): put(low, _pluck(chord[0] - 12, 0.18), tk, 0.25 * L['bass'])
        L, name = lay(t0)
        if L['pad'] > 0: put(dry, sum(_reed(m, bar * 1.02, 0.25) for m in chord) / 3, t0, 0.3 * L['pad'])
        if L['drone'] > 0:
            tt = _t(bar * 1.02); dr = (np.sin(2 * np.pi * _f(38) * tt) + 0.5 * np.sin(2 * np.pi * _f(45) * tt) + 0.25 * _saw(_f(50), tt) * 0.3) * np.minimum(1, tt / 0.3) * np.minimum(1, (bar * 1.02 - tt) / 0.3)
            put(low, _lp(dr, 400), t0, 0.32 * L['drone'])
        if L['lead'] > 0:
            tc = t0; up = 12 if (name == 'end' and (b // 8) % 2 == 1) else 0
            for m, ln in TUNE[b % 8]: put(lead, _fiddle(m + up, ln * e8 * 0.95), tc, 0.3 * L['lead']); tc += ln * e8
    ir_t = _t(1.1); ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 4.5); ir = _lp(ir, 5000); ir /= np.abs(ir).sum() / 6
    wet = signal.fftconvolve(dry + 1.3 * lead, ir)[:n]
    L_ = dry * 0.9 + lead * 0.85 + low + 0.28 * wet; R_ = dry * 0.85 + lead * 0.95 + low + 0.28 * np.roll(wet, int(0.012 * SR))
    y = np.stack([L_, R_], 1)[:int(dur * SR)]
    rms = np.sqrt(np.mean(y ** 2) + 1e-12); y *= 10 ** (-18 / 20) / rms
    return y
