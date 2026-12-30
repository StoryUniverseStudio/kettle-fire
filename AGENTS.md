# Kettle fire: notes for AI agents

A kettle on a pole between two forked stakes, made only of ready-made pieces from other repositories. This one holds the layout, not the shapes. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Kettle fire.json` | The recipe: every setting, part and position. **This is the master** |
| `Kettle fire.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, and which other repositories it needs |

## What to rely on

- **Origin:** an empty called `Kettle fire`, in the middle at ground level. Every piece is its child.
- **Direction:** the pole runs along X, about 1.7 m long and 0.7 m up. The stakes are at X = ±0.68 m.
- **Kettle:** its bottom is 0.375 m above the ground, and it's 3 cm off centre.
- **Objects:** `Kettle fire, kettle`, `pole`, `stake 1` and `stake 2`.
- **Nothing is automatic between pieces.** There are no drivers, constraints or physics.
- **Materials** are set on each piece.
- **Over [Campfire](https://github.com/StoryUniverseStudio/campfire):** put both empties in the same place, and turn this one 15 degrees to clear the stones.

## Known traps

- **The places were worked out from the Hero shapes.** At Background the pieces can overlap or miss by several millimetres.
- **The pole is scaled to 0.72,** so its bark is scaled too.
- **It's made for flat ground,** which has to hide the points of the stakes.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit the recipe, then follow the shared guide. Check both forks, and the handle on the pole.
