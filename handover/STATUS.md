# Kuakata milestone log

Public game at https://tanzir71.github.io/kuakata/ from main /docs. GitHub API user tanzir71 owns the other browser games. About me belongs in this project, with no profile change.

## 1 · Sail the real coast

Built the static game, real coast, worker tiles, tide and lighting, shampan, helm, chart window and touch steering. Strict build passed and W reached 5 km/h without console errors. The first sail starts facing south in the dry season. Shift also holds ahead. The shader interpolates the two shore fields directly as vertex attributes. Initial scenery uses scattered working boats and gulls. Diesel refills automatically for this milestone.

Next up are fishing, markets and local saves. Full testing waits for milestone 8.

## 2 · Catch fish and sell at the arot

Added seeded seasons, title, pause, autosave, a working drift net and haul, ice, catch sorting, three calls per lot, debt, port stores, chart range and a shoal guide. Build, set out and keyboard sailing worked without console errors. A temporary tow handles an empty tank until milestone 4. The chart is a local view until milestone 6. UI kit helpers remain the supplied JavaScript, integrated with strict TypeScript. Next comes weather and the end of a run.

## 3 · Ride out weather and record past runs

Storm light, warning strip and cues, rain, breakers, waves, bailing, drogue, flooded engines, hull loss, washing ashore, route card, retirement, past runs and file export/import. Checkpoint resumes from calm water. The first version uses a fixed surf lull and saves the nearest named landing after loss. PNG follows in 7. Build, resume, sailing and pause passed the console check. Next up are rescue, traffic and night gear.

## 4 · Sail home, signal for rescue and fish under a lamp

Added rescue, wind, sail and trim, engine drying, rowing, trading and drift encounters, traffic, lamp, dip, cast and stake nets and line. Resumed the previous build and sailed without console errors. Traffic uses procedural lanes, the first trade menu offers fish swaps and fleet reports. Stationary drift gear remains scenery pending collision balancing. Next is walking and camping.

## 5 · Walk ashore, make camp and read the morning report

Ported camp outcomes, shore walking, high-water contour, fire, tarp, meal, repairs, mooring, wildlife and morning report. Boarding again retrieves a slipped boat automatically. A spot opens on E rather than a hold. Build and resume sailing passed with a clean console. Next is the work generator, boatyard and chart.

## 6 · Find work, plot a course and upgrade the shampan

Ported the job generator, 10 shapes, 7 twists, deadlines, catch premiums, Boatyard and a zoomable chart with course marks, exploration and notes. Work is offered at Kuakata beach and ports. Ice cargo payout is reduced for delays. Small ports and char landings use proximity rather than docking geometry. Timed visitor walks advance the clock. Build and play passed with no console errors. Next is sound, mobile, settings, offline and credits.

## 7 · Add sound, phone layouts, offline caching and share cards

Added four original instrumental themes and synthesized CC0 sound sources, sound and accessibility settings, touch and gamepad support, local high scores, PNG export, credits, detail levels and a subfolder-scoped offline cache. Suno's Create page reported zero credits for the month. No purchase made. The music uses original plucked and flute arrangements in Web Audio instead of Suno recordings. Build and play passed with no console errors. Next is the full test milestone.

## 8 · Test voyages, tune the first trip and check the published build

### What changed

- Fixed low-tide navigation near Alipur. The route guide now finds a passage around the headland. Shallow water limits speed, and grounding uses the shoreline because the fishing-depth formula made parts of the river impassable.
- The first dry-season run uses `jhau-1012` and points toward birds. Other seeds are still available. Added push-off guidance, a dedicated touch cruise button, readable menu labels and a tide readout on hover or touch.
- Added a reaction interval for drift nets, logs, stakes and traffic. A fouled boat can be freed after a reload. A net hauled after the sea closes returns the fish. Fixed stale offline cache lookups, added licence files and expanded the project README and site metadata.
- The strict TypeScript check now covers the game, build configuration and tests. The supplied pixel kit remains JavaScript. No test pages are published.

### Results on the development machine

| Check | Result |
| --- | --- |
| Simulation | 15 tests passed, including wave damage, shelter, net cover, hauling, a closure during a soak, supplies, saves and steering |
| Mission rules | 15,336 offers. Of 7,253 sea points the farthest from shelter was 24.7 km. The shortest warning across 2,406 storms was 3 game hours |
| Economy | Careful bot over 1,448 days had no boat losses. Careless bot over 1,411 days lost 39 boats |
| Work | 200 sequential contracts across all ten types and seven twists. The bot advances to the task locations and supplies the required cargo to exercise stage transitions |
| Water and scenery | Ten simulated five-minute sea routes averaged 96.7% to 100% navigable water. Twenty random offshore footprints contained at least 35 visible props each |
| Scale | Chart distance to Char Bijoy rounds to 36 km. Four hours of cruise covers about 36 km. Wave phase was checked at origin changes along 500 km east |
| Return and first sale | Sailed in from 14 km out without diesel, tested a separate tow, and reached Alipur with a catch in 308 seconds using simulated controls |
| Browser journeys | 13 Playwright tests passed. Desktop Chrome and Chrome touch emulation each sailed for 60 seconds and resumed after reload. Checked camp, dawn, auction, boatyard, PNG export, history import, offline launch, blocked storage, mid-haul and storm saves. Also checked launch, steering and resume on Edge, Firefox and Playwright WebKit |
| Rendering | About 2.96 MB to the first playable view. Warm sailing samples measured 59.9 fps on desktop Chrome and 59.9 fps in phone emulation, with peaks of 85 draws and 89,276 or 91,922 triangles respectively |

### Limits and next checks

The water, long-distance, bot and first-sale figures are simulation checks. The browser runs use seeded saves for specific situations. A new player's first trip, physical Android and iPhone hardware, native Safari and sustained mid-range phone frame rates still need field verification. The earlier simplifications for surf, shore interactions, traffic, visitor stops and procedural audio still apply. The game uses a fixed physics step, pooled scenery, a shared water shader and cached readings. Some UI and simulation updates still allocate memory.
