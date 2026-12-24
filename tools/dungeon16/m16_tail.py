S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'silence'], [round(END(1) + 0.1, 2), 'hook'], [S(3), 'build'], [S(4), 'hook'], [S(6), 'silence'], [round(tSw, 2), 'battle'], [S(8), 'silence'], [S(9), 'hook'],
       [S(11), 'build'], [S(12), 'sad'], [round(T[13] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:                                                                       # no caption under a character card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '12:01 AM'], [D, '12:24 AM']])
assert tEye + 0.5 < T[4], ('the golem needs its eyes before take 4', tEye, T[4])
assert tRk + 0.6 < T[8], ('the hand must be on the lever before take 8', tRk, T[8])
assert tc + 0.5 < T[12] - 0.06, ('the clue must end before the cut', tc, T[12])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 16 · The Test', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 16, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 17, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 170]], 'clock': CLOCK, 'villagers': [[0, 21], [round(TB16, 2), 21], [round(TB16 + 0.05, 2), 22]],
            'houses': [[0, 15], [round(TB16, 2), 15], [round(TB16 + 0.05, 2), 16], [round(TB17, 2), 16], [round(TB17 + 0.05, 2), 17]], 'dragon': [[0, 84]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB16 + 0.05, 2), 'text': '+1', 'color': '#c9a6ff'}, {'t0': round(TB16 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(TB17 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('golem', round(tEye, 2), 'swap', round(tSw, 2), 'let go', round(tL, 2), 'orb', round(tF, 2), 'clue', round(tc, 2))
