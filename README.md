# Thariea system maps

Maps of the lands of **Thariea**, ready for the Aethermoor engine (newest version: Tidemark), plus everything
needed to make more.

![Six lands spaced one land-width apart](docs/six-lands-spaced.png)

## The lands

| Land | Drawn by | Land area | Character | Preview |
|---|---|---:|---|---|
| [Aethermoor](lands/aethermoor) | the original | 906 km² | the first continent, home of the Coven and the Altars | [preview](lands/aethermoor/preview.png) |
| [Land 1](lands/land-1) | GPT 6.3 Astra | 942 km² | northern snow ranges with a high lake, south-east mesa desert, southern fen | [preview](lands/land-1/preview.png) |
| [Land 2](lands/land-2) | GPT 6.3 Astra | 872 km² | close cousin of land 1: two northern ranges, a western bay, an inlet cutting into the eastern mesa | [preview](lands/land-2/preview.png) |
| [Land 3](lands/land-3) | GPT 6.3 Astra | 531 km² | islands: three main bodies, ring isles, a scatter of islets | [preview](lands/land-3/preview.png) |
| [Land 4](lands/land-4) | Gemini | 646 km² | branching ranges, a river delta into an inland bay | [preview](lands/land-4/preview.png) |
| [Land 5](lands/land-5) | GPT 6.3 Astra | 848 km² | brackish marshland with tidal channels, plus a salt map | [preview](lands/land-5/preview.png) |

**To play a land,** get its .html from [`playable/`](playable): open it on GitHub, tap the download button, then
open the file in Chrome. `playable/Aethermoor-Tidemark.html` is also the engine every new land is built from.

Each land folder has:

- `source-*.png`: the pictures the image AI made.
- `engine-height.png` and `engine-kinds.png`: what the engine reads (`engine-salt.png` on land 5).
- `preview.png`: the engine map in colour.
- `proof*.png`: screenshots from the built game.
- `stats.json` and `conversion-report.json`: the numbers.

Aethermoor's `engine-height.png` is the one inside Tidemark, with low shores and marshes. The earlier heights, with
higher marsh and coasts, are kept as `engine-height-before-low-shores.png`.

## Not part of Thariea

[`not-on-the-thariea-globe/`](not-on-the-thariea-globe) holds things that share the engine but are **not** lands of Thariea:
Orathen (a separate land) and some pine wood engine pieces. Leave them off the globe.

## The guides

1. [The engine's map rules](docs/1-engine-map-rules.md): sizes, the 13 kinds, how heights are stored, and what
   the engine expects.
2. [Making map images with an image AI](docs/2-making-map-images.md): copy-paste prompts for the colour map,
   height map and salt map.
3. [Using map pictures that aren't exactly right](docs/3-fixing-imperfect-maps.md): every problem we hit and
   what the converter does about it.
4. [Turning pictures into a playable .html](docs/4-building-a-playable-file.md): the tools, step by step, plus
   camera tips.
5. [How much of the planet have we mapped?](docs/5-world-scale.md)

## Tools

| Tool | What it does |
|---|---|
| `tools/convert.py` | image-AI pictures → engine pictures, with all the fixes |
| `tools/salt.py` | salt picture → engine salt picture |
| `tools/tidal.py` | puts river mouths at sea level so the engine sees them as tidal |
| `tools/preview.py` | colour preview of engine pictures |
| `tools/build.py` | Tidemark engine + engine pictures → one playable .html |
| `tools/addsalt.py` | embeds the salt layer (`AETHER.salt(x, z)`) |
| `tools/shoot.py` | phone-sized test: waterfall count and screenshots |

## Still to do

- Lands 1–4: run `tools/tidal.py` so their river mouths become tidal, then rebuild.
- The engine still hard-codes some Aethermoor things (camera spots, a fen box). See guide 1.
- Water doesn't change look with saltiness yet. Nothing in the game reads the salt layer yet.
- Decide Thariea's size and make a coarse world map that places these lands.
