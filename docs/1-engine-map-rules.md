# 1. The engine's map rules

Every land in this repo is read by the same engine: the Aethermoor engine, newest version **Tidemark**
(`Aethermoor-Tidemark.html`). The engine reads **two small pictures**, plus an optional third one.
Every hill, river, lake, forest, waterfall and beach it draws comes from these.

## Size

| | |
|---|---|
| Grid | **1152 × 768 pixels** (3 wide : 2 tall) |
| One pixel | **40 m × 40 m** of ground |
| Whole map | **46,080 m × 30,720 m** (46 km × 31 km), about 1,416 km² |
| Zoom range | from 60 km up down to 0.1 mm |

In the engine, `x` runs west → east from 0 to 46,080 m, and `z` runs north → south from 0 to 30,720 m.
Pixel column `i` covers x = 40·i to 40·i + 40.

## Picture 1: height (`engine-height.png`)

Height in metres is stored in the colour channels:

```
height (m) = 256 × Red + Green − 1000 + Blue / 256
```

- Red = 3 and Green = 232 is 0 m (sea level). Blue holds fractions of a metre (0–255 = 0 to 0.996 m).
- Sea pixels are below 0 m, and land pixels are above 0 m.
- The new lands run from −300 m (deepest sea) to about 2,700 m (highest peak).

## Picture 2: kinds (`engine-kinds.png`)

Only the **Red** channel matters. It holds a number from 0 to 12 that says what covers that 40 m square:

| Number | Kind | Colour used in the drawn maps |
|---:|---|---|
| 0 | sea | `#1F4E8C` |
| 1 | river | `#4FC3F7` |
| 2 | lake | `#0097A7` |
| 3 | pine forest | `#1B5E20` |
| 4 | leafy forest | `#66BB6A` |
| 5 | grass | `#C5E1A5` |
| 6 | farm | `#FFEB3B` |
| 7 | fen (marsh) | `#6D6B2F` |
| 8 | sand | `#FFE0B2` |
| 9 | desert | `#FF9800` |
| 10 | mesa | `#B71C1C` |
| 11 | rock | `#9E9E9E` |
| 12 | snow | `#FFFFFF` |

Because the numbers are only 0–12, this picture looks almost black to a person. Each land folder has a
`preview.png` that paints it in the colours above.

## Picture 3 (optional): salt (`engine-salt.png`)

This one was added for land 5. Only the **Red** channel matters: 0 = fresh water, 255 = full sea salt.
Sea squares are 255, and land and lakes are 0. River squares carry how brackish they are.
`tools/addsalt.py` puts it in a built file, where a game reads it with `AETHER.salt(x, z)`, which returns 0 to 1.

## Rules the engine expects (learned the hard way)

1. **Sea is below 0 m, and land is above it.** The converter keeps land at least 1 m up and sea at least 2 m down.
   The only exception is tidal river mouths (rule 5).
2. **Every river must be able to drain.** Water can't sit in a hole in the ground, so the converter raises any
   dip until every square can flow downhill to the sea or a lake. This is a "priority flood".
3. **Lakes are flat.** Each lake is set to one level, the middle height of its squares. The engine then works out
   the true shoreline level itself.
4. **Rivers must connect.** Every river piece should reach the sea or a lake. A river that just stops looks wrong,
   and the waterfall survey ignores it.
5. **Tidal river mouths sit at sea level.** The engine counts a river square as *tidal* (salt water, part of the
   sea) only if it is **0.58 m or lower** and joined to the sea through other low river squares.
   - My first converter kept all land at 1 m or higher, so lands 1–4 have **no tidal mouths** yet.
   - `tools/tidal.py` fixes that. It was applied to land 5, driven by its salt map.
6. **Waterfalls are found automatically.** Tidemark surveys all water each time it loads (lake levels, stream
   paths, steep drops) from the two pictures alone. Nothing about waterfalls is stored per map.
   Counts: Aethermoor 32, land 1 90, land 2 78, land 3 72, land 4 45, land 5 78.

## Things in Tidemark that are still tied to Aethermoor

These are hard-coded in the engine and **do not move when the map changes**:

- **Camera spots** (the spot list in the menu) point at Aethermoor places. `tools/build.py` keeps them.
  On each new land, only "The high falls" was re-aimed by hand at one of that land's waterfalls.
- **Places:** towns, castles, altars, buildings, walking paintings, sightlines and the two ages (Coven and Altars).
  `tools/build.py` removes these scripts, because they would sit on random ground on another map.
- **A "fen box":** the water code treats squares in x 15,180–30,110 and z 21,350–29,030 that are under 4.2 m
  as Aethermoor's fen, and skips them when looking for waterfalls. On other lands that box covers whatever
  happens to be there.
- **The corner name** "Aethermoor" is changed to "Thariea" by a tiny script that `build.py` adds.

A future engine round should read all of these from the map data instead of hard-coding them.
