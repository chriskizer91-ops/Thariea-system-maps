# Orathen, round 3: the desert and the fen

The meadow and the crag are in. Both passed `check()` with nothing to fix, all twelve scenes ran with no errors, and the scenes use 1.5 to 2.0 million
triangles. Three regions are done: more than half of the land.

**This round: build region 4 (desert, job 9), then region 5 (fen, job 7). Two kits, two scripts. Also repair the eagle (below). Then stop.**

## What worked. Keep doing it

- Colours now match across all four details. The flicker is gone.
- Two versions of each scene really do look different, above all the two thorns and the two stone groups.
- The meadow carries its colour to the horizon with `reds`, `blues` and `ivories`. Do the same for the desert bloom.
- Lichen on the meadow's standing stones has crisp, broken edges.
- The lark's nest, the pika and the salamander: finds you bend down for.

## What to do better

1. **The eagle.** The neck and breast feathers look like dripping wax, the thighs are two smooth eggs, and the body is one smooth shape. Build overlapping
   feathers in rows: small scales on the head, pointed hackles on the neck, broad ones on the breast, long wing feathers with visible edges. Feather the
   thighs. Keep the head, beak and eye, which are good. Send a new `kit-crag.html`. Start from the copy inside the file.
2. **Lichen on the crag's big rocks is a soft yellow smear.** Make it the way you did on the standing stones. Same new `kit-crag.html`.
3. **Every scene opens the same way:** one huge flower on the left, one on the right, the hero behind. Change it. Try a low view under a branch, a hero right
   beside the path, a frame of reeds, one side left open, or a creature nearest the eye. At most two of the six scenes in a region may use the big-flower opening.
4. **Desert and fen need calm as well as colour.** The meadow and crag are busy everywhere. Here let bare rippled sand or still, dark reeds take up a third
   of the view, so the magenta or the iris really shines.

## For these two regions

- **Desert.** It is open, so the 62 m rule matters most: `middle` pieces must carry colour across the dunes. The engine already grows its own small cacti
  and rosettes. Large ones are now kept out of your scenes.
- **Fen.** Ground lies low and wet. Scenes land only on ground above 0.7 m, so tall `middle` reeds and sedges must carry the wetter parts between them.
  Do not model water. Use `glow` sparingly: a few motes, not a cloud.

## What changed in the engine

- Work in **`Orathen-Living-Lands.html`**. It replaces `Orathen-Living-Woods.html`.
- Your `stops` now have their own tab in the Map, called Scenes. Keep one stop per scene.
- The engine's old boulders no longer push into your scenes. Their square lichen and stray green flaps are gone.
- `AETHER.gardens.find('desert',x,z,'The painted stones')` finds the nearest copy of one scene.

## How the planter really works

- **How far things are seen:** tiny 5 m, floor 17 m, middle 62 m, giant 150 m. In a wood the trees hide that. On open ground they do not. Colour beyond 17 m must
  come from `middle` pieces: whole drifts and clumps 1 to 3 m wide, cheap at details 0 and 1, matching the floor flowers in front of them.
- **How often things are scattered:** a piece placed in your scenes is scattered at the rate it appears there. `per100` is used only for movers that have
  no placements. To get more of something everywhere, place more of it.
- **Scenes** only land where the ground rises less than about 20 degrees. Steeper ground gets scattered pieces only.
- **Six scenes per region**, listed as A, B, C, A 2, B 2, C 2. The engine uses that order to keep neighbours different.

---

# The full brief

You are the artist. Another AI (Claude) built the engine and will fit your work in and test it. Christopher directs.

**The goal:** wherever someone stands on Orathen, at eye height, they see a view as rich, colourful and alive as the
Honeysuckle Hollow. Orathen is 138 x 92 km, so nobody can place it by hand. You make kits of pieces and composed 10 x 10 m
scenes. The engine plants them everywhere they belong.

## What is attached

| File | What it is for |
|---|---|
| `Thariea-In-Relief.html` | **The standard.** Open it and study Honeysuckle Hollow: its depth, colour, light, and what is in front, behind and overhead. Match that quality. Do not copy its plants. |
| `Orathen-Living-Lands.html` | **The land, with the planter working.** Your three regions are in it. New kits go in here. |
| `Three-regions.png` | Two scenes from each region you have built, as they look in the engine. |

## What the pine kits taught us

Worked: a big hero shape, strong silhouettes, things growing on other things, a sleeping fox cub found by looking closer.

Fell short, so do better:

- Moss was smooth green lumps. Give it fronds, tufts, height changes and a broken edge.
- Boulders had big flat facets close up. Break the outline and the surface.
- Too much bare soil showed between plants.
- Nothing hung overhead. The Hollow is framed by blossom, vines and branches.
- Little colour beyond green and brown.
- Almost nothing moved.

## How to build a scene

Each scene is a 10 x 10 m place that must look like a finished picture from a standing eye (1.6 m) on at least three sides.
Every scene needs all of these:

1. **Something close**, within 1.5 m of the eye: a flower, frond or stone with real surface detail.
2. **A hero** 3 to 6 m away that reads as a shape in half a second.
3. **Something overhead**: an arch, hanging blossom, a leaning trunk, a rock lip.
4. **A way out for the eye**: a gap that leads to distance.
5. **One strong accent colour** against a calmer main colour.
6. **Something moving.**
7. **A secret**, under 10 cm, that rewards getting down on hands and knees.

Things overlap, lean, climb, rot and grow out of each other. No tidy rows, no even scatter, no bare patch wider than a hand
unless the region is meant to be bare (dunes, snow). There, use ripples, tracks, crusts and shadows instead.

## The kit format (exact)

One script per region, added right after the comment `ORATHEN KITS START HERE` in `Orathen-Living-Lands.html`:

```html
<script data-kit="desert">
(window.ORATHEN_KITS=window.ORATHEN_KITS||[]).push({id:"desert",job:9,scene:true,stops:[{name:"The painted stones",scene:"The painted stones",x:93340,z:26900,back:5.35,eye:1.6,pitch:-.09}/* one per scene */],make:(function(){
  function makeKit(THREE){ /* three.js r160 */ return kit; }
  return makeKit;
})()});
</script>
```

The script `data-kit="example-life"` in that file is a small complete example. Copy its structure.

`kit` holds:

- `roles`: exactly `['leaf','needle','bark','wood','stone','moss','fungus','flower','soil','water','creature','glow']`.
- `pieces`: an object of `id: {id, name, layer, moisture, light, slope, per100, beside, build}`.
- `scenes`: a list of `{name, placements, ground}`, six per region (three ideas, two versions of each). Leave out `kit.placements`.

**Each piece**

| Field | Meaning |
|---|---|
| `layer` | `giant` over 3 m, `middle` 0.5 to 3 m, `floor` 5 to 50 cm, `tiny` under 5 cm |
| `moisture` | `wet`, `dry` or `either` |
| `light` | `sun`, `shade` or `either` |
| `slope` | steepest ground it stands on, in degrees |
| `per100` | how many per 100 square metres, for movers with no placements |
| `move` | optional: `flutter` (flies a loop, and flaps everything with x away from 0), `drift` (falls slowly, for petals and seeds), `hang` (swings; build it downward, below y = 0), `crawl` |
| `rise` | for fliers and drifters, height in metres |
| `sow:false` | keeps a piece in its scene, never scattered |
| `build(seed, detail)` | returns the geometry |

**Geometry**

- Metres, Y up, base at the origin on y = 0. Indexed `BufferGeometry` with `position`, `normal`, `color` (linear, 0 to 1), `uv` and `role`
  (the number of the role in the list, one per vertex). Never mix two roles in one surface.
- Leaves and petals: `uv.x` runs 0 to 1 across, `uv.y` 0 to 1 along. The engine draws ribs and veins from this.
- The engine paints bark grain, stone grain, moss nap, sun flecks, shadow and mist by role. You supply shape and colour. Bring your own richness in
  vertex colours: tips, edges, spots, age, wetness. `glow` gives its own light.
- No pictures, downloads, `Math.random` or outside files. Use the seed. A new seed is a new individual, not a rescaled one.
- Do not use the pine kits' `sprig` cutout trick. Make leaves and needles as real shapes.

**Four detail levels.** `detail` 3 is full. 2, 1 and 0 have about 1/5, 1/25 and 1/150 of the triangles. All four must keep the same outline and
the same average colour, because the engine fades between them as you walk.

| Layer | Most triangles at detail 3 |
|---|---:|
| tiny | 2,000 |
| floor | 6,500 |
| middle | 20,000 |
| giant | 60,000, with one hero per region up to 180,000 |

**Placements.** `{piece, x, z, turn, scale, seed}` with x and z from -5 to 5. Extra fields when needed:

- `y`: height in the scene. Without it, the piece sits on the real ground.
- `host`: the piece id it is attached to (moss on a log, blossom on an arch). It then moves with the nearest one. Always give `y` too.
- `normal: [x,y,z]`: which way is up for something on a side or underneath.

`ground(x,z)` returns the scene's own gentle ground height, or 0. The engine lays the scene on real terrain, tilted and turned, so nothing may depend
on a carved pit or a cut channel. Keep trunks at least 1 m inside the edge. The engine clears its own trees and plants within about 5 m.

**Size of a region kit:** at least 45 pieces shared by its scenes: 4 giant, 9 middle, 18 floor and 14 tiny, with 5 or more that move and
3 or more creatures. Each scene is 1.0 to 1.4 million triangles at full detail and 1,500 to 2,500 placements.

## The regions, in the order to build them

The names and scenes set the mood. Improve on them if you have a better idea, but keep each region unmistakable at a glance.

**1. Leafy wood, job 4 (31% of the land). DONE.** Honey light through green, blossom overhead.
Main colours: leaf green, violet shade. Accent: apricot and rose.
- *The blossom arch*: two old trunks grown together, long flower chains hanging through the gap.
- *The hollow stump garden*: a room-sized stump, open on one side, a whole wood growing inside.
- *The stepping roots*: roots like stairs, ferns between them, glowing cups in the dark underneath.

**2. Meadow, job 5 (13%). DONE.** Wide sky, waist-high colour, wind you can see.
Main colours: fresh green, straw. Accent: poppy red and cornflower.
- *The lone thorn*: a wind-bent thorn tree in full flower, petals streaming off it.
- *The standing stones*: three leaning stones, lichen maps on them, orchids at their feet.
- *The lark's bowl*: a dip packed with flowers, a nest hidden in the middle.

**3. Crag, job 11 (10%). DONE.** High, clean and bright. Life in every crack.
Main colours: blue-grey stone, silver. Accent: gentian blue and gold lichen.
- *The hanging garden*: an overhang dripping with saxifrage and ferns.
- *The split boulder*: a house-sized boulder cracked open, a tiny tree growing out of the crack.
- *The eagle's ledge*: cushion flowers, bleached bones, one huge feather.
Many places here are steep, so make the scattered pieces strong. Most should accept slopes of 45 degrees or more.

**4. Desert, job 9 (7%). THIS ROUND.** The morning after rain, when everything flowers at once.
Main colours: amber and rose sand. Accent: magenta and turquoise.
- *The flowering giant*: a many-armed cactus in bloom, birds' holes in it.
- *The buried ribs*: huge old ribs arching out of the sand, vines using them as a trellis.
- *The painted stones*: wind-carved pillars, bands of colour, succulents like jewels.

**5. Fen, job 7 (5%). THIS ROUND.** Low mist, glassy light, sound of wings. Do not model open water. The engine has it.
Main colours: olive, pewter. Accent: iris violet and firefly gold.
- *The drowned alder*: a tree on stilted roots, moss curtains, glow-motes under it.
- *The reed gate*: tall reeds parting around tussocks crowned with flowers.
- *The heron's stage*: a raised hummock, one tall bird, dragonflies.

**6. Fields, job 6 (3%).** Harvest edge gone wild.
Main colours: gold. Accent: poppy, deep blue.
- *The old cart*: a broken cart swallowed by bindweed and squash flowers.
- *The hedge bank*: bramble, dog rose, a wren.
- *The last sheaf*: leaning sheaves, harvest mice, moths.

**7. Snow, job 12 (2%).** Quiet, blue and glittering.
Main colours: white, ice blue. Accent: ember orange and pale green glow.
- *The ice harp*: long icicles off a rock lip, light caught in them.
- *The snow lilies*: flowers pushing up through crust, melt rings around them.
- *The fox's crossing*: tracks, a frozen bush of red berries, a white fox.

**8. Shore, job 8 (2%).** Tide just gone out.
Main colours: pale sand, sea glass. Accent: coral.
- *The driftwood whale*: a giant bleached trunk like a rib cage, shells in every hollow.
- *The rock garden*: weed-draped rocks, anemones, starfish, crabs.
- *The dune crown*: sea holly and grasses, a boat's bow half buried.

**9. Mesa, job 10 (2%).** Hot red walls with secret green.
Main colours: rust and wine red. Accent: jade and yellow.
- *The keyhole*: a stone window with flowers on its sill.
- *The seep*: a damp crack feeding a strip of ferns and columbine.
- *The juniper*: one twisted ancient tree gripping bare rock.
Many places here are steep, as on the crags.

**10. Pine wood again, job 3 (22%).** Last, once you know the standard. Replace the three old kits with one that beats them:
*the fallen giant*, *the lantern grove* (pale glowing fungus on dead trunks) and *the root cathedral* (a pine standing on tall arched roots).

## How to work

Do one region completely before the next. For each one:

1. Look at the place first. Open the file at an address such as `Orathen-Living-Lands.html#at=75580,58700,1.6,-.05,-2.6`
   (x, z, eye height, tilt, turn; turn goes west from north, in radians).
2. Build the kit, add it to the file, and open it again.
3. In the console, run `AETHER.gardens.check()` and fix everything it lists. `AETHER.gardens.report()` gives real counts.
   `AETHER.gardens.find('desert',93340,26900)` returns the nearest scene and its position. `AETHER.faults` must be empty.
4. Take pictures at 412 x 860: each scene from eye height on three sides, one from hand height, one random spot between scenes, one from 30 m up.
   Let it settle until `AETHER.pending` stops falling.
5. Put them beside the Hollow. Write down the five weakest things. Fix them. Do this **three times**.

If you cannot run a browser, say so plainly and do not report results you did not see.

| Region | Place to start |
|---|---|
| Leafy wood | `75580,58700,1.6,-.05,-2.6` |
| Meadow | `82420,74100,1.6,-.1,-2` |
| Crag | `35620,44140,3,-.2,6.02` |
| Desert | `93340,26900,1.7,-.1,-2.2` |
| Fen | `67100,81220,1.7,-.12,.58` |
| Fields | `59140,41620,1.7,-.1,-.94` |
| Snow | `58340,21020,3,-.15,2.34` |
| Shore | `97140,80020,2,-.12,.26` |
| Mesa | `113060,42740,2,-.1,1` |
| Pine | `43220,41340,1.6,-.12,2.6` |

**The limit that matters:** the whole screen may use 1.9 million triangles, and it runs on a phone. The planter lowers detail to stay inside that.
Spend triangles where the eye is, on edges and silhouettes, not on hidden backs.

**Do not change** anything in the file except your own `data-kit` scripts. If the planter gets in your way, tell us what you need.

## What to send back after each region

1. `kit-<region>.html`: just your one `<script data-kit="...">` block.
2. The full `Orathen-Living-Lands.html` with it added, ending in `.html`.
3. Your pictures.
4. The output of `check()`, the real triangle count of each scene, and the five things you are least happy with.

5. The new `kit-crag.html` with the repaired eagle and lichen.

Stop after region 5, the fen, so we can look at both together.
