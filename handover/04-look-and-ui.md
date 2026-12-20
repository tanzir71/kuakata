# Look and UI

Two layers that stay separate: a calm low-poly world, and a crisp pixel-art interface on top.

Figma: https://www.figma.com/design/H4TEUETT1VcSEgyEBCYPw4/Kuakata

| Figma page | What |
|---|---|
| [Screens](https://www.figma.com/design/H4TEUETT1VcSEgyEBCYPw4/Kuakata?node-id=0-1) | 24 screens at 1440 x 810 |
| [Phone](https://www.figma.com/design/H4TEUETT1VcSEgyEBCYPw4/Kuakata?node-id=3-25) | 6 layouts at 844 x 390 |
| [Pixel kit](https://www.figma.com/design/H4TEUETT1VcSEgyEBCYPw4/Kuakata?node-id=3-26) | Colour, tide strip, type, panels, buttons, HUD parts, icons, catch, as components |
| [Asset kit](https://www.figma.com/design/H4TEUETT1VcSEgyEBCYPw4/Kuakata?node-id=3-27) | All 82 models |
| [Renders](https://www.figma.com/design/H4TEUETT1VcSEgyEBCYPw4/Kuakata?node-id=3-28) | 15 engine frames without UI |

The same screens are live HTML in `reference/ui`. **Where Figma and the HTML differ, follow the HTML.** PNGs are in `handover/screens`.

## The pixel UI

Port `pixel.css`, `pixel.js`, `parts.js`, `parts_game.js` and `icons.js`. Take markup from `screens.js`.

- **Grid.** One UI pixel is 2 CSS px. On screens under 900 px wide, keep 2 px and use the phone layouts. Over 2,200 px wide, scale the whole UI by 1.5 or 2, nothing between.
- **Size.** Panels hug their content. Make room by cutting words, not by growing the panel. At sea the HUD is the place sign, tide strip, purse, boat panel and chart window, plus one line of keys that fades after the third time you have done a thing.
- **Type.** Jersey 10 at 18.667 for detail, 37.333 for scores and card titles, 56 for page titles, 74.667 for the final score. Jersey 15 at 27 px for names, labels and buttons. These sizes land on whole pixels. Use no others.
- **Bangla.** `bangla()` draws Anek Bangla Bold at 14, 18 or 20 px, keeps only solid pixels and scales them up. Cache the result per string. Always set `aria-label`.
- **Panels.** `panelCss()` gives nine 9-slice borders: ink, paper, line, pick, slot, mustard, red, teal, mint. Generate once at start. The frame is drawn 12 px deep and takes 8 px of layout.
- **Vertical centring.** Centre text on the face you can see. Flat panels (ink, line, pick, slot) get equal padding above and below. Bevelled ones (paper, mustard, red, teal, mint) get 4 px more below, because the lip eats 4 px. `pd()` in `parts.js` does this. Put text in a flex row, never as bare inline text, or the browser adds stray line height.
- **Buttons, chips and one-line tags** are 38 to 42 px high.
- **Icons** are 24 px, drawn on a 12 by 12 grid. Pickers may use 48 px.
- **Sprites** are made from the 3D models and always shown at their own size, so one sprite pixel is 2 px. Never scale them.
- **Motion.** Steps, not easing: 2 to 4 frames for a press, a blink or a panel opening. Numbers count up in steps.
- **Clear type.** A setting that swaps the pixel fonts for Anek Bangla at 16 px and up.

### The tide strip

The one new part, and the one thing to learn. It is the next 24 hours, one column every 8 game minutes, 180 columns.

| Seen | Means |
|---|---|
| White line near the left | Now. Two hours of the past stay in view |
| The curve | Height of the tide |
| Dark behind it | Night |
| Red hatching | A storm you know of. Nothing is drawn before you could know |
| Yellow flag | When the trip you took is due |

Right of it: the next turn of the tide and its time. `tideStrip()` in `parts_game.js` draws it and `reference/ui/data.json` shows the shape of its input. Redraw it when the column changes, not every frame. Hovering or holding on it reads out that hour.

### Colours

| Colour | In code | Hex | Use |
|---|---|---|---|
| ink | ink | #14223A | Panels, outlines |
| raise | raise | #27405E | Insets |
| paper | paper | #F1EFE4 | Cards, main text |
| shade | shade | #C9C7B3 | Lower edge of paper |
| muted | muted | #A9BDCC | Second text on ink |
| muted on paper | mutedPaper | #526579 | Second text on paper |
| lamp | mustard | #F3C34F | The one main action, diesel, your due hour |
| red | red | #D94B38 | Danger only |
| sea | teal | #2B7391 | Water on the chart, calm accents |
| mint | mint | #8CCBB4 | Hull, safe, kind |
| orange | orange | #E9925C | Strength |
| sky | sky | #93CFE4 | Ice, freshness |

**Watermark.** `tanziro.com` in the bottom right of every screen, 24 px from the side and 12 px from the bottom, 80% opacity with a faint dark edge so it reads on any ground. It links to https://tanziro.com. The chart window sits above it.

## The 3D world

Port from `reference/lookdev`: `look.js` holds the palettes, seven moods (dawn, day, dusk, night, fogm for fog, grey before a storm, storm), ground fog, lamp and fire light, glow in the water, and the water shader with its breakers. `shots.js` holds the net line, shoal, flock, rain, smoke and spray, each small enough to port as it stands.

- **Moods blend** over 40 game minutes. `sky.light()` and `sky.force()` choose them.
- **Camera:** orthographic, offset (1, 1, 1). It leans toward open water, so the boat sits off centre, away from the nearer shore. Ease between heights over 0.8 s.

| Doing | View height m |
|---|---|
| Sailing | 56 |
| Cruising, or a storm is coming | 92 |
| Crossing surf, riding a storm, adrift | 48 to 52 |
| Shooting the net | 66 |
| Hauling | 34 |
| Under the lamp | 58 |
| Alongside a trawler or at the arot | 50 to 58 |
| Choosing a camp, at camp | 46, 37 |

- One sun, one shadow map that follows the camera and snaps to its texels.
- Fog is a ring on the ground around the player, not depth fog.
- **Night.** The world drops to 42% and only lamp, fire and glow lift it. Keep the shoreline foam visible: it is how you read the coast in the dark.
- **Waves.** `WAVES` in `look.js` is one definition, used by the shader and by `heightAt()` for the boat. Never let the two drift apart. Amplitude follows `sky.waveAt()`: draw it 1.3 times larger than the number so it reads from above.
- Boats are drawn larger than modelled (`DRAW` in `scene.js`, shampan 1.35) so people read at this distance. Collisions use the same factor.

### Models

82 GLBs, 29,638 triangles, 2.3 MB. `public/models/manifest.json` lists sizes, mesh names and sockets.

- One double-sided vertex-colour material with shading baked in. Keep it to one material.
- `shampan` has parts to show or hide: `hood`, `net_pile`, `lamp_pole`, `mast`, `sail`, `engine`, and sockets for crew, cargo, lamp, smoke and wake.
- Gear shows on the boat: a longer net is a bigger pile, the LED bar replaces the lamp, the radio has an aerial.
- New models: add to `handover/tools/models/kuakata.py` in the same style and run `build_assets.py`.

The look reference is not optimised. Treat it as the picture to match, not the way to draw it.
