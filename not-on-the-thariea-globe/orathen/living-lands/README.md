# Orathen, living lands

Orathen with real plants, creatures and scenes growing wherever you stand. **Not a land of Thariea.**

**To play:** download [`../playable/Orathen-Living-Lands.html`](../playable/Orathen-Living-Lands.html) and open it in Chrome.
Tap **Map**, then **Scenes**, to visit any of the 27 scenes.

![Five regions](pictures/Five-regions.jpg)

## Which regions are done

| Region | Share of the land | State |
|---|---|---|
| Leafy wood | 31% | done, 3 scenes |
| Pine wood | 22% | three early pieces, next to be redone |
| Meadow | 13% | done, 6 scenes |
| Crag | 10% | done, 6 scenes |
| Desert | 7% | done, 6 scenes |
| Fen | 5% | done, 6 scenes |
| Fields | 3% | next |
| Snow, shore, mesa | 2% each | to do |

## Who made what

Christopher directs. GPT Astra 6.3 models the kits: plants, creatures, rocks and scenes. Claude builds the engine and the planter, tests, and fits it together.

## What is in here

| File | What it is |
|---|---|
| `kits/` | One file per region, as fitted into the land. Reeds in `kit-fen` and the sand in `kit-desert` were repaired after Astra sent them. |
| `gardens.js` | The planter. It decides what grows where, and how much detail each thing gets. |
| `make.py`, `build.sh` | Put the planter and kits into the bare land, and repair older engine art on the way (boulders, distant flowers, tree crowns). |
| `crown_old.txt`, `crown_new.txt` | The engine's old tree crown painting and the new one. `make.py` swaps them. |
| `astra-briefs/` | The instructions given to Astra each round. |
| `pictures/` | What it looks like, and before and after. |

To add a region: put its kit in `kits/`, add it to the list in `build.sh`, and run `./build.sh`.

Tested in a phone-sized window on a computer (412 x 860), not yet on a real phone.
