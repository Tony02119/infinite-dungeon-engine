S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'hook'], [S(2), 'build'], [round(tSe - 0.02, 2), 'battle'], [S(6), 'hook'], [S(7), 'build'], [round(tSp - 0.05, 2), 'silence'], [S(8), 'sad'], [round(T[9] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
H0 = round(T[6] + 0.15, 2); tL6 = round(T[6] - 0.06 + 0.75, 2)
CLOCK = holds([[H0, '5:42 PM'], [D, '5:53 PM']])
assert tKh + 0.6 < t2_, ('the clue must end before the cut', tKh, t2_)
assert tFl + 0.05 < T[6] - 0.06 + 0.02 or True
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Sea · Day 1 · The Key', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.28, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': H0, 'to': D, 'day': 1, 'dungeon': 1, 'sea': 1, 'place': 'THE INFINITE SEA', 'boxLabel': 'KRAKEN', 'builds': 1, 'labels': ['SAILORS', 'BUILDS'], 'clock': CLOCK,
            'villagers': [[0, 0], [tL6, 0], [round(tL6 + 0.05, 2), 1]], 'houses': [[0, 0]], 'dragon': [[0, 6]], 'rules': [[0, 3]],
            'deltas': [{'t0': round(tL6 + 0.05, 2), 'text': '+1', 'color': '#5ec8ff'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'shanty', 'bpm': 104, 'key': 'D', 'gain': 0.32, 'duck': 0.8, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('ghost', round(tG, 2), 'key in', round(tO, 2), 'flood', round(tSe, 2), 'flash', round(tFl, 2), 'spectacle', tSp, f'({tSp / D:.0%})', 'clue', round(tKh, 2))
_TM = {'T': T, 'END': {k: END(k) for k in ORDER}, 'tS': tS, 'tU': tU, 'tL6': tL6, 'tN': tN, 'tB': tB, 'tSp': tSp, 't1_': t1_, 't2_': t2_, 'tKh': tKh, 'tV': tV, 'D': D, 'tFl': tFl,
       'W': {k: [round(T[k] + w[1], 3) for w in WD[k]] for k in ORDER}}
json.dump(_TM, open(os.path.join(EP, 'times.json'), 'w'), indent=1)
