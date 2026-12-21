# 4. Turning map pictures into a playable .html land

The finished playable files are in [`playable/`](../playable), one .html per land, 36 to 48 MB each.
`playable/Aethermoor-Tidemark.html` is also the **engine file** that every new land is built from.

To play one on a phone: open the file's page on GitHub, tap the download button, then open the .html in Chrome.

## The steps

Run these from the repo folder. Needs Python 3 with `pillow`, `numpy` and `scipy`, and for photos
`playwright` plus Chrome.

```bash
# 1. Pictures from the image AI -> engine pictures (+ a report)
python3 tools/convert.py source-kinds.png source-height.png lands/land-6 land6
#    gives land6-terrain-height.png, land6-terrain-kinds.png, land6-report.json

# 2. (optional) salt map -> engine salt picture
python3 tools/salt.py source-salt.png source-kinds.png lands/land-6/land6-terrain-kinds.png lands/land-6/engine-salt.png

# 3. Make river mouths tidal (sea level). Pass the salt picture if there is one.
python3 tools/tidal.py lands/land-6/land6-terrain-height.png lands/land-6/land6-terrain-kinds.png [lands/land-6/engine-salt.png]

# 4. A coloured preview to look at
python3 tools/preview.py lands/land-6/land6-terrain-height.png lands/land-6/land6-terrain-kinds.png lands/land-6/preview.png

# 5. Build the playable file from Tidemark
python3 tools/build.py playable/Aethermoor-Tidemark.html lands/land-6/land6-terrain-height.png lands/land-6/land6-terrain-kinds.png Thariea-Land-6.html "Thariea · Land 6" "Thariea"

# 6. (optional) put the salt layer in it
python3 tools/addsalt.py Thariea-Land-6.html lands/land-6/engine-salt.png

# 7. Test it: count waterfalls and photograph the overview and the 3 biggest falls
python3 tools/shoot.py "$PWD/Thariea-Land-6.html" shots/
```

## What build.py does

- Swaps the two map pictures embedded in Tidemark (they are the two `decode('iVBORw0KGgo…')` strings inside
  `terrainData`, height first, then kinds).
- Removes the scripts that belong only to Aethermoor: places, Coven place models, buildings and building layers,
  the original town meshes, map-only settlements, walking paintings, sightlines, and the two-ages switch.
- Changes the page title and loading text, and changes the corner name "Aethermoor" to "Thariea".

The kinds of ground, trees, plants, water, waterfalls, weather and the zoom all keep working, because they
come from the two pictures.

## After building: re-aim "The high falls"

The spot list keeps Aethermoor's camera positions. On each new land, "The high falls" was re-aimed by replacing
`['The high falls','White water on a wooded hillside',[10630,22821,82,-.14,.20]]` with a pose that
`shoot.py` writes to `waterfall-poses.json`.

## Camera tips (for screenshots and spots)

- `AETHER.view(x, z, height, pitch, yaw)` puts the camera **at** point (x, z), `height` metres above the ground,
  looking along `yaw`. It does not orbit around the point.
- To see a waterfall, stand about 170 m downstream and look back up: position `(x + 170·dx, z + 170·dz)`,
  height 45 m, pitch −0.08, yaw `atan2(dx, dz)`. `dx`/`dz` come from `AETHER.use('water').drops`.
- `AETHER.falls.count` is the number of waterfalls. `AETHER.coast14.tidal` marks tidal squares.
- The headless test browser can't measure frame rate. Only a real phone can.

## The playable files (Dec 21, 2026)

| Land | File in `playable/` | Name it had in chat | Waterfalls | Notes |
|---|---|---|---:|---|
| Aethermoor | Aethermoor-Tidemark.html | same | 32 | the original continent, with its towns and both ages |
| 1 | Thariea-Land-1-Tidemark.html | Thariea-New-Continent-Tidemark.html | 90 | river mouths not tidal yet; corner still says Aethermoor |
| 2 | Thariea-Land-2-Tidemark.html | Thariea-Continent-2-Tidemark.html | 78 | river mouths not tidal yet |
| 3 | Thariea-Land-3-Tidemark.html | Thariea-Continent-3-Tidemark.html | 72 | river mouths not tidal yet |
| 4 | Thariea-Land-4-Tidemark.html | Thariea-Continent-4-Tidemark.html | 45 | river mouths not tidal yet |
| 5 | Thariea-Land-5-Tidemark.html | Thariea-Continent-5-Tidemark.html | 78 | tidal marsh from salt map, salt layer built in |

GitHub refuses any single file over 100 MB, so keep each playable file under that.
