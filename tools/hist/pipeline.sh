#!/bin/bash
# lane A: voice+map+page+audio for each ep ; lane B: render+mux as soon as page+audio ready
cd /home/claude/studio
EPS="h_sheba hist0 h_zero h_crusade h_uni h_aladdin h_mongols h_algebra h_camera h_chess"
laneA(){ for e in $EPS; do
  if [ $e = hist0 ]; then (cd work/hist0 && python3 ../../tools/dialog_voice2.py . && python3 ../../tools/align.py . && python3 build.py && python3 gen_audio.py && python3 ../../tools/iso/sfx.py cues.json sfx.wav && python3 ../../tools/music_maqsum.py voice/timing.json music2.wav 104 && python3 ../../tools/mix_rich.py mix_rich.json final.wav) > /tmp/build-$e.log 2>&1
  else python3 tools/hist/make.py work/$e voice map page audio > /tmp/build-$e.log 2>&1; fi
  echo "$e $?" >> /tmp/laneA.done; done; }
laneB(){ for e in $EPS; do
  while ! grep -q "^$e " /tmp/laneA.done 2>/dev/null; do sleep 10; done
  grep -q "^$e 0" /tmp/laneA.done || { echo "$e SKIP" >> /tmp/laneB.done; continue; }
  tools/render.sh work/$e
  if [ $e = hist0 ]; then ffmpeg -y -loglevel error -i work/hist0/video.mp4 -i work/hist0/final.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest exports/ottoman-coffee.mp4; python3 tools/qa/check_video.py exports/ottoman-coffee.mp4 --script work/hist0/script.txt > /tmp/qa-hist0.log 2>&1
  else python3 tools/hist/make.py work/$e mux > /tmp/qa-$e.log 2>&1; fi
  echo "$e $?" >> /tmp/laneB.done; done; }
rm -f /tmp/laneA.done /tmp/laneB.done
laneA & laneB & wait
