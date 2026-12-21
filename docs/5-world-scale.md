# 5. How much of Thariea have we mapped?

Worked out on Dec 21, 2026, before Thariea's size has been decided.

## What we have

Each map is 46 km × 31 km, about **1,416 km²** including its sea.

| Land | Land area | Share of the map that is land | Islands | Highest point |
|---|---:|---:|---:|---:|
| Aethermoor | 906 km² | 64% | 166 | 2,720 m |
| Land 1 | 942 km² | 67% | 158 | 2,690 m |
| Land 2 | 872 km² | 62% | 83 | 2,694 m |
| Land 3 | 531 km² | 38% | 701 | 2,697 m |
| Land 4 | 646 km² | 46% | 176 | 2,027 m |
| Land 5 | 848 km² | 60% | 149 | 2,672 m |
| **All six** | **4,745 km²** | | | |

Here "islands" counts every separate piece of land, down to single 40 m squares.

For a feel of the size, one of these lands is a big island, smaller than Oahu (about 1,545 km²) and larger
than the Isle of Man (about 572 km²). At this scale they are large islands, not continents.

## Spacing them out

The spacing rule: between neighbouring lands there is ocean about as wide as one land. So each land claims a
block **twice as wide and twice as tall** as its map, 92 km × 61 km, or about **5,662 km²**.

`docs/six-lands-spaced.png` shows all six laid out that way.

| | Area |
|---|---:|
| 5 new lands with their ocean | 28,312 km² |
| 6 lands including Aethermoor | 33,974 km² |

## Against planets of different sizes

| If Thariea is as big as… | Its surface | Share mapped (6 lands) | Lands needed to cover the planet at this spacing |
|---|---:|---:|---:|
| Earth | 510 million km² | 0.0067% (1 part in 15,000) | about 90,000 |
| Mars (half Earth's width) | 145 million km² | 0.023% | about 25,600 |
| Earth's Moon (a quarter of Earth's width) | 38 million km² | 0.09% | about 6,700 |
| A small world, one tenth of Earth's width | 5.1 million km² | 0.67% | about 900 |

So even on a planet as small as our Moon, the six lands are less than a tenth of one percent of the surface.

## Ways to make the world feel planet-sized

- **Make each map stand for more ground.** The engine uses 40 m per pixel. A "world map" layer at 10 km per
  pixel would make the same 1152 × 768 picture cover 11,520 km × 7,680 km. That is enough for the whole
  surface of a Moon-sized planet laid flat, with the detailed lands as zoomed-in regions.
- **Decide Thariea's size first.** Then a coarse world map can show where each detailed land sits, and the gaps
  can become ocean regions, archipelagos or unexplored coasts.
- **Make lands bigger than one tile** by joining several maps edge to edge. The engine's coordinates and
  edges are built for one 46 × 31 km tile, so that would be an engine job.
