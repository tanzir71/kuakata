# Kuakata

You work a shampan off the beach at Kuakata. Catch fish, sell them at Alipur, buy diesel, and be somewhere dry before the storm. The sea and the work never run out.

## Start Codex

1. Open this folder in Codex. It reads `AGENTS.md` by itself.
2. Paste:

```
Read AGENTS.md, then handover/02-milestones.md. Build milestone 1 now and push it to main so I can play it on GitHub Pages. Then carry on through the other build milestones without stopping, pushing each one. Do not write tests or polish checks until the last milestone. After each push, tell me the link, what I can play now, and anything you changed from the handover.
```

For a long unattended run, put the same text after `/goal`.

3. After milestone 1 you can open the page, push off from the beach and sail. After milestone 2 you can earn a living.

## See the target before any code

From this folder run `npx serve .` and open:

- `reference/ui/index.html`: every screen, the phone layouts and the pixel kit, as live HTML and CSS
- `reference/lookdev/index.html?shot=sail`: the 3D look, drawn by the real engine. Also try `surf`, `lamp`, `storm`, `camp`

Figma: https://www.figma.com/design/H4TEUETT1VcSEgyEBCYPw4/Kuakata

## What is here

| Folder | What |
|---|---|
| `AGENTS.md` | Rules Codex follows |
| `handover/` | Game, milestones, world, look and UI, rules and saves, boats and sea, research, credits, open gaps |
| `public/world/` | The real coast, Patharghata to Char Kukri Mukri, 2.1 MB |
| `public/models/` | 82 GLB models, 2.3 MB |
| `reference/ui/` | The UI to port |
| `reference/missions/` | The rules to port: sea, tide, storms, fish, prices, camp, work, saves |
| `reference/lookdev/` | Water, terrain, light and staged frames to port |
| `handover/tools/` | Scripts that made the map, models and pixel art |

Music and sound effects are not included. Milestone 7 covers them.

Read `handover/open-gaps.md` before you decide what to change. The numbers have been played by a bot, never by a person.
