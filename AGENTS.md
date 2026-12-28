# Kettle fire: notes for AI agents

A kettle on a pole between two forked stakes, made only of ready-made pieces from other repositories. This one holds the layout, not the shapes. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Kettle fire - *.blend` | The layout at each detail level. Every shape and material is linked |
| `Kettle fire.blend` | The same, with a modifier on each piece, for changing it |
| `source/kettle_fire.py` | Which pieces, and where each goes. **This is the master** |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy, math

with bpy.data.libraries.load("Kettle fire - Standard.blend", link=False) as (src, dst):
    dst.collections = ["Kettle fire"]
bpy.context.scene.collection.children.link(dst.collections[0])
bpy.data.objects["Kettle fire"].rotation_euler.z = math.radians(15)   # clears the stones of campfire
```

- **Keep the folders** listed under `open` in `asset.json` beside this one, or it has no shapes. Some Hero shapes are in GitHub releases, so use `asset_tool.py fetch kettle-fire`, which gets those too.

## What to rely on

- **Origin:** an empty called `Kettle fire`, in the middle at ground level. Every piece is its child.
- **Direction:** the pole runs along X, about 1.7 m long and 0.7 m up. The stakes are at X = ±0.68 m.
- **Kettle:** its bottom is 0.375 m above the ground, and it's 3 cm off centre.
- **Objects:** `Kettle fire, kettle`, `pole`, `stake 1` and `stake 2`.
- **Nothing is automatic between pieces.** There are no drivers, constraints or physics.
- **Materials** are set on the objects, not the meshes, in the light files.

## Known traps

- **Meshes are found by name.** Renaming a ready-made piece in `camp-kettle`, `forked-stake` or `log` breaks these files.
- **The places were worked out from the Hero shapes.** At Background the pieces can overlap or miss by several millimetres.
- **The pole is scaled to 0.72,** so its bark is scaled too.
- **It's made for flat ground,** which has to hide the points of the stakes.

## Change it

1. To change the layout, edit `source/kettle_fire.py`. To change a shape, change it in its own repository.
2. Get every repository it needs with `asset_tool.py fetch kettle-fire --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It reads the settings of the ready-made pieces from their own build scripts, and stops if a shape doesn't match.
4. Look at close renders of both forks and of the handle on the pole.
5. Keep object names, the origin and the stake positions the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
