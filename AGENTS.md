# Kuakata: rules for Codex

Build a browser game from the files in this folder. Read `handover/02-milestones.md` first, then the other handover files as each milestone needs them.

## Must hold at all times

- **Runs fully in the browser.** Static files only. No server, login, install, database or paid service. It must work from GitHub Pages in a subfolder.
- **Build first, test last.** Every milestone but the last is for building. Do not write unit tests, end-to-end tests, screenshot checks or benchmarks before then. Before each push, only confirm that the build finishes and the page opens and plays without console errors.
- **Always playable.** Every push to `main` is a game the owner can open and play. Never leave a half-built screen reachable: hide it until it works.
- **Keep going.** Do not stop to ask. Take the simplest reading, write it in `handover/STATUS.md`, and carry on.
- Show a small `tanziro.com` link in the bottom right corner on every screen, always, including menus, pause and the share card. Style: `.mark` in `reference/ui/pixel.css`.

## Stack

- Vite, TypeScript (strict), Three.js 0.187.0 pinned, `WebGLRenderer` with GLSL. No WebGPU, no physics library, no UI framework.
- DOM and CSS for all UI. Port `reference/ui`. Do not draw UI in WebGL.
- Custom motion at a fixed 60 Hz step, with drawing interpolated between steps.
- `src/rules` and `src/sim` never import Three.js or touch the page, so they can be saved, resumed and tested.
- `reference/missions` is the rules. Port it without changing its logic. Every number a designer may change stays in `tuning.ts`.

```
src/main.ts        boot, loop, screens
src/rules/         tuning, rng, world, sky, fish, market, camp, generator, run, save (port of reference/missions)
src/sim/           boat motion, waves on the boat, net, lamp, traffic, walking
src/render/        chunks, water, props, boats, people, light, fog, rain, camera
src/ui/            pixel kit, tide strip, HUD, screens, text.en.ts
src/audio/
public/            world data and models, loaded at run time
```

## Publishing

- Build into `/docs` on `main` with `base: './'` and an empty `docs/.nojekyll`. GitHub Pages serves `main` + `/docs`.
- Push straight to `main` after every milestone, and more often if the page still plays. Never use GitHub Actions.
- Keep the handover files out of `/docs`.

## Look

- World: flat-shaded low poly, vertex colours, one shared material, calm natural colours, no texture images. Port `reference/lookdev/look.js` as it is.
- UI: pixel art. One UI pixel is 2 CSS px. Only the type sizes in `pixel.css`. Stepped corners, no rounded corners, no blur, no gradients, no italics. Panels stay small and hug their content. Text is centred on the visible face of its panel: see `handover/04-look-and-ui.md`.
- Lamp yellow marks the one main action on a screen. Red means danger only.
- Do not add decoration, extra colours or glow.

## The sea must feel big, and never empty

- At least 70% of the frame is water the boat can enter, in normal play. Harbour and camp frames may go to 60%.
- Do not scale the map or the clock. One game metre is 10 real metres, one second is one game minute, so every distance and time on screen is true.
- In any view at sea at least six things are visible besides water: gulls, floats, stakes, other boats, bars, foam, driftwood.

## People

- No weapons, pirates, police or enemies. The sea, the clock and the debt are enough.
- Nobody dies. A lost boat means you wash ashore. Anyone in trouble is picked up.
- Turtles, dolphins and closed-season fish go back alive. They cannot be sold.
- Use no real fishermen, boats, traders or accidents.

## Performance targets (checked in the last milestone, but build with them in mind)

- Phone: 60 fps, at most 120 draw calls and 200k triangles. Laptop: 250 calls, 600k triangles.
- Instance everything that repeats. Three detail levels for anything common. Pool anything short-lived. Nothing allocates per frame.
- First playable view within 5 MB.

## Known traps

- Use `THREE.Timer`, not `Clock`; `PCFShadowMap`, not the soft variant.
- Models have the front at +Z and the origin where they touch the ground or water.
- `home.bin` is little-endian int16. Divide by 8 for metres. Water is positive.
- `world.edge()` stops counting at 500 m. Use `world.coast()` for how far out you are.
- `run.t` is game minutes since midnight of day 0. A run starts at 330, which is 05:30.
- Never call `Math.random()` for anything a resumed run must repeat. Use `makeRng`.
- The sea has no end, so keep the scene near zero: see "Far from home" in `handover/03-world.md`.

## Keep this file current

Write `handover/STATUS.md` after every milestone: done, changed from the plan, next. If you resume after a break, read it first.
