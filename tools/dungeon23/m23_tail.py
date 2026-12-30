MUS = [[0, 'hook'], [S(2), 'build'], [round(tCut - 0.3, 2), 'silence'], [round(tBk, 2), 'battle'], [S(3), 'build'], [S(4), 'battle'], [S(5), 'build'], [round(tDs, 2), 'battle'], [S(13), 'silence'], [S(14), 'build'], [round(tCl, 2), 'battle'], [round(tD4, 2), 'silence'],
       [S(15), 'sad'], [round(tThr, 2), 'build'], [S(16), 'sad'], [round(tRw, 2), 'battle'], [round(tRe, 2), 'silence'], [S(17), 'hook'], [S(18), 'sad'], [round(t18c, 2), 'build'], [S(19), 'hook'], [round(T[20] - 0.05, 2), 'end']]
caps.sort(key=lambda c_: c_['t0'])
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = [[0, '11:52 PM'], [round(T[4], 2), '11:53 PM'], [round(tDs, 2), '11:54 PM'], [round(T[6], 2), '11:55 PM'], [round(T[8], 2), '11:56 PM'], [round(T[10], 2), '11:57 PM'], [round(T[12], 2), '11:58 PM'], [round(T[14], 2), '11:59 PM'],
         [round(tMid - 0.02, 3), '11:59 PM'], [round(tMid, 4), '12:00 AM'], [round(tRw, 4), '12:00 AM'], [round(tRw + 0.03, 3), '11:59 PM'], [round(tRe - 0.05, 3), '11:52 PM'], [round(T[18], 2), '11:52 PM'], [round(T[19], 2), '11:53 PM'], [D, '11:54 PM']]
assert all(a_[0] < b_[0] for a_, b_ in zip(CLOCK, CLOCK[1:])), 'clock keys out of order'
assert tGone < T[3] - 0.06, ('the barrier must be gone before the next line', tGone, T[3])
assert tFe < T[6] - 0.06, ('the knights must be down before the next line', tFe, T[6])
assert tMid + 0.8 < T[15] - 0.06, ('a held breath after midnight', tMid, T[15])
assert tOpn + 0.4 < T[16] - 0.06, ('the seal must be open before the next line', tOpn, T[16])
assert tRe - tRw > 3.2, ('the rewind', tRw, tRe)
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
kR0, kR1 = rT['dash']
ep = {
    'name': 'Infinite Dungeon · Day 23 · Reality', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': round(tHud, 2), 'to': D, 'day': 23, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'boxWord': 'HERE', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 1140], [round(tX, 2), 1140], [round(tX + 1.2, 2), 1219]], 'clock': CLOCK,
            'villagers': [[0, 29], [round(tK30 - 0.2, 2), 29], [round(tK30, 2), 59], [round(tFe - 0.3, 2), 59], [round(tFe - 0.1, 2), 29], [round(kR0, 2), 29], [round(kR1, 2), 59]],
            'houses': [[0, 25]], 'dragon': [[0, 0]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tK30, 2), 'text': '+30', 'color': '#c9a6ff'}, {'t0': round(tFe - 0.25, 2), 'text': '-30', 'color': '#ff6a6a'}, {'t0': round(kR1 - 0.05, 2), 'text': '+30', 'color': '#c9a6ff'}, {'t0': round(tX + 0.1, 2), 'text': '+79 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfxDuck': 0.7, 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('hook hit', tHk, '· cut', round(tCut, 2), '· break', round(tBk, 2), '-', round(tGone, 2), '· 30 knights', tK30, '· dash', round(tDs, 2), '· fall', round(tFall, 2), '-', round(tFe, 2), '· clash', round(tCl, 2), '· duel', tD1, tD2, tD3, tD4, tD5, '· midnight', round(tMid, 2),
      '· throw', round(tThr, 2), '· clue', round(tClue, 2), '-', round(tK3, 2), '· open', tOpn, '· write', tWr, '-', tWe, '· rewind', round(tRw, 2), '-', tRe)
print('rewind', {k_: v_ for k_, v_ in rT.items()})
