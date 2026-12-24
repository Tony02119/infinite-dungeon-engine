S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'silence'], [round(END(1) + 0.1, 2), 'hook'], [S(3), 'build'], [S(4), 'hook'], [S(6), 'build'], [S(8), 'battle'], [S(9), 'silence'], [S(10), 'battle'], [S(11), 'sad'], [round(T[12] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:                                                                       # no caption under a character card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '10:41 PM'], [D, '11:04 PM']])
assert TB19 + 0.4 < T[4], ('the witch needs her eyes before take 4', TB19, T[4])
assert tR2 + 0.5 < c, ('the clue must end before the cut', tR2, c)
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 17 · The March', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 17, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 19, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 170]], 'clock': CLOCK,
            'villagers': [[0, 22], [round(TB18, 2), 22], [round(TB18 + 0.05, 2), 23], [round(TB19, 2), 23], [round(TB19 + 0.05, 2), 24], [round(TSK, 2), 24], [round(TSK + 0.05, 2), 25]],
            'houses': [[0, 17], [round(TB18, 2), 17], [round(TB18 + 0.05, 2), 18], [round(TB19, 2), 18], [round(TB19 + 0.05, 2), 19]], 'dragon': [[0, 83]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB18 + 0.05, 2), 'text': '+1', 'color': '#8cffd8'}, {'t0': round(TB18 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(TB19 + 0.05, 2), 'text': '+1', 'color': '#ff6a7a'}, {'t0': round(TB19 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(TSK + 0.05, 2), 'text': '+1', 'color': '#8cff9a'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('hydra', round(TB18, 2), 'witch', round(TB19, 2), 'skeleton', round(TSK, 2), 'march', round(T[8], 2), 'clue', round(tR2, 2))
