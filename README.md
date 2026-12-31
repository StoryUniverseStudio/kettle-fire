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

Then link or append the **Kettle fire** collection from `Kettle fire.blend`. It has no scripts inside.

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

You only need this if you change the design. It's described in one file, `Kettle fire.json`, which lists the parts, their settings and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch kettle-fire --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "kettle-fire/Kettle fire.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Kettle fire:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 832,082 |
| Standard | Normal shots | 7,454 |
| Background | Filling a scene | 1,050 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.6.1/RECIPES.md).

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

- **What the AI did:** wrote the recipe, the parts and the program that builds it, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.0.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Kettle fire.json`, instead of its own scripts. Ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.0.1. It looks the same
- **1.0.1:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.0.0:** first version
