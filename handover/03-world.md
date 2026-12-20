# World

Two parts, one function. Home waters are the real coast, baked from survey boundaries into `home.bin`. Past them the coast, chars and sea are made from the seed as you go, and never stop. `reference/missions/world.js` joins them, so nothing else needs to know which is which.

The real part is final. Do not redraw or regenerate it.

## Scale

- **1 game metre = 10 real metres.** x runs east, z runs south, (0, 0) is the beach at Kuakata.
- **1 real second = 1 game minute.** A day is 24 minutes.
- **Speed shown = m/s x 0.6, in km/h.** So 36 km at 9 km/h takes 4 hours on the clock. Every distance, speed and time on screen is true.

| Place | In game | On screen |
|---|---|---|
| Home waters | 10.2 x 6.6 km | 102 x 66 km |
| Kuakata to Alipur by water, round by the river mouth | 1.2 km | 12 km |
| Kuakata to Gangamati | 930 m | 9 km |
| Kuakata to Char Bijoy | 3.6 km | 36 km |
| Kuakata to Char Kukri Mukri | 5.5 km | 55 km |
| Canal at Alipur | 56 m wide | |
| Rabnabad channel | 410 to 510 m wide | 4 to 5 km |

People, boats, houses and trees are drawn at human size, so a char is a place you can walk across in a minute, not a dot.

## Files in `public/world`

| File | What |
|---|---|
| `home.bin` | 1,280 x 832 int16, little-endian, row by row from the north-west. Metres to the shore x 8. Positive is water |
| `home.json` | `x0`, `z0`, `cell` (8 m), `w`, `h`, `unit` (8), origin, source line |

Read between cells with bilinear interpolation, as `real()` does. The north is closed at z = -3,300: rivers end at a low bridge there.

## What `makeWorld` gives you

| Call | Answer |
|---|---|
| `edge(x, z, tide)` | Metres to the edge of usable water. Over 0 is water. Counts up to 500 |
| `coast(x, z)` | Metres to the mainland, without chars. For how far out you are |
| `depth(x, z, tide)` | Metres of water |
| `exposure(x, z, wind)` | 0 in the lee of land, 1 in the open |
| `ground(x, z)` | sand, forest, mangrove, grass, town, village, field, or water |
| `places(x, z, r)` | Every named place in reach, nearest first |
| `ports(x, z)` | The same, only places that buy and sell |
| `region(x, z)` | What the place sign says |

Four rules hold everywhere and the bot checks them: shelter within 27 km of any point (24.7 at worst in 7,253 tries), the same seed gives the same sea, every named place has water beside it, and bars cover and uncover with the tide.

## Drawing it without end

- **Chunks of 128 m** at 2 m cells, made in a worker from `world.js`, drawn within 1.5 times the view, kept in a pool.
- **Tide without rebuilding.** Store two numbers a cell: `a`, the edge at mean tide from the mainland and chars, and `b`, the smallest `-crest * 24 - inside` of any bar nearby. Then in the shader and in the sim: `s = min(a, b + 24 * tide)`, `edge = s + tide * 8 * (1 - step(60, 120, abs(s)))`. This is what `edge()` computes.
- **Water colour** comes from `coast()`: silt by the land, green on the near ground, blue far out. `SEA` in `look.js` has the colours and `scene.js` the distances.
- **Props** by a hash of cell position and ground, as `reference/lookdev/scene.js` does, so every player sees the same trees. Keep `hides()`: a prop may not stand where it would cover water from the camera.
- **The chart** is drawn the same way, in blocks of 64 x 64 pixels, with the colours in `handover/tools/map/chart.mjs`. Home waters open on the chart from the start. Made-up water fills in within 15 km of where you have been.

### Far from home

The sea has no end, so do not let coordinates reach the GPU raw.

- Keep the scene within 4 km of zero: move its origin in steps of 2,048 m and subtract it from everything drawn.
- Waves must not jump when the origin moves. Give each wave its own phase: `k * dot(dir, origin)`, modulo 2 pi, worked out in JavaScript.
- Noise in shaders reads world position modulo 4,096 m, faded over the last 64 m.
- The rules always use true world coordinates.

## Keeping the sea alive

Open water is the one thing that can make this game feel small. Within the view there are always at least six things to look at, from these: working boats at their nets, trawlers on their lane, floats, stake nets, buoys, gulls, terns over a shoal, foam lines, slicks, driftwood, dolphins, a bar showing at low water. `adrift()` places the ones that matter. Fill the rest by a hash of the cell and the half tide.

Lights at night do the same work: lamps of other boats, the signal mast at Alipur, a fire on a char.
