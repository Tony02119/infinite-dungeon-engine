# Installer le moteur (session neuve ou tâche programmée)

```bash
git clone https://github.com/Tony02119/infinite-dungeon-engine && cd infinite-dungeon-engine
npm install playwright && npx playwright install chromium     # le rendu (engine/render.js)
pip install --break-system-packages numpy scipy pocketsphinx pillow   # son, alignement des voix, couvertures
# facultatif : voix gratuite Kokoro (tools/dungeon19/kokoro19.py) : pip install kokoro-onnx soundfile
python3 engine/build_iw.py                                     # reconstruit engine/iw.js à partir de engine/parts/
```
ffmpeg doit être installé. Le README.md décrit chaque jour (sections « Infinite Dungeon · Jour N ») ; le dernier épisode est le Jour 20 (`tools/dungeon20/`, `tools/make_dungeon20.py`).

## Faire un épisode (Jour N)
1. Copier `tools/dungeon20/` en `tools/dungeonN/` et adapter `takesN.json`, `mN_shots.py`, `mN_body.py`, `mN_tail.py`.
2. Voix ElevenLabs (Adam `IRHApOXLvnW57QJPQH2P`, eleven_v4) : générer, récupérer le MP3 avec `creative_get_generations` (`preview_url`, `curl`), puis `prepN.py <dossier>` et `alignN.py`.
3. `python3 tools/dungeonN/assembleN.py && python3 tools/make_dungeonN.py`, `node engine/render.js check|stills|video …`, `bash tools/dungeonN/mixN.sh`.
4. Vérifier le MP4 à 2 images par seconde avant de l'envoyer. Cible : −15,5 à −14 LUFS, pic ≤ −1 dB.

Les MP4 rendus (`out/`) ne sont pas dans le dépôt.
