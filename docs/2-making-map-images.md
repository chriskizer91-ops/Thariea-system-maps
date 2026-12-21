# 2. How to make a new land with an image AI

A new land is made of two pictures, and optionally a third, made **in the same chat with the image AI**, so they
match each other. Lands 1, 2, 3 and 5 were drawn by **GPT 6.3 Astra**, and land 4 by **Gemini**.

Give the AI `palette/terrain-colour-key.png` with step 1. It helps to also give it Aethermoor's map as an
example (`lands/aethermoor/kinds-in-palette-colours.png` and `lands/aethermoor/height-as-grey.png`).

The prompts below include the lessons from all five lands. Copy them as they are, or change the
"what the land is like" part.

---

## Step 1: the colour (kinds) map

```
Make a top-down terrain map of one landmass on the planet Thariea, for a game engine.

SIZE: exactly 1536 x 1024 pixels (3 wide : 2 tall). Each pixel is about 30 m, so the
whole picture is 46 km x 31 km. Leave ocean on every edge of the picture.

COLOURS: use ONLY these 13 flat colours, exactly these hex values, nothing else:
  sea #1F4E8C   river #4FC3F7   lake #0097A7   pine forest #1B5E20
  leafy forest #66BB6A   grass #C5E1A5   farm #FFEB3B   fen/marsh #6D6B2F
  sand/beach #FFE0B2   desert #FF9800   mesa #B71C1C   rock #9E9E9E   snow #FFFFFF
- No anti-aliasing, no soft edges, no blending, no shading, no texture, no outlines,
  no labels, no grid, no compass, no border. Hard pixel edges between colours.
- Rivers are unbroken lines 2-4 pixels wide that start in high ground and run all the
  way to the sea or into a lake. Never let a river just stop. Rivers can join.
- Lakes are solid #0097A7 shapes in hollows. A lake that a river leaves must touch it.
- Snow only on the highest ground, rock around it, forest on slopes, grass and farm on
  lowland, fen where rivers spread out near the sea, sand on beaches, desert and mesa
  in a dry region.

WHAT THE LAND IS LIKE: [describe it here - e.g. "a crescent of islands", "a big delta
of brackish marshland in the south-east", "a ring of mountains around a lake"]
```

## Step 2: the height map (same chat)

```
Now make the matching HEIGHT MAP for that exact map.

- Same size: 1536 x 1024. Every coastline, river and lake must line up exactly with the
  colour map.
- Greyscale. Best as a 16-BIT greyscale PNG. Brightness = height:
    value 0      = deepest sea, -300 m
    value 2048   = sea level, 0 m   (all sea is darker than this, all land brighter)
    value 65535  = highest peak, 2700 m
- Mountains are BROAD ranges with long slopes down to the lowlands. Do not draw ridges as
  thin glowing lines.
- Do NOT carve rivers into the height map as dark grooves. Just let the land slope gently
  down towards where the rivers run. The engine cuts its own river beds.
- Each lake is one flat shade.
- Beaches and marsh are only just above sea level. Snow areas are the brightest.
- Smooth gradients, no noise, no texture, no labels.
```

## Step 3 (optional): the salt map (same chat)

This was Astra's idea for land 5, for brackish water marshland.

```
Now make a SALT MAP for the same map. Same size, 8-bit greyscale.
- Black everywhere except river and marsh channels.
- On channels, brightness = how salty the water is: white where the river meets the sea,
  fading to black as you go upstream where the water is fresh.
- Line up exactly with the rivers in the colour map.
```

---

## After you have the pictures

1. Check the pictures are new: phones sometimes attach the same two images again (it happened once).
2. Run them through the tools (see `docs/4-building-a-playable-file.md`).
   `tools/convert.py` copes with most mistakes, as described in `docs/3-fixing-imperfect-maps.md`.
3. Look at the `preview.png` and the report numbers before building.
