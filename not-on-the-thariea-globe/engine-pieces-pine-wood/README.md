# Engine pieces: pine wood

Three small, very dense pine wood scenes, each 10 x 10 m. They are **pieces for the engine, not places on a map**.
They were made for a separate piece of work and are saved here unchanged. Their screens say "Thariea · Pine wood", but they
are not lands and are not on the globe.

![The three scenes](preview.jpg)

| File | Scene |
|---|---|
| `Thariea-The-Fallen-Giant.html` | A: a huge fallen log with shelf fungus |
| `Thariea-The-Spring-Among-the-Boulders.html` | B: a spring running between mossy boulders |
| `Thariea-The-Sunlit-Gap.html` | C: an ant hill under a dead tree, in a sunny gap |

Each file opens by itself in Chrome. The plants, rocks and logs are in the script marked `PIECES`: call `makePineKit(THREE)`,
then `kit.pieces[id].build(seed, detail)`. `kit.placements` says where everything stands.
