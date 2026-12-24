#!/bin/bash
# Infinite Sea Day 1 sound: the Day 12 mixer (no ambience), then a gentle compressor + limiter (the raw mix peaked at -1 dB for -20.4 LUFS), then finalize at -14 LUFS.
set -e; cd "$(dirname "$0")/../.."
python3 -I tools/sea1/sound_sea1.py episodes/sea1/episode.json out/sea1/mix.wav episodes/sea1
ffmpeg -v error -y -i out/sea1/mix.wav -af "acompressor=threshold=-20dB:ratio=3:attack=4:release=150:makeup=5dB,alimiter=limit=0.70:attack=2:release=80:level=false" -ar 48000 out/sea1/mix_lim.wav
python3 -I tools/dungeon12/finalize12.py out/sea1/video.mp4 out/sea1/mix_lim.wav out/sea1/infinite-sea-day1.mp4
