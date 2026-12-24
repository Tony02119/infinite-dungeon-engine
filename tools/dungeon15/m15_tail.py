
S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'silence'], [T[1] + 0.2, 'hook'], [S(4), 'build'], [S(2), 'hook'], [S(3), 'sad'], [round(tX - 0.1, 2), 'hook'], [S(6), 'silence'], [round(tO - 0.05, 2), 'battle'],
       [round(tG - 0.02, 2), 'silence'], [S(7), 'build'], [round(tF + 0.45, 2), 'silence'], [S(9), 'sad'], [round(T[10] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:                                                                       # no caption under a character card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '9:12 PM'], [round(tG, 2), '11:59 PM'], [D, '12:00 AM']])
assert tAc + 1.5 < T[2], ('the trap needs more time before take 2', tAc, T[2])
assert tH + 0.5 < T[9] - 0.06, ('the clue must end before the cut', tH, T[9])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
assert tSp + 1.0 < T[7], ('the test needs more time before take 7', tSp, T[7])
assert tO + 2.7 < tG, ('the trap door must be shut before the cut', tO, tG)
assert tIn + 0.4 < c8, ('he must be gone before the cut to the cavern', tIn, c8)
assert tF + 0.6 < T[8], ('the fall needs more time before take 8', tF, T[8])
ep = {
    'name': 'Infinite Dungeon · Day 15 · The Acid Trap', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 15, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 15, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 153], [round(tX + 0.1, 2), 153], [round(tX + 1.0, 2), 170]], 'clock': CLOCK, 'villagers': [[0, 21]], 'houses': [[0, 14], [round(TB15, 2), 14], [round(TB15 + 0.05, 2), 15]], 'dragon': [[0, 85]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tX + 0.1, 2), 'text': '+17 XP', 'color': '#8cff9a', 'at': 'xp'}, {'t0': round(TB15 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('xp', round(tX, 2), 'trap done', round(tAc, 2), 'splash', round(tSp, 2), 'portal', round(tIn, 2), 'fall', round(tF, 2), 'mine', round(tM, 2), 'clue', round(tH, 2), 'tiktok vote', round(tG, 2))
