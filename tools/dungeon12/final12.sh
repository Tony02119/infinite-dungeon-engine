#!/bin/bash
# usage: final12.sh <new take-6 mp3>  -> out/dungeon12/infinite-dungeon-day12.mp4 + QC sheets
set -e
cd /home/claude/d8/iw-engine
cp "$1" /tmp/t12/mp3/take6_new.mp3
python3 -c "import json; m=json.load(open('/tmp/t12/id/map.json')); m['6']='take6_new.mp3'; json.dump(m, open('/tmp/t12/id/map.json','w'))"
python3 -I tools/dungeon12/prep12.py /tmp/t12/mp3 /tmp/t12/id/map.json | grep "take  6"
python3 -I tools/dungeon12/align12.py episodes/dungeon12/voice | grep "^6 "
python3 /tmp/t12/assemble12.py >/dev/null && python3 -I tools/make_dungeon12.py | head -1
node engine/render.js check episodes/dungeon12/episode.json | tail -1
node engine/render.js video episodes/dungeon12/episode.json out/dungeon12/video.mp4 2 | tail -1
python3 -I tools/dungeon12/sound12.py episodes/dungeon12/episode.json out/dungeon12/mix.wav episodes/dungeon12 | tail -1
python3 -I tools/dungeon12/finalize12.py out/dungeon12/video.mp4 out/dungeon12/mix.wav out/dungeon12/infinite-dungeon-day12.mp4 | tail -3
rm -f /tmp/t12/qc3_*.png; ffmpeg -v error -i out/dungeon12/infinite-dungeon-day12.mp4 -vf "fps=2,scale=200:-1,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=9x3" /tmp/t12/qc3_%02d.png
ls /tmp/t12/qc3_*.png | wc -l
