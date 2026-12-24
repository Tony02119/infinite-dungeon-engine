"""Infinite Dungeon · training kit: one 1-second shot per design picture (the cast alone on a transparent background, the props, clean
plates of the world without HUD or captions). Writes episodes/dungeon2/kit.json and kit_names.json (name of the still of each shot).
python3 -I tools/make_kit_dungeon.py && node engine/render.js stills episodes/dungeon2/kit.json out/kit/raw $(python3 -I tools/make_kit_dungeon.py --times)
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import at as PAT
E2 = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon2', 'episode.json')))
C30, S30 = 0.8660254, 0.5
def A(X, Y, Z, sx, sy, IS):
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + q) / 2, 3), round(Y - Z - (q - p) / 2, 3)]
SH = []
def shot(name, aim, IS, st, IS1=None):
    c = A(*aim[:5], IS); SH.append((name, {'cam': [[0, c[0], c[1], IS], [1, c[0], c[1], IS1 or IS, 'linear']], 'set': st}))
# ------------------------------------------------------------------ the cast, alone (transparent), all at the same scale
def cast(name, items, IS=200, aimz=0.62, sx=270): shot(name, (0, 0, aimz, sx, 500), IS, {'dg': 1, 'dgSheet': 1, 'sheetCast': items})
Z = lambda **o: [dict(dict(c='zero', x=0, y=0, z=0, glow=1), **o)]
cast('perso_zero_neutre', Z(ears=0.3))
cast('perso_zero_sourire', Z(mouth=2, ears=1, wig=1))
cast('perso_zero_peur', Z(fear=1, mouth=3, ears=-0.6, wide=1))
cast('perso_zero_pioche', Z(pick=1, sw=0.32, mouth=2, ears=0.8))
cast('perso_zero_piece', Z(coin=1, mouth=2, ears=0.8))
cast('perso_zero_casque', Z(hat=1, mouth=2))
cast('perso_zero_course', Z(run=1, ph=1.1, ears=-0.3))
cast('perso_zero_dort', Z(sit=1, blink=1, glow=0))
cast('perso_zero_vers_gauche', Z(f=-1, mouth=2, ears=0.6, look=-1))
S_ = lambda **o: [dict(c='skel', x=0, y=0, z=0, **o)]
cast('perso_squelette_debout', S_(rise=1))
cast('perso_squelette_marche', S_(rise=1, walk=1, ph=1.2))
cast('perso_squelette_porteur', S_(rise=1, walk=1, ph=0.6, carry=1, nosword=1))
cast('perso_squelette_patrouille', S_(rise=1, flare=1))
cast('perso_squelette_se_leve', S_(rise=0.3))
T_ = lambda **o: [dict(c='thief', x=0, y=0, z=0, **o)]
cast('perso_voleur_furtif', T_(sneak=1, ph=0.9))
cast('perso_voleur_course', T_(run=1, fear=1, ph=1.3, f=-1))
cast('perso_voleur_piece', T_(sneak=1, coin=1, look=1))
for k in ('knight', 'archer', 'mage'):
    nm = {'knight': 'chevalier', 'archer': 'archer', 'mage': 'mage'}[k]
    cast(f'perso_heros_{nm}', [dict(c=k, x=0, y=0, z=0)], IS=175, aimz=0.75)
    cast(f'perso_heros_{nm}_attaque', [dict(c=k, x=0, y=0, z=0, atk=0.5)], IS=175, aimz=0.75, sx=150 if k == 'mage' else 190)
# ------------------------------------------------------------------ the props (transparent)
cast('objet_charrette_pleine', [dict(c='cart', x=0, y=0, yaw=0.35, gold=1, sd=2)], IS=105, aimz=0.7)
cast('objet_charrette_vide', [dict(c='cart', x=0, y=0, yaw=0.35, gold=0, sd=2)], IS=105, aimz=0.7)
cast('objet_tas_d_or', [dict(c='heap', x=0, y=0, r=1.4, h=1.2, sd=3)], IS=105, aimz=0.5)
cast('objet_coffre', [dict(c='chest', x=0, y=0, sd=4)], IS=170, aimz=0.4)
cast('objet_cape_du_voleur', [dict(c='cloak', x=0, y=0, coin=1)], IS=170, aimz=0.0, sx=230)
# ------------------------------------------------------------------ the world (clean plates, no HUD, no captions)
DGB = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1, dgZB=-100, sk=1, skHide=1, dgShield=1, tilt23=1.0, dgPhase=0.12, fg23='dust', fgn23=0.5)
BUILT = dict(dgDoor=1, dgStair=1, dgVault=1)
FULL = dict(BUILT, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.5, dgCoin1=1)
ZHEAP = dict(zx=-9.5, zy=-4.6, zz=-80.0, zmouth=2, zears=0.8)
def W_(*ds, **o):
    d = dict(DGB)
    for x in ds: d.update(x)
    d.update(o); return d
shot('decor_donjon_entier_nuit', (0, 0, -6, 270, 300, 5.9), 5.9, W_(FULL, ZHEAP, tilt23=2.2))
shot('decor_donjon_jour1', (0, 0, -6, 270, 330, 6.2), 6.2, W_(dgZB=-88, dgGold=1, zx=-5.75, zy=-2.9, zz=-61.0, tilt23=2.2))
shot('decor_montagne_grotte_nuit', (-11.5, -11.5, 0, 270, 640, 8.0), 8.0, W_(FULL, tilt23=2.2))
shot('decor_entree_grotte', (-10.6, -10.6, 1.4, 270, 520, 34), 34, W_(FULL))
shot('decor_tunnel_spirale', (0, 0, -30, 270, 470, 12.5), 12.5, W_(FULL, tilt23=1.6))
p = PAT(60); shot('decor_spire_detail', (p[0], p[1], p[2] + 0.8, 270, 500, 44), 44, W_(FULL))
shot('decor_salle_du_coeur', (-2.3, -3.3, -62.5, 270, 520, 34), 34, W_(dgGold=1, zx=-5.75, zy=-2.9, zz=-61.0, zmouth=2, zears=0.6))
shot('decor_coeur_gros_plan', (-2.3, -3.3, -60.3, 270, 470, 82), 82, W_(FULL))
shot('decor_porte_et_escalier', (-2.2, -9.6, -67.5, 270, 540, 40), 40, W_(FULL))
shot('decor_salle_tresor_vide', (-8, -4.5, -80, 270, 560, 22), 22, W_(BUILT, dgEngrA=0, dgGold=1))
shot('decor_salle_tresor_pleine', (-8, -4.5, -80, 270, 560, 22), 22, W_(FULL, ZHEAP))
shot('decor_chantier_1_creusement', (-6, -5, -76, 270, 520, 20), 20, W_(dgDoor=1, dgStair=1, dgVault=0.3, zx=-4.0, zy=-6.2, zz=-83, zpick=1, zsw=0.3, zf=1))
shot('decor_chantier_2_murs', (-6, -5, -76, 270, 520, 20), 20, W_(dgDoor=1, dgStair=1, dgVault=0.7, zx=-4.0, zy=-6.2, zz=-83, zpick=1, zsw=0.6, zf=1))
shot('decor_chantier_3_feux', (-6, -5, -76, 270, 520, 20), 20, W_(dgDoor=1, dgStair=1, dgVault=0.96, zx=-4.0, zy=-6.2, zz=-83, zpick=1, zsw=0.9, zf=1))
shot('decor_gravure_22990', (-17, -4.0, -77.2, 270, 470, 34), 34, W_(FULL, dgEngr=1))
shot('decor_aube_charrettes', (-10.5, -8.5, 0, 270, 620, 14), 14, W_(BUILT, dgGold=1, dgDawn=1, dgCarts=1, dgCartGold=1, dgTorch=0.7, tilt23=1.6))
shot('decor_emplacements_de_construction', (0, 0, -30, 270, 470, 11.2), 11.2, W_(FULL, dgGhost=10, dgGmax=10, dgQ=1, tilt23=2.2))
shot('decor_heros_legendaire', (0, 0, 0, 270, 480, 1.15), 1.15, dict(dg=1, dgVista=1, lgGlow=1, lgEyes=1, tilt23=0, fg23='dust', fgn23=0.5))
shot('decor_piece_numero_1', (0, 0, 0, 270, 480, 1.0), 1.0, dict(dg=1, coinCU=1, tilt23=0))
names = [n for n, _ in SH]
if '--times' in sys.argv: print(' '.join(f'{i + 0.5:.2f}' for i in range(len(SH)))); sys.exit()
shots = []
for i, (n, s) in enumerate(SH):
    if n in ('decor_heros_legendaire', 'decor_piece_numero_1'): s['cam'] = [[0, 0, 0, s['cam'][0][3]], [1, 0, 0, s['cam'][0][3], 'linear']]
    shots.append({'t0': i, 't1': i + 1, 'cam': s['cam'], 'set': s['set'], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0})
ep = {'name': 'Infinite Dungeon · training kit', 'duration': len(SH), 'fps': 30, 'night': 0, 'vignette': 0, 'kinetic': 1, 'data': E2['data'], 'set': E2['set'],
      'shots': shots, 'captions': [], 'cards': [], 'flashes': [], 'audio': {'music': {'bpm': 104, 'key': 'C', 'sections': [[0, 'calm']]}, 'sfx': [], 'voice': []}}
json.dump(ep, open(os.path.join(ROOT, 'episodes', 'dungeon2', 'kit.json'), 'w'))
json.dump(names, open(os.path.join(ROOT, 'episodes', 'dungeon2', 'kit_names.json'), 'w'))
print(len(SH), 'pictures')
