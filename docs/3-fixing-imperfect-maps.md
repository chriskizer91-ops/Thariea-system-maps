# 3. Using map pictures that aren't exactly right

Image AIs never follow the rules perfectly. This is every problem we hit across the five lands, and what
`tools/convert.py` (and `tools/tidal.py`) now does about each one. All of it is automatic.

## Colour map problems

| Problem | Seen on | What the converter does |
|---|---|---|
| Colours slightly off the 13 key colours | land 4 (only 30% of pixels were exact) | Each pixel becomes the **nearest** key colour. The report's `off_key_pixels` shows how many were more than 30 colour steps from any key colour; it should be close to 0. |
| Soft edges blended between two colours turn into a third colour, e.g. river-edge blends read as **lake** | land 4: about 1,600 fake lake specks and some fake sea specks | Any lake or sea piece smaller than 40 pixels becomes the nearest other kind. The report shows `specks_cleaned`. |
| Picture is 1536 × 1024 but the engine grid is 1152 × 768 | every land | Each engine square takes the kind that covers most of it. **Rivers count 2.6×** and **lakes 1.5×**, so thin rivers and small lakes don't vanish. |
| Thin rivers break into pieces when shrunk | land 4: 48 of 175 pieces didn't reach water | Each river piece that stops short is **run downhill** square by square until it meets another river, a lake or the sea. The report shows `river_cells_added` and `rivers_reaching_sea_or_lake`. |
| Tiny islands thinner than one 40 m square | land 3's scattered islets | Most survive: 447 of 490 islets. The smallest specks drop out. That's a limit of the 40 m grid, not something to fix. |
| Map is a different size | none yet | It's resized to fit. Keep the 3 : 2 shape, or the land gets stretched. |

## Height map problems

| Problem | Seen on | What the converter does |
|---|---|---|
| **8-bit** (256 shades) instead of 16-bit | land 4 (Gemini) | It's detected automatically. Sea shades become −300 to −2 m, and land shades become 1 to 2,700 m on a curve (height = 2700 × t^1.6), so lowlands stay low. |
| Shade noise: each 8-bit step is about 10 m, so the ground comes out bumpy | land 4 | The land is smoothed, then peaks are stretched back to their original height. |
| **Ridges drawn as thin glowing lines**, which come out as sheer walls 2 km tall | land 4: 1% of the land was steeper than 87° | Slopes are capped at **55°**, which is steep alpine-face territory, so each ridge becomes a row of peaks. Land 4's highest point dropped to about 2,030 m. |
| **Rivers carved as deep dark grooves** (about 250 m deep), so every stream sits in a slot canyon | land 4 | The grooves are filled back in. The engine cuts its own river beds. |
| Holes in the ground where water would be trapped | every land (e.g. land 5: 29,600 squares raised) | Priority flood: dips are raised until all water can drain. |
| Lakes not flat | every land | Each lake is set to the middle height of its squares. |
| Sea drawn above land height, or land below sea level | possible | The colour map decides: land is pushed to at least 1 m, and sea to at most −2 m. |

How to tell 8-bit from 16-bit: the report's `height_mode` is `I;16` for 16-bit, and `L` or `RGB` for 8-bit.

### Results on land 4, before and after the height fixes

| | before | after |
|---|---|---|
| Typical (median) land slope | 25° | 10° (land 3 is 14°) |
| Waterfalls found | 6 | 45 |

`lands/land-4/before-fix-views.png` shows the "walls" version.

## River mouths (tidal water)

The engine only treats a river as joining the sea if it is at sea level (see `docs/1-engine-map-rules.md`, rule 5).
`tools/tidal.py` lowers sea-joined river squares to 0.3 m:

- **With a salt map:** every channel at least half salty and joined to the sea. Land 5 has 23,727 squares,
  about 38 km², which exactly matches Astra's salt map.
- **Without:** river squares 3 m or lower that are joined to the sea.
- **Lands 1–4 haven't had this yet.** Run it on their `engine-height.png` before the next build.

## Quick checklist for a new land

1. `off_key_pixels` near 0.
2. `rivers_reaching_sea_or_lake` equals `rivers`.
3. `lakes` is a believable number. Hundreds means blend specks got through.
4. `max_m` is under about 2,700, and `min_m` is −300.
5. `preview.png` looks like the drawn map.
6. In the built file: no page errors, waterfalls found, and the mountains aren't walls.
