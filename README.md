# Kuakata · Fishing on the Bay of Bengal

[Play Kuakata](https://tanzir71.github.io/kuakata/) in a browser on your computer or phone.

You start at 05:30 on Kuakata beach in southern Bangladesh. Steer a wooden shampan west around the river mouth to Alipur, or head southeast to Char Bijoy. At cruising speed the 36 km crossing takes about four minutes of play, or four hours aboard.

![A shampan off the Bangladesh coast](public/coast.jpg)

## Sailing

Use W and S for ahead and reverse, A and D to turn and Shift to cruise in open water. On a touch screen, drag the stick and double-tap Ahead to cruise. The white line on the tide strip marks the present. Dark columns show night. The chart points north.

## About me

I'm [Tanzir Rahman](https://tanziro.com/). I build games that run in a browser. In Kuakata I wanted the tide to change the choices you make on the water. A shortcut across a sandbar on the way out can leave you waiting for the flood on the way home.

## Development

Use Node.js 22.12 or newer. Run `npm ci` and `npm run dev` for local development. `npm run build` checks TypeScript and writes a static site to `docs/`. GitHub Pages serves that directory on main.

The shoreline is adapted from Bangladesh Bureau of Statistics and OCHA data via geoBoundaries under CC BY 3.0 IGO. Depth, weather and conditions are simulated. Never use the game for navigation. See [credits and licences](handover/credits.md) and [milestone notes](handover/STATUS.md).
