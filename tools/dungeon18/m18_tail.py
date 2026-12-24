S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'silence'], [round(END(1) + 0.1, 2), 'hook'], [S(3), 'build'], [S(4), 'hook'], [S(6), 'silence'], [round(tUp - 0.05, 2), 'battle'], [S(9), 'silence'], [S(10), 'sad'], [round(T[11] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '12:00 AM'], [D, '12:19 AM']])
assert TB21 + 0.5 < T[4], ('the dragon needs time before take 4', TB21, T[4])
assert tDv + 1.0 < T[8], ('the worm must dive before take 8', tDv, T[8])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 18 · The Worm', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 18, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 21, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 170], [round(tX, 2), 170], [round(tX + 1.2, 2), 467]], 'clock': CLOCK,
            'villagers': [[0, 25], [round(TB20, 2), 25], [round(TB20 + 0.05, 2), 26], [round(TB21, 2), 26], [round(TB21 + 0.05, 2), 27]],
            'houses': [[0, 19], [round(TB20, 2), 19], [round(TB20 + 0.05, 2), 20], [round(TB21, 2), 20], [round(TB21 + 0.05, 2), 21]], 'dragon': [[0, 82]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB20 + 0.05, 2), 'text': '+1', 'color': '#ffb0a0'}, {'t0': round(TB20 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(TB21 + 0.05, 2), 'text': '+1', 'color': '#ffd43b'}, {'t0': round(TB21 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(tX + 0.1, 2), 'text': '+297 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('worm', round(TB20, 2), 'dragon', round(TB21, 2), 'xp', round(tX, 2), 'eat', round(tDv, 2), 'clue', round(tc, 2))
