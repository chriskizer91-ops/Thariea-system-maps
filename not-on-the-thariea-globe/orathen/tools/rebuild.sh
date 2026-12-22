#!/bin/sh
# Remakes Orathen from source/ to playable/. Run inside this tools folder. Needs python3 (numpy, opencv, scipy, pillow) and gcc.
set -e
mkdir -p tiles
python3 extract.py ../source/Orathen-Atlas.html        # full-quality map tiles out of the atlas
python3 load.py                                        # join them
gcc -O3 -shared -fPIC flood.c -o flood.so -lm
python3 shape.py                                       # round the outline
python3 finish.py                                      # rivers, lakes, seabed, engine pictures
cp out/engine-height.png out/engine-kinds.png out/preview.png out/stats.json ..
T=../../../tools; E=../../../playable/Aethermoor-Tidemark.html
python3 $T/build.py $E ../engine-height.png ../engine-kinds.png base.html "Orathen" "Orathen"
python3 build_wide.py base.html orathen.json ../playable/Orathen-Tidemark.html
rm -rf tiles out src.npz mid.npz final.npz flood.so base.html __pycache__
