
S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'silence'], [END(3) + 1.0, 'build'], [S(4), 'hook'], [S(9), 'build'], [END(9) + 0.9, 'battle'], [T[10] - 1.1, 'silence'], [S(15), 'build'], [END(17) + 0.1, 'hook'],
       [S(19), 'sad'], [END(19) + 0.45, 'battle'], [S(21), 'silence'], [END(22) + 0.1, 'battle'], [S(23), 'silence'], [S(24), 'end']]
AMB = [[0, 'resto'], [END(3) + 1.0, 'room'], [W(4, 7) - 0.06, 'resto'], [S(5), 'dungeon'], [S(6), 'room'], [S(9), 'resto'], [END(9) + 3.2, 'city'], [T[10] - 1.1, 'resto'],
       [S(19), 'room'], [W(19, 5) - 0.06, 'dungeon'], [S(23), 'room'], [S(24), 'dungeon']]
for cd in cards:                                                                       # no caption under a freeze-frame card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:58 PM'], [D, '11:59 PM']])
txp = round(W(6, 3), 2); thh = round(END(19) + 0.6, 2)
ep = {
    'name': 'Infinite Dungeon · Day 12 · The Reopening', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 12, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 13, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 144], [txp, 144], [txp + 0.05, 153]], 'clock': CLOCK,
            'villagers': [[0, 20], [thh, 20], [thh + 0.05, 21]], 'houses': [[0, 13]], 'dragon': [[0, 88]], 'rules': [[0, 4]],
            'deltas': [{'t0': thh + 0.05, 'text': '+1', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE}   # no ambience (Tony, 10 Dec),
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in KS: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
