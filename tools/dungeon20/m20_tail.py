MUS = [[0, 'hook'], [S(2), 'build'], [S(5), 'silence'], [S(6), 'hook'], [S(7), 'build'], [S(9), 'hook'], [S(10), 'battle'], [S(12), 'silence'], [S(13), 'battle'], [round(tQ, 2), 'silence'], [S(14), 'sad'], [S(18), 'hook'], [S(15), 'build'], [round(T[17] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:41 PM'], [round(T[9], 2), '11:59 PM'], [round(T[13], 2), '11:59 PM'], [round(T[13] + 0.4, 2), '12:00 AM'], [D, '12:06 AM']])
assert tc + 0.5 < tQ, ('the clue must end before the cut', tc, tQ)
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 20 · The Bell', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 20, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 756], [round(tX, 2), 756], [round(tX + 1.2, 2), 869]], 'clock': CLOCK,
            'villagers': [[0, 29]],
            'houses': [[0, 23], [round(TB24, 2), 23], [round(TB24 + 0.05, 2), 24], [round(TB25, 2), 24], [round(TB25 + 0.05, 2), 25]], 'dragon': [[0, 80], [round(t3, 2), 80], [round(t3 + 0.05, 2), 3]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB24 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'}, {'t0': round(TB25 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(tX + 0.1, 2), 'text': '+113 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('hero', round(tLg, 2), round(t3, 2), 'bell', round(TB24, 2), 'incubator', round(TB25, 2), 'egg', round(tE, 2), 'xp', round(tX, 2), 'guards', round(tH, 2), 'ring', round(tR, 2), 'clue', round(tc, 2), 'crack', round(tCr, 2))
