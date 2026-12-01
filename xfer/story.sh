#!/bin/bash
s=$1; F=/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf
ffmpeg -y -loglevel error -i exports/$s.mp4 -t 20 -vf "drawtext=fontfile=$F:text='full video on my page':fontsize=58:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=24:x=(w-text_w)/2:y=h*0.88:enable='gte(t,12)'" -c:v libx264 -preset veryfast -crf 30 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart xfer/stories/$s.mp4
echo "sha256:$(sha256sum xfer/stories/$s.mp4|cut -c1-64):$PWD/xfer/stories/$s.mp4"
