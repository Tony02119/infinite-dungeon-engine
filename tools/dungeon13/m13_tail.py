
S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'silence'], [T[2] - 0.3, 'build'], [S(3), 'silence'], [S(5), 'hook'], [S(8), 'battle'], [END(8) + 0.2, 'build'], [S(14), 'silence'], [T3, 'hook'],
       [S(20), 'build'], [S(21), 'sad'], [W(22, 3), 'battle'], [S(24), 'silence'], [S(26), 'end']]
for cd in cards:                                                                       # no caption under a freeze-frame card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:58 PM'], [D, '11:59 PM']])
ep = {
    'name': 'Infinite Dungeon · Day 13 · Exactly Three', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 13, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 13, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 153]], 'clock': CLOCK, 'villagers': [[0, 21]], 'houses': [[0, 13]], 'dragon': [[0, 87]], 'rules': [[0, 4]], 'deltas': []},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in KS: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
