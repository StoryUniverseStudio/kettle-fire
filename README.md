# Kettle fire

A camp kettle for Blender, hung from a pole between two forked stakes.

![A kettle hanging over an unlit campfire](images/preview.jpg)

- **Every piece is separate:** the kettle, the pole and two stakes
- **It really rests:** the pole sits in both forks, and the handle hangs on the pole
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

**The fire isn't included.** The pictures use [Campfire](https://github.com/StoryUniverseStudio/campfire), which fits underneath.

## Quick start

The shapes and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/kettle-fire
python3 asset-format/asset_tool.py fetch kettle-fire
```

Then open one of these, or append the **Kettle fire** collection:

| File | For | Faces |
|---|---|---|
| `Kettle fire.blend` | Changing the pieces | Depends on Detail |
| `Kettle fire - Hero.blend` | Close-ups | 832,082 |
| `Kettle fire - Standard.blend` | Normal shots | 7,454 |
| `Kettle fire - Background.blend` | Filling a scene | 1,050 |

Move or turn it with the empty in the middle, which is at ground level. Made and tested in Blender 5.3. Older versions haven't been tested.

## Putting it over a fire

Put it in the same place as the [Campfire](https://github.com/StoryUniverseStudio/campfire), and turn it 15 degrees so that the stakes miss the ring of stones. The bottom of the kettle is 37.5 cm above the ground.

![The same kettle over a burning campfire](images/burning.jpg)

## Changing it

- **Move, delete or swap** any piece. Nothing else depends on it.
- **Slide the kettle** along the pole. The pole is crooked, so check the height again.
- **Use another kettle or pot.** Move it up or down until its handle rests on the pole.
- **For other shapes,** open `Kettle fire.blend` and change a piece's own modifier.

![The handle resting on the pole](images/handle.jpg)

## What it's made from

| Piece | Repository |
|---|---|
| Kettle | [Camp kettle](https://github.com/StoryUniverseStudio/camp-kettle) |
| Stakes | [Forked stake](https://github.com/StoryUniverseStudio/forked-stake) |
| Pole | [Log](https://github.com/StoryUniverseStudio/log), at 72% of its size |
| Materials | [Tinned iron](https://github.com/StoryUniverseStudio/tinned-iron), [Forged iron](https://github.com/StoryUniverseStudio/forged-iron), [Oak bark](https://github.com/StoryUniverseStudio/bark-oak) and [Oak wood](https://github.com/StoryUniverseStudio/wood-oak) |

**How old is this idea?** The clearest description we found of two forked stakes and a pole is in [an early 1900s camping book](https://bookdome.com/outdoors/Camping-Woodcraft/The-Camp-Fire-Part-2.html). It's plausible for much earlier camps, but we haven't found proof.

## Rebuilding it

`python3 asset-format/asset_tool.py fetch kettle-fire --build` gets everything needed. Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and exact versions of what this needs are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials are made from these, with their colours adjusted.

All textures were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Kettle | Metal 049C | [ambientCG](https://ambientcg.com/a/Metal049C) | Not found | [8K JPG](https://ambientcg.com/get?file=Metal049C_8K-JPG.zip) |
| Handle | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |
| Bark | Bark 012 | [ambientCG](https://ambientcg.com/a/Bark012) | [CC0 Textures](https://cc0-textures.com/t/cc0t-bark-012) | [8K JPG](https://ambientcg.com/get?file=Bark012_8K-JPG.zip) |
| Bare wood | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Cut ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.0.0:** first version
