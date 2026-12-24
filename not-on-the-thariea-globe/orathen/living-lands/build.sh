#!/bin/sh
# Plants the kits on Orathen. Run inside this folder. Needs only python3.
# In:  ../playable/Orathen-Tidemark.html (the bare land) + gardens.js (the planter) + kits/
# Out: ../playable/Orathen-Living-Lands.html
set -e
python3 make.py ../playable/Orathen-Tidemark.html "${1:-../playable/Orathen-Living-Lands.html}" \
 kits/kit-leafy.html kits/kit-meadow.html kits/kit-crag.html kits/kit-desert.html kits/kit-fen.html \
 "kits/example-kit.js:example-life:[3,4,5]:makeKit:false" kits/giant-wrapped.js:pine-giant:3:wrapped:true \
 kits/gap.js:pine-gap:3:makePineKit:true kits/spring.js:pine-spring:3:makePineKit:false
