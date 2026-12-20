# Boats, sea and traffic

Starting numbers, not playtested. Rules use the copy in `reference/missions/tuning.js`.

## Your boat

One boat: the shampan, three of them in a run. It gets better by its gear, not by being swapped.

| | Value |
|---|---|
| Dodge, cruise, rowing | 9, 15, 2 m/s. Shown as 5, 9 and 1 km/h |
| Back | 3 m/s |
| Turn | 65 deg/s at dodge, 30 at cruise, 25 at a standstill |
| To 90% of speed | 1.8 s. Coasting to a stop, 4 s |
| Draught | 0.5 m, 0.8 with a full hold |
| Rides without harm | Waves to 1.1 m |
| Tank, cans | 40 l, two of 10 l |
| Hold | 240 kg, 320 with a cork box, 420 with foam |
| Crew | You and one hand. Passengers sit amidships, five at most |

## How it moves

Position, heading, speed and sideways slip on a flat plane. Bob, pitch and roll come from `heightAt()` and are for show, except in waves over 1.1 m.

- Thrust toward the chosen speed. Turning needs way on.
- Slip dies at 2.2 per second. A full hold makes it 1.6 and takes 10% off speed.
- **Stream** from `sky.stream()`, up to 2 m/s at springs: north on the flood, south on the ebb, half as strong past 2 km from shore. Rowing cannot beat a spring ebb. Wait for the turn, or anchor.
- **Wind drift** with no engine: 2% of the wind, so 48 km/h pushes you at 1 km/h. The sea anchor makes it a quarter.
- **Sail.** Best with the wind on the quarter. Nothing closer than 60 degrees to the wind. In 20 km/h: 4 m/s running, 6 m/s reaching, with the sheet trimmed to within 15 degrees. Over 45 km/h the patched sail tears.
- Hulls collide at 80% of drawn length and width. Under 30 degrees is a scrape: lose 25% speed, 2 to 4% hull. Head-on over 60% speed is a crash: 15 to 25% hull, then 1 s without damage.
- Sand and banks ground you softly, 1% hull. On a falling tide you may sit there until it turns. Reverse works if there is water.

## Waves on the boat

Below 1.1 m waves only move the picture. Above it, every 7 to 10 s one big one comes and the wave sign counts it down from 3 s.

| How you meet it | What happens, for each metre over 1.1 |
|---|---|
| Within 30 degrees of the bow | Speed halves for 1 s |
| 30 to 60 degrees | 6% water aboard, 0.5% hull |
| Beam or stern | 14% water aboard, 2% hull, and the engine may flood |
| Bow on, but at cruise | Slam: 2% hull |

- Water aboard slows you: at 50% you have 70% of your speed. Over 70% the engine floods at the next bad wave. At 100% she is gone.
- **Bail:** hold B, 8% a second, and 1.5% strength for every 10%. The hand bails at half that by himself.
- **Sea anchor:** holds the bow to the wind by itself, and halves what each wave does. You go where the storm goes.
- **Balance to the bot.** It lost about 8% hull an hour for each metre over 1.1 when sailed well, 13% when sailed badly, and flooded 10% of the time in each such hour. Land near that.

## Surf

Out to 46 m from any open beach breakers come in sets: five small, two big, then a lull of 8 to 12 s. `sky.surf()` gives 0 to 1. Under 0.25 you can ignore them. Over 0.8 nobody launches from a beach: use the river mouth. At Kuakata high water makes it easier. The wave sign shows the set.

## What to watch for

| Hazard | Where, when | What it does | How you see it coming |
|---|---|---|---|
| Sea trawlers | Lanes between ports and the far ground, thick at dawn and before storms | Crash. They do not turn for you | Lights, wake, horn 4 s before a crossing |
| Other shampans and dingis | Everywhere inshore | Scrape. Nobody is hurt | Lamps at night |
| Drift nets with floats | Near and far ground | Foul the propeller: hold E to cut free, 4 s, and you owe Tk 300 | Line of floats, flag at the end |
| Stake nets | Bars and river mouths | Scrape | Bamboo above water at every tide |
| Bars | Inshore, low water | Grounding | Pale water, foam, dots on the chart |
| Driftwood | After storms | Knock, 3% hull. Or pick it up slowly | Half sunk, small ripple |
| Surf | Open beaches | Water aboard, broach | White lines, the wave sign |
| Coastal ships | One lane 20 km out, and the Rabnabad channel | Crash. Wake worth 1 m | Big, lit, seen at 400 m |
| Fog | Dry season, until nine | You see 60 m | Announced at dawn. Horns through it |
| Squall line | Spring afternoons | Wind from one side, rain | A dark line, birds flying to land |

Dolphins, turtles, crabs, deer and birds are there to be seen. They are never hazards and cannot be hurt.

## Traffic

- Trawlers leave Alipur, Patharghata and the other ports on the ebb and come back on the flood. Before a storm they all come home: 12 to 20 boats on the lane is the best warning there is.
- Working boats sit at their nets by day within 4 km of a port, with lamps by night.
- Keep to the right in rivers, slow in harbour. Big vessels hold their course. Small ones move aside late.
- Spawn at 1.5 times the view, remove at 2.5 times. Never spawn or remove inside the view. Busy: 16 boats at Alipur at dawn. Quiet: 2, far out.

## Things adrift

`adrift()` says what and where. Each one is a short stop, alongside, E.

| Kind | What you get |
|---|---|
| Jerrycan | 3 to 8 l |
| Driftwood | One night's fire |
| Trawler at anchor | Swaps: fish for diesel or ice, water for diesel. News |
| Fuel boat | 10 to 30 l at Tk 160 |
| Ghost net | Haul it: a few fish, good mesh, and a cleaner sea |
| Dolphins | Follow them to a shoal |
| Turtle in a net | Cut her free. Counted on the share card |
| Boat with no engine | Tow it in, or give them 5 l. Pays little. Remembered: they help you once |
| Tea boat | Strength, and talk |
