# Rules, work and saves

Port `reference/missions` to TypeScript without changing its logic. It has no dependencies and no browser calls except in `save.js`.

| File | What |
|---|---|
| `tuning.js` | Every number |
| `rng.js` | Seeded random numbers |
| `world.js` | The sea and land: `03-world.md` |
| `sky.js` | Clock, season, moon, tide, wind, storms, waves, fog, light |
| `fish.js` | Twelve kinds, where shoals are, what a haul brings, freshness |
| `market.js` | Price of the day, the three calls, the arotdar's cut, the debt, diesel price and stock |
| `camp.js` | Looking at a spot, and what the night does |
| `generator.js` | Three offers at any place, for ever. Things adrift. When rescue comes |
| `run.js` | One life at sea as plain data, and every change that can happen to it |
| `save.js` | Autosave, resume, past runs, export |
| `test.mjs` | The last milestone |

**What the bot covered.** 96 lives of up to 30 days. A careful one that reads the sky and camps: 1,448 days, no boat lost, stranded 5 times, about Tk 11,000 a day, debt cleared in 36 of 48. A careless one that never looks up: 39 boats lost, stranded 74 times, about Tk 9,000 a day, three runs over early. Also 15,336 offers, 2,406 storms and 7,253 points at sea. **What it did not:** how any of it feels. The bot teleports between waves and never misses a pull for lack of nerve.

## How the sea stays endless

Nothing is stored but what you changed. Everything else follows from the seed and the minute.

| Thing | Made from | Changes |
|---|---|---|
| Coast, chars, names, ports | Seed + cell of 760 m | Never |
| Shoals | Seed + cell of 260 m + half tide | Every 6.2 h. A patch you fished recovers in 3 days |
| Storms | Seed + day | Fixed for the run, so the forecast is always true |
| Things adrift | Seed + cell of 620 m + quarter of a day | More after a storm |
| Prices | Seed + place + kind + day | Daily. Down when you flood a kind, up 45% after a storm of level 2 or more |
| Offers | Seed + trip number + place + slot | After every trip |

So a resumed run, or a friend typing the same seed, gets the same sea.

## Fish

Hilsa is the one everybody wants: Tk 1,900 a kilogram for a middle one, runs from late June to early November. Each kind has its months, depth, hours and gear in `SPECIES`. About 18 shoals lie within 12 km of Kuakata on an average half tide, never fewer than 9.

`haul()` wants four things from play: `cover` (share of the shoal the net crossed), `soak` (minutes), `skill` (share of good pulls), and `lampGather`. The careful bot's middle haul was 12 kg.

By day a shoal shows as birds, a ripple, or nothing but dark water. By night it glows, and only with your lamp off.

## Weather

| Level | Name | Signal | Wind km/h | Waves m | First on day |
|---|---|---|---|---|---|
| 1 | Squall | None | 38 | 1.0 | 1 |
| 2 | Rough spell | No. 3 | 48 | 1.6 | 2 |
| 3 | Depression | No. 4 | 60 | 2.4 | 6 |
| 4 | Cyclone | No. 7 | 84 | 3.4 | 14 |

Waves grow by up to 35% far out and shrink in the lee of land. A day after a storm is always clear of a new one. The radio and any port tell you as soon as it is announced: 3 to 15 hours ahead, by season. Without a radio at sea you get only signs, in the last three hours.

## Work

Three offers: calm, fair, bold. Seed + trip number + place + slot gives the same offer every time.

1. Pick a type that suits the slot. Recent ones are rare.
2. Pick places in reach, not visited lately.
3. Add up to two twists that fit the season and the heat. If a storm is really coming, a race home is offered.
4. Check distance, diesel, time and the law. Any failure, try again. A light carry to the nearest place is the last resort, so no port is ever empty.

Heat is 1.0 at the start, 2.7 after 30 trips, and never over 4.2. Every fifth trip is easier. Time never goes under 1.35 times what a trip needs.

| Type | Shape | From trip |
|---|---|---|
| `order` | Catch so many kilograms of one kind, land it by an hour, 18 to 50% over the day's price | 0 |
| `supplies` | Carry rice, school books, pump parts to a char or port | 0 |
| `visitors` | Take 2 to 5 people to a beach and back before sunset. Smooth water pays more | 0 |
| `ice` | Ice and diesel out to the trawler fleet before it melts | 1 |
| `shutki` | Fish for the drying racks, dry months only | 1 |
| `nightcatch` | One kind, caught under the lamp, landed by dawn | 2 |
| `lostnet` | Find a lost net, haul it, bring it in | 2 |
| `deep` (big) | Two days on the far ground, a night on a char between | 2 |
| `medicine` | Straight there, short on time | 3 |
| `tow` (big) | Search for a dead boat, take it in tow, bring the crew in | 3 |

The bold slot is kept for the big ones whenever one can be made.

**Twists:** after dark, low water on the bar, trawler lane, no diesel on the way, heavy swell, fog until nine, home before the storm. Write what is hard in one line on the card.

### Stages

| `kind` | Done when |
|---|---|
| `load`, `board` | Tied up at the place, E held 2 s |
| `catch` | Enough of that fish is in the hold. With `gear: 'lamp'` only fish from the lamp count |
| `meet` | Alongside the fleet, within 40 m, E |
| `search` | Inside the circle and the thing is in the light or within 30 m |
| `haulnet` | The lost net is aboard, hauled like your own |
| `tow` | Line across, then slow: 60% speed, wide turns |
| `ashore` | Waiting while people walk the beach, 1.5 h |
| `camp` | One night slept on that char |
| `land` | At the place with what it asked for |

A late trip pays half. The catch itself is sold at the arot at the order's better price.

## Selling

Three buyers call in turn, 2 s apart. Take any call, or let it go to the next. The third is usually best and sometimes the worst. Then the sums, always shown: gross, arotdar's cut (12% while you owe him, 5% after), a quarter of the rest to the debt, yours.

Diesel costs Tk 135 at big ports, 4 to 16% more at small ones, Tk 150 to 160 at sea. Small ports run dry one day in six.

## Gear

`GEAR` in `tuning.js` has seven things and each step's price. Say on the card what it lets you do, not the number: "Hear the storm half a day earlier".

## Saves

In this browser's local storage only. Nothing leaves the device.

- **Autosave** every 20 s, at every sale, haul, stage and camp, and when the tab is hidden or closed. About 2.5 KB.
- **Two slots in turn**, each with a checksum. If the newest is damaged, the other is used.
- **Resume** puts you back at the same spot, minute, trip, hold and weather. If a net was out, it is still out. If you were in a storm or surf you start from `run.safe`, the last quiet spot, updated every 10 s of calm, with the same storm still ahead of you. Never put a player back inside a breaking wave.
- **Past runs:** the best 50. "Sail this sea again" starts the same seed and season.
- **Export and import** as one line of text, or a file. Import only ever adds past runs.
- If storage is blocked or full the game still plays, and the title screen says it cannot save.
- Safari clears a site's storage after seven days of browser use without a visit. Say so next to Export, and offer Export after a new best.

## Not in the code yet

These are described in `01-game.md` and need writing in `src/sim`: how a wave hits the boat, the strain on the net, sailing, walking ashore, traffic, setting and fetching a stake net, what a trawler tells you, mending. Keep their results going through `act` in `run.js`, so saves stay whole.
