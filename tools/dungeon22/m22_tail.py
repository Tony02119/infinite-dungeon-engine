MUS = [[0, 'hook'], [S(2), 'build'], [S(5), 'hook'], [S(7), 'silence'], [round(tOp, 2), 'battle'], [round(T[9] - 0.05, 2), 'build'], [round(tRel, 2), 'silence'], [S(11), 'build'], [S(12), 'sad'], [S(13), 'hook'], [round(T[14] - 0.05, 2), 'end']]
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:38 PM'], [round(T[5], 2), '11:47 PM'], [round(T[7], 2), '11:55 PM'], [round(T[9], 2), '11:58 PM'], [round(T[12], 2), '11:59 PM'], [round(END(14) + 0.3, 2), '12:00 AM'], [D, '12:00 AM']])
assert tCh < T[8] - 0.06, ('the clue must end before the next line', tCh, T[8])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 22 · The Book', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 22, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 1031], [round(tX, 2), 1031], [round(tX + 1.2, 2), 1140]], 'clock': CLOCK,
            'villagers': [[0, 29]],
            'houses': [[0, 25]], 'dragon': [[0, 2], [round(tOne, 2), 2], [round(tOne + 0.05, 2), 1]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tX + 0.1, 2), 'text': '+109 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('xp', round(tX, 2), 'unlock', round(tU, 2), 'open', round(tOp, 2), 'clue', round(tc, 2), '-', round(tCh, 2), 'cut-in', round(tSoM, 2), 'cast', round(tPut, 2), 'dome', round(tD, 2), 'bow', round(tAnd, 2), 'release', round(tRel, 2), 'flight', round(tFl, 2), 'hit', round(tHit, 2), 'quiet', round(tQ, 2), 'one', round(tOne, 2))
