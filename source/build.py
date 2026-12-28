"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: bark-oak, camp-kettle, forged-iron, forked-stake, log, tinned-iron and wood-oak.
Change the layout in kettle_fire.py. Don't edit the .blend files by hand.
"""
import ast, bpy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import kettle_fire as model
BESIDE = os.path.dirname(os.path.dirname(HERE))


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Get it with asset_tool.py fetch, from the asset-format repository.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def materials(level):   # linked, so the pictures are only stored once
    big = {'Hero': '', 'Standard': ' - 4K', 'Background': ' - 1K'}[level]; m = {}
    for path, names in (('tinned-iron/Tinned iron' + big, ['Tinned iron']), ('forged-iron/Forged iron' + big, ['Forged iron']), ('bark-oak/Oak bark' + big, ['Oak bark']), ('wood-oak/Oak wood' + (big or ' - 4K'), ['Oak', 'Oak end grain'])): m |= load(path, 'materials', names, True)
    return m


def settings_of(repo, piece):   # read from the script that made the ready-made pieces
    tree = ast.parse(open(os.path.join(BESIDE, repo, 'source', 'build.py'), encoding='utf-8').read()); rows = next(n.value for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == 'READY_MADE')
    return next({'Seed': i + 1, **{k.arg: ast.literal_eval(k.value) for k in r.elts[1].keywords}} for i, r in enumerate(rows.elts) if ast.literal_eval(r.elts[0]) == piece)


def begin():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; col = bpy.data.collections.new(model.NAME); s.collection.children.link(col)
    mid = bpy.data.objects.new(model.NAME, None); mid.empty_display_type = 'PLAIN_AXES'; mid.empty_display_size = .3; col.objects.link(mid); return col, mid


def place(col, mid, name, mesh):
    _, _, _, at, turn, size = model.PIECES[name]; o = bpy.data.objects.new(f'{model.NAME}, {name}', mesh); col.objects.link(o); o.parent = mid; o.location = at; o.rotation_euler = turn; o.scale = (size,) * 3; return o


def save(name): bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


# the adjustable one: every piece keeps its own modifier
col, mid = begin(); m = materials('Standard'); groups = {}
for name, (repo, title, piece, *_) in model.PIECES.items():
    if title not in groups: groups[title] = load(f'{repo}/{title}', 'node_groups', [title], False)[title]; groups[title].asset_clear()
    o = place(col, mid, name, bpy.data.meshes.new(piece)); md = o.modifiers.new(title, 'NODES'); md.node_group = groups[title]; ids = {s.name: s.identifier for s in groups[title].interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for k, v in {**settings_of(repo, piece), 'Detail': 'Standard', **{a: m[b] for a, b in model.MATERIALS[repo].items()}}.items(): getattr(md.properties.inputs, ids[k.replace('_', ' ')]).value = v
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); sizes = {n: len(bpy.data.objects[f'{model.NAME}, {n}'].evaluated_get(dg).data.polygons) for n in model.PIECES}
for x in [x for x in bpy.data.materials if not x.library]: bpy.data.materials.remove(x)
col.asset_mark(); save(model.NAME)
# the light ones: every shape and material is linked
for level in ('Hero', 'Standard', 'Background'):
    col, mid = begin(); m = materials(level)
    for name, (repo, title, piece, *_) in model.PIECES.items():
        me = load(f'{repo}/{title} - {level}', 'meshes', [piece], True)[piece]; o = place(col, mid, name, me); used = {p.material_index for p in me.polygons}
        for i, (slot, was) in enumerate(zip(o.material_slots, list(me.materials))):
            want = model.MATERIALS[repo].get(was.name.split('.')[0])
            if want: slot.link = 'OBJECT'; slot.material = m[want]
            elif i in used: sys.exit(f'{piece} uses {was.name}, which has no material here')
        if level == 'Standard' and len(me.polygons) != sizes[name]: sys.exit(f'{piece} in {repo} does not match its build script. Rebuild it first.')
    col.asset_mark(); print('KETTLE', level, len(col.objects) - 1, 'pieces', sum(len(o.data.polygons) for o in col.objects if o.type == 'MESH'), 'faces'); save(f'{model.NAME} - {level}')
