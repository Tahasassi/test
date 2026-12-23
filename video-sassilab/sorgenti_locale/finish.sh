cd /tmp/claude-0/s/681867652213/scratchpad
until [ "$(ls loc/r | grep -c '^0[0-9]*\.exr$')" -ge 372 ]; do sleep 10; done
sleep 5
for g in 0:93 93:186 186:279 279:372; do bv/bin/python loc/words.py $g loc/w 12 100 '' 1 > loc/logw_${g%%:*}.txt 2>&1 & done; wait
bv/bin/python loc/all.py
ffmpeg -v error -y -framerate 24 -i loc/p/%04d.jpg -i final9.wav -vf "scale=out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset medium -crf 19 -maxrate 14M -bufsize 20M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart loc/reel.mp4
ls -la loc/reel.mp4; ls loc/w | wc -l
