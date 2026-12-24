S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'silence'], [round(END(1) + 0.1, 2), 'battle'], [S(4), 'build'], [S(5), 'hook'], [round(tF, 2), 'build'], [S(7), 'silence'], [S(8), 'sad'], [round(T[9] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '12:20 AM'], [D, '12:41 AM']])
assert TB23 + 0.6 < T[5], ('the tower needs time before take 5', TB23, T[5])
assert tc + 0.5 < T[7] - 0.06, ('the clue must end before the cut', tc, T[7])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 19 · The Ghost', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 19, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 23, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 467], [round(tX, 2), 467], [round(tX + 1.2, 2), 756]], 'clock': CLOCK,
            'villagers': [[0, 27], [round(TB22, 2), 27], [round(TB22 + 0.05, 2), 28], [round(TB23, 2), 28], [round(TB23 + 0.05, 2), 29]],
            'houses': [[0, 21], [round(TB22, 2), 21], [round(TB22 + 0.05, 2), 22], [round(TB23, 2), 22], [round(TB23 + 0.05, 2), 23]], 'dragon': [[0, 81]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB22 + 0.05, 2), 'text': '+1', 'color': '#bfe0ff'}, {'t0': round(TB22 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(TB23 + 0.05, 2), 'text': '+1', 'color': '#c9a6ff'}, {'t0': round(TB23 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(tX + 0.1, 2), 'text': '+289 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('ghost', round(TB22, 2), 'tower', round(TB23, 2), 'xp', round(tX, 2), 'key to Zero', round(tK, 2), 'clue', round(tc, 2))
