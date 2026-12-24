# Orathen (not Thariea)

A separate land that borrows the Tidemark engine. It is not on the Thariea globe and not part of the Aethermoor game.

![Orathen](preview.png)

**To play it:** open [`playable/Orathen-Living-Lands.html`](playable/Orathen-Living-Lands.html) on GitHub, tap download, then open it in Chrome.
This is the newest version, with detailed plants, creatures and 27 scenes. How it is made: [`living-lands/`](living-lands).

The bare land without them is [`playable/Orathen-Tidemark.html`](playable/Orathen-Tidemark.html).

- **Size:** 138 x 92 km, 6,488 km² of land (Aethermoor is 46 x 31 km, 906 km²).
- **Shape:** the original was a 138 x 61 km box. The top and bottom were pulled out and the corners tucked in. Small
  islands moved as whole pieces. The seabed was remade to fit.
- **Water:** all 25 rivers reach the sea or a lake. The engine finds 103 waterfalls.
- **Tested** in a phone-sized browser on a computer, not yet on a real phone. It uses about 1.6 times the memory of Land 5.

| File | What it is |
|---|---|
| `source/` | the original atlas and its three pictures, before reshaping |
| `engine-height.png`, `engine-kinds.png` | what the engine reads, 3456 x 2304 squares of 40 m |
| `preview.png`, `proof-views.jpg` | the map in colour, and screenshots from the built file |
| `stats.json` | the numbers |
| `tools/rebuild.sh` | remakes the bare land from `source/` |
| `living-lands/` | the planter, Astra's region kits, the briefs, and `build.sh`, which plants them on the bare land |

## The wide-map builder

The engine normally holds one 46 x 31 km map. `tools/build_wide.py` takes a file made by the repo's `tools/build.py` and
lets it hold a bigger one, with settings in a small file like `orathen.json` (size, name, marsh area, list of places).
It could be used for a big Thariea mainland too. It counts every change it makes to the engine, so if a newer engine
moves something it stops with a message instead of making a broken file.

- Keep the shape 3:2, because the map page and overview expect it. Only 3456 x 2304 has been tried.
- The engine's special marsh water works inside one box. Here it covers the big southern delta, not the small marshes.
- The engine's Walk, Zoom and Gap test buttons are hidden, because they aim at places on Aethermoor.
