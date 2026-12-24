
S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'silence'], [T[1] + 0.2, 'hook'], [S(2), 'build'], [S(3), 'sad'], [S(4), 'hook'], [round(tA - 0.02, 2), 'battle'], [round(tS + 0.3, 2), 'build'],
       [S(7), 'silence'], [round(tF, 2), 'battle'], [round(e - 0.05, 2), 'silence'], [S(9), 'sad'], [round(W(9, 22) - 0.05, 2), 'end']]
for cd in cards:                                                                       # no caption under a character card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:41 PM'], [round(e, 2), '12:00 AM'], [D, '12:01 AM']])
assert tE + 2.0 < T[6], ('the gate needs more time before take 6', tE, T[6])
assert KN[-1] + 0.3 < T[8], ('the knocks need more time before take 8', KN, T[8])
ep = {
    'name': 'Infinite Dungeon · Day 14 · The Gate', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 14, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 14, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 153]], 'clock': CLOCK, 'villagers': [[0, 21]], 'houses': [[0, 13], [round(TB14, 2), 13], [round(TB14 + 0.05, 2), 14]], 'dragon': [[0, 86]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB14 + 0.05, 2), 'text': '+1', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in KS: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('build', round(tA, 2), 'slam', round(tS, 2), 'dive', round(tF, 2), 'midnight', round(e, 2), 'knocks', KN, 'clue', round(tClue, 2))
