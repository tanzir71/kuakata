# Milestones

Each milestone ends with a push to `main` and a page that plays. The owner starts playing after milestone 1. Nothing is tested properly until the last milestone; until then, only check that the build finishes and the page plays without console errors.

Do them in order. If something in a milestone fights back for long, ship the simple version, note it in `STATUS.md` and move on.

---

## 1. Sail the real coast

**You can now:** open the link, push off from the beach at Kuakata, and sail to Alipur, to Char Bijoy, or straight south for as long as you like, through day, dusk and night.

- Vite project, publishing to `/docs`, GitHub Pages on
- `world.js`, `sky.js`, `rng.js` and `tuning.js` ported. Chunks built in a worker: `03-world.md`
- Water, terrain, props, light and ground fog from `reference/lookdev`
- The shampan: moves as in `06-things.md`, rides the waves, grounds softly, cruises
- The clock runs. Tide moves the shoreline. The tide strip shows the next 24 hours
- HUD: place sign, tide strip, boat panel, chart window, `tanziro.com`. Diesel falls but refills at zero for now
- Keyboard, and a touch stick

## 2. Catch fish and sell them

**You can now:** find a shoal by its birds, shoot the net, haul it, sort it, ice it, sell it at Alipur and buy diesel for the next day. Close the tab and it is all still there.

- `fish.js`, `market.js`, `run.js` and `save.js` ported
- Shoals with birds, ripples and dark water. Shooting the net, soaking, the haul, sorting
- Hold, ice, freshness. Diesel is real now: tank, cans, the ring on the chart
- Alipur: three calls at the arot, the debt, loading the boat. Every port works the same way
- Let time run
- Title with "Back to sea", New run with seasons, pause, autosave and resume

## 3. Weather

**You can now:** see a storm coming on the strip, run for shelter or ride it out, lose a boat, wash ashore, and end a run with a share card.

- Storms, wind, rain, storm light. The radio, and the signs without one
- Waves that matter: big ones counted down, water aboard, bailing, sea anchor, flooded engine, hull
- Surf on open beaches. Bars that dry. Lee behind chars
- Washed ashore, run ended, share card, past runs, export and import

## 4. Stranded, and the night

**You can now:** run dry 14 km out, sail home under a patched sail, or light a lamp, gather fish under it and wait for a trawler.

- No engine: dry it, sail, row, signal, wait. Rescue and tow
- Things adrift, trawlers that trade, fuel boats
- Glow in the water, the lamp, the dip net, moon and lamp steps
- Cast net, stake net, line

## 5. Camp

**You can now:** beach the boat on a char, walk its shore, find a dry spot in the casuarinas, light a fire, eat, sleep, and see in the morning what the night did.

- `camp.js` ported. Walking ashore, the high-water line on the sand, the spot card
- Tarpaulin, fire, cooking, mooring. The morning card
- Mending the net and the hull by the fire
- Red crabs, birds, turtles nesting in the dry months

## 6. Work that never ends

**You can now:** choose from three offers at any port, race a storm home, tow a dead boat in, spend two days on the far ground, and buy a better net with the money.

- `generator.js` ported as it is. Offers, the task line, stages, the yellow flag on the tide strip
- The eight simple trips first, then the two big ones: `tow` and `deep`. Filter a type out of the offers until it works
- All seven twists
- Boatyard with every step of gear. The full chart with marks and notes
- Closed days. Trips for people instead of fish

## 7. Sound, phone and finish

**You can now:** hear it, play it comfortably on a phone, and leave it to a friend.

- Music: generate with Suno through the built-in browser. Slow instrumentals rooted in bhatiyali: one for the day, one for the lamp, one for storms, one for camp. Long silences between. Crossfade, never loop under 2 minutes
- Sounds from open sources, with each licence in `handover/credits.md`: single-cylinder diesel, water on planks, surf by distance, wind, rain on tarpaulin, gulls, the arot at dawn, a pressure lamp, a trawler's horn. The engine note rises with speed and coughs when the tank is low
- Phone layouts P1 to P6, safe areas, landscape prompt
- Settings, colour-safe warnings, no screen sway, clear type, tap instead of hold, remapping
- Works offline after the first visit
- Share card saved as a PNG
- Detail levels and instancing up to the targets in `AGENTS.md`
- Credits screen from `handover/credits.md`

## 8. Test everything

Now, and only now.

- Port `reference/missions/test.mjs` and run it on the TypeScript version. The figures should match `05-jobs-and-saves.md`
- Unit tests for boat motion, waves on the boat, net cover, haul, needs, saves
- Playwright: open, play 60 s, reload, resume, on desktop and phone sizes
- Check each line in the list below by playing
- Fix, balance, push

### Checklist

| Check | Pass |
|---|---|
| Water you can enter | At least 70% of the frame, averaged over 5 min on each of 10 sea routes |
| Never empty | At least six things in view besides water, at 20 random points at sea |
| Fairness | No hazard appears with under 3 s to react. No storm with under 3 game hours of warning |
| Shelter | Land to hide behind within 27 km, from 100 random points |
| True scale | Kuakata to Char Bijoy is 36 km on the chart and takes about 4 h on the clock at cruise |
| Two ways home | Run dry 14 km out in fair weather: you can get home by sail, and by waiting |
| A storm at level 3 | Riding it in open water costs most hulls a boat. A char's lee saves it |
| First evening | A new player who reads nothing sells fish within 10 min |
| Endless | 200 trips in a row by bot without a dead end |
| Saves | Kill the tab mid-haul and mid-storm: resume as `05-jobs-and-saves.md` says |
| Far from home | Sail 500 km east. Nothing shakes, tears or repeats within view |
| Storage blocked | The game still plays and says it cannot save |
| Speed | 60 fps on a mid-range phone, targets in `AGENTS.md` |
| Watermark | On every screen, never covered |
| Browsers | Chrome, Safari, Firefox, Edge; Android Chrome, iPhone Safari |
