MUS = [[0, 'battle'], [round(t1b, 2), 'silence'], [round(t1c, 2), 'battle'], [S(2), 'hook'], [S(3), 'build'], [S(5), 'silence'], [round(tCw, 2), 'battle'], [S(10), 'build'], [round(tEv, 2), 'battle'], [S(11), 'build'], [round(tBk, 2), 'battle'], [S(12), 'build'], [round(tsK, 2), 'battle'],
       [S(14), 'silence'], [round(tRun, 2), 'battle'], [round(tIn, 2), 'silence'], [round(tHs, 2), 'battle'], [round(tHit, 2), 'silence'], [round(tPn, 2), 'battle'], [S(16), 'sad'], [round(tUl, 2), 'battle'], [round(tClue, 2), 'silence'], [S(18), 'sad'], [round(t18w, 2), 'build'], [round(T[19] - 0.05, 2), 'end']]
caps.sort(key=lambda c_: c_['t0'])
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = [[0, '11:53 PM'], [round(T[11] - 0.06, 2), '11:54 PM'], [round(T[13], 2), '11:55 PM'], [round(tIn, 2), '11:56 PM'], [round(T[18], 2), '11:57 PM'], [D, '11:58 PM']]
assert all(a_[0] < b_[0] for a_, b_ in zip(CLOCK, CLOCK[1:])), 'clock keys out of order'
assert tBk + 0.9 < tDs, ('the barrier must be gone before the dash', tBk, tDs)
assert tFl + 1.7 < T[16] - 0.06, ('the roar over the fallen hero', tFl, T[16])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), ('captions overlap', [(a_, b_) for a_, b_ in zip(caps, caps[1:]) if a_['t1'] > b_['t0'] + 0.01])
ep = {
    'name': 'Infinite Dungeon · Day 24 · Evolution', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': round(tHud, 2), 'to': D, 'day': 24, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'boxWord': 'HERE', 'evoName': [[0, 'GOBLIN SHAMAN'], [round(tEv, 2), 'ORC KING']], 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 1219], [round(tX, 2), 1219], [round(tX + 1.2, 2), 1323]], 'clock': CLOCK, 'villagers': [[0, 59]], 'houses': [[0, 25]], 'dragon': [[0, 0]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tX + 0.1, 2), 'text': '+104 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfxDuck': 0.7, 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('wave', round(tCw, 2), '· evolution', round(tEv, 2), '· cut', round(tCut, 2), '· break', round(tBk, 2), '· dash', round(tDs, 2), '· wings', tsK, '· axe', round(tM, 2), '· run', round(tRun, 2), '· space', tOp, '· door', round(tIn, 2), '· out', tOut, '· catch', round(tHit, 2), '· punch', round(tPn, 2), '· falls', round(tFl, 2),
      '· locks', tT1, tT2, '· Minus', tsM, '· clue', round(tClue, 2), '-', tClE)
print('SHOTS', ' '.join(f"{s_['t0']:.2f}" for s_ in shots))
