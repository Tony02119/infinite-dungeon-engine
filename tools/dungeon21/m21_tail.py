MUS = [[0, 'hook'], [S(2), 'build'], [S(4), 'hook'], [S(7), 'silence'], [round(tBr, 2), 'battle'], [S(12), 'build'], [S(13), 'sad'], [S(14), 'hook'], [round(T[15] - 0.05, 2), 'end']]
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:52 PM'], [round(T[7], 2), '11:58 PM'], [round(T[9], 2), '11:59 PM'], [round(T[12], 2), '12:00 AM'], [D, '12:04 AM']])
assert tc + 0.5 < T[13] - 0.06, ('the clue must end before the cut', tc)
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 21 · Minus', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 21, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 869], [round(tX, 2), 869], [round(tX + 1.2, 2), 1031]], 'clock': CLOCK,
            'villagers': [[0, 29]],
            'houses': [[0, 25]], 'dragon': [[0, 3], [round(t2, 2), 3], [round(t2 + 0.05, 2), 2]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tX + 0.1, 2), 'text': '+162 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('hero', round(tLg, 2), 'thief', round(tTh, 2), 'woke', round(tWk, 2), 'hatch', round(tEx, 2), 'burn', round(tB, 2), 'fly', round(tFl, 2), 'clue', round(tc, 2), 'two', round(t2, 2), 'xp', round(tX, 2))
