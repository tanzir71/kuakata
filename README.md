# Kuakata · Fishing and sailing on the Bay of Bengal

[Play Kuakata in your browser](https://tanzir71.github.io/kuakata/)

At 05:30 on Kuakata beach, you have a wooden shampan, a tank of diesel and a debt of Tk 45,000. Follow the birds to a shoal, take your catch to the fish auction at Alipur, or carry passengers to a river island. The tide changes the way home.

![A shampan and working boats near the beach on the Bangladesh coast](public/coast.jpg)

## Make your first sale

1. Choose **New run** and **Set out**. On the first dry-season morning, the bow points toward a shoal. Push off and follow the arrow.
2. Shoot the drift net when the prompt appears. Cross the shoal and let go. Hold **Wait** to speed up the soak.
3. Start the haul. Pull as the boat drops and rest as it rises. Release any protected catch, then stow the fish.
4. Follow the new route west around the headland and up the river to Alipur. Enter the **arot**, the local fish market. You can accept a bid or wait for the next call.

## Controls

| Action | Keyboard | Touch |
| --- | --- | --- |
| Ahead, reverse | W, S | Hold Ahead, slide down to reverse |
| Steer | A, D | Drag the stick |
| Cruise | Shift | Tap Cruise |
| Work the net, trade or dock | E | Use the yellow action button |
| Anchor and speed up time | Hold Space | Hold Wait |
| Open the chart | M | Tap the small chart |
| Look for work at a landing | J | Work |
| Fishing gear | G | Gear |
| Go ashore | H | Ashore |
| Pause or change settings | Esc | Tap the place name |

The chart points north. One second of sailing advances the clock by one minute. At cruise speed, the 36 km crossing to Char Bijoy takes about four minutes of play. Hold or hover over the tide strip to read the water level at a particular hour.

On a phone, play in landscape. The game saves in your browser when storage is available. After the first complete download you can reopen it offline. **Past runs** lets you export and import your history.

## About me

I'm [Tanzir Rahman](https://tanziro.com/). I make games you can play in a browser. I built Kuakata around a question I wanted to face on every trip home. Can I take the shortcut over the sandbar with a full hold, or will the falling tide leave me there until morning?

## Development

Use Node.js 22.12 or newer. Run `npm ci` and `npm run dev` for local development. The game uses TypeScript, Three.js and WebGL. The simulation advances at 60 steps per second independently of the display.

- `npm run build` checks TypeScript and writes the static site to `docs/`. GitHub Pages serves that directory on `main`.
- `npm test` runs the simulation and sea-view checks.
- `npm run test:rules` runs the port of the mission generator and economy checks.
- `npm run test:play` exercises the built site in Chrome, Edge, Firefox and WebKit, including touch emulation. Build first and install the Playwright Firefox and WebKit binaries with `npx playwright install firefox webkit`. The Chrome and Edge projects use the installed browsers.

The home coastline is adapted from Bangladesh Bureau of Statistics and OCHA data via geoBoundaries under CC BY 3.0 IGO. Water depth, weather and prices are simulated. Never use this game for navigation.

[Credits and licences](handover/credits.md) · [Milestone notes and test results](handover/STATUS.md)
