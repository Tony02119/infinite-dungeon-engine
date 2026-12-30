#!/bin/bash
# Day 23 sound: the Day 12 mixer (no ambience, the CC0 SFX Kit), then a gentle compressor + limiter, then finalize at -14 LUFS.
set -e; cd "$(dirname "$0")/../.."
python3 -I tools/dungeon23/sound23.py episodes/dungeon23/episode.json out/dungeon23/mix.wav episodes/dungeon23
ffmpeg -v error -y -i out/dungeon23/mix.wav -af "acompressor=threshold=-20dB:ratio=3:attack=4:release=150:makeup=5dB,alimiter=limit=0.70:attack=2:release=80:level=false" -ar 48000 out/dungeon23/mix_lim.wav
python3 -I tools/dungeon12/finalize12.py out/dungeon23/video.mp4 out/dungeon23/mix_lim.wav out/dungeon23/infinite-dungeon-day23.mp4
