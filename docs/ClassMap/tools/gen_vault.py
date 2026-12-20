#!/usr/bin/env python3
"""Build the Apolune class-map vault (markdown + canvas patches) from classes.json.

Usage: gen_vault.py <classes.json> <vault dir> <patches.json> <graph.json>
"""
import json, math, os, re, sys, unicodedata
from collections import Counter, defaultdict

data_path, vault, patch_out, graph_out = sys.argv[1:5]
D = json.load(open(data_path))
C = {c['name']: c for c in D['classes']}
EDGES = D['edges']
LISTBASE = {'ListItem', 'LinkedList'}

# ---------------------------------------------------------------- subsystems
SUB_OF_FILTER2 = {
    'System': 'Core and Platform', 'Time': 'Core and Platform', 'Tools': 'Core and Platform',
    'Application': 'Core and Platform', 'Randomness': 'Core and Platform', 'Abstractions': 'Core and Platform',
    'Utility': 'Core and Platform', 'Video': 'Core and Platform',
    'Data': 'Data and Color', 'Data Structures': 'Data and Color', 'Color': 'Data and Color',
    '2D': '2D', '2.5D': '2D', '3D': '3D', 'GL': 'OpenGL', 'Shaders': 'Shaders',
    'Lighting': 'Lighting and Particles', 'Particles': 'Lighting and Particles',
    'Physics': 'Physics', 'Proce55': 'Proce55 Processes', 'Interface': 'Interface and GUI',
    'Fonts': 'Fonts', 'Audio': 'Audio', 'Language': 'Language and Scripting',
    'Examples and Tests': 'Examples and Tests', 'Vintage': 'Lost and Found',
}


def subsystem(f):
    p = f.split('\\')
    if p[0] == 'Application':
        return 'Application and Game'
    if p[0] == 'Lost and Found':
        return 'Lost and Found'
    if p[0] == 'Not In Project':
        return 'Not In Project'
    if len(p) == 1:
        return 'Core and Platform'
    return SUB_OF_FILTER2.get(p[1], 'Core and Platform')


def section(f):
    """The filter path below the subsystem, used as the first group level."""
    p = f.split('\\')
    if p[0] in ('Application', 'Lost and Found', 'Not In Project'):
        rest = p[1:] if p[0] != 'Lost and Found' else []
        return ' / '.join(rest) or {'Application': 'Application', 'Lost and Found': 'Lost and Found',
                                    'Not In Project': 'Not in project'}[p[0]]
    if len(p) == 1:
        return 'Framework root'
    if p[1] == 'Vintage':
        return 'Vintage'
    return ' / '.join(p[1:])


LAYERS = [
    ('Foundation', '#8b949e', ['Core and Platform', 'Data and Color']),
    ('Rendering', '#58a6ff', ['OpenGL', 'Shaders', 'Lighting and Particles', 'Fonts']),
    ('Worlds and simulation', '#45c4b0', ['2D', '3D', 'Physics', 'Proce55 Processes']),
    ('Interaction', '#da70d6', ['Interface and GUI', 'Audio', 'Language and Scripting']),
    ('Product', '#ffa657', ['Application and Game', 'Examples and Tests']),
    ('Outside the build', '#e8604c', ['Lost and Found', 'Not In Project']),
]
SUB_ORDER = [s for _, _, subs in LAYERS for s in subs]
SUB_COLOR = {s: col for _, col, subs in LAYERS for s in subs}

for c in C.values():
    c['sub'] = subsystem(c['filter'])
    c['sec'] = section(c['filter'])

# ---------------------------------------------------------------- relations
indeg = Counter(e['to'] for e in EDGES)
HUBS = {k for k, v in indeg.items() if v >= 40}


def ancestors(n, seen=None):
    seen = seen or set()
    for b in C.get(n, {}).get('bases', []):
        if b in C and b not in seen:
            seen.add(b)
            ancestors(b, seen)
    return seen


ANC = {n: ancestors(n) for n in C}

# Headings must be unique once case and underscores are folded into anchors.
HEAD, _seen = {}, Counter()
for n in sorted(C):
    k = n.lower().replace('_', '')
    HEAD[n] = n if not _seen[k] else f"{n} ({C[n]['file']})"
    _seen[k] += 1
children = defaultdict(list)
for n, c in C.items():
    for b in c['bases']:
        if b in C:
            children[b].append(n)


def node_type(n):
    a = ANC[n] | {n}
    if n in ('GLSLShader',) or 'GLSLShader' in a:
        return 'effect'
    if 'GLWindow' in a:
        return 'scene'
    if 'Proce55or' in a:
        return 'actor'
    if 'BoundFunction' in a:
        return 'action'
    if n.endswith('Handle') and 'ListItem' in a:
        return 'line'
    if 'LinkedList' in a:
        return 'prop'
    if 'ListItem' in a:
        return 'thing'
    return 'note'


TYPE_LEGEND = [
    ('note', '✎', 'plain class or struct'),
    ('thing', '◉', 'list item (derives from ListItem)'),
    ('prop', '▣', 'list (derives from LinkedList)'),
    ('line', '➖', 'handle: a list item that points at another object'),
    ('scene', '▶', 'window or screen (derives from GLWindow)'),
    ('actor', '🎭', 'Proce55or: an object living in a window'),
    ('effect', '⇒', 'GLSL shader (derives from GLSLShader)'),
    ('action', '⚡', 'Alacrity bound function'),
    ('location', '⌖', 'class that lives in another subsystem (link card)'),
]


def slug(text):
    t = unicodedata.normalize('NFKD', str(text))
    t = re.sub(r'[\u0300-\u036f]', '', t).lower()
    t = re.sub(r'[^\w\s-]', '', t, flags=re.UNICODE).replace('_', '')
    t = re.sub(r'\s+', '-', t.strip())
    return re.sub(r'-{2,}', '-', t)


# ---------------------------------------------------------------- layout
CW, CH, GX, GY = 300, 260, 96, 76
GPAD, GTAB, GGAP = 34, 46, 70     # group padding, tab head room, gap between boxes
TOP = 26 + 150 + 76 + 40          # below the intro card


def grid(items, cols=None):
    n = len(items)
    cols = cols or max(1, min(n, math.ceil(math.sqrt(n * 1.6))))
    pos = {it: ((i % cols) * (CW + GX), (i // cols) * (CH + GY)) for i, it in enumerate(items)}
    rows = math.ceil(n / cols)
    return pos, cols * CW + (cols - 1) * GX, rows * CH + (rows - 1) * GY


def topo(names):
    """Bases before derived classes, then alphabetical."""
    names = sorted(names, key=lambda n: (len(ANC[n] & set(names)), n.lower()))
    return names


class Box:
    def __init__(self, w, h, place):
        self.w, self.h, self.place = w, h, place   # place(x, y) -> writes positions


def pack(boxes, target_w):
    """Shelf-pack boxes; returns positions list and total size."""
    boxes = sorted(boxes, key=lambda b: -b.h)
    x = y = shelf_h = 0
    placed, maxw = [], 0
    for b in boxes:
        if x > 0 and x + b.w > target_w:
            x, y = 0, y + shelf_h + GGAP
            shelf_h = 0
        placed.append((b, x, y))
        x += b.w + GGAP
        shelf_h = max(shelf_h, b.h)
        maxw = max(maxw, x - GGAP)
    return placed, maxw, y + shelf_h


PALETTE = ['#58a6ff', '#57d364', '#d29922', '#da70d6', '#45c4b0', '#f97066', '#ffa657', '#9575cd',
           '#8ecae6', '#e3b341', '#f778ba', '#3fb68b', '#ec407a', '#00bcd4', '#a9d15e', '#ff7043']

# ---------------------------------------------------------------- per subsystem
os.makedirs(os.path.join(vault, 'Canvases'), exist_ok=True)
os.makedirs(os.path.join(vault, 'Diagrams'), exist_ok=True)
patches = {}
by_sub = defaultdict(list)
for n, c in C.items():
    by_sub[c['sub']].append(n)


def fmt_list(names, home):
    out = []
    for n in sorted(names, key=str.lower):
        if n in C and C[n]['sub'] != home:
            out.append(f"[[Canvases/{C[n]['sub']}#{HEAD[n]}]]")
        else:
            out.append(f'`{n}`')
    return ', '.join(out)


cross = Counter()      # (subA, subB, kind) -> count, for the top map
for e in EDGES:
    a, b = C[e['from']], C[e['to']]
    if a['sub'] != b['sub']:
        cross[(a['sub'], b['sub'], 'member')] += 1
for n, c in C.items():
    for b in c['bases']:
        if b in C and b not in LISTBASE and C[b]['sub'] != c['sub']:
            cross[(c['sub'], C[b]['sub'], 'inherit')] += 1

for sub in SUB_ORDER:
    names = by_sub[sub]
    nameset = set(names)
    out_members = defaultdict(lambda: defaultdict(set))
    for e in EDGES:
        if e['from'] in nameset:
            out_members[e['from']][e['kind']].add(e['to'])

    # proxies: classes elsewhere that this subsystem inherits from or points at
    proxies = set()
    for n in names:
        for b in C[n]['bases']:
            if b in C and b not in LISTBASE and b not in nameset:
                proxies.add(b)
        for kind, tos in out_members[n].items():
            for t in tos:
                if t not in nameset and t not in HUBS:
                    proxies.add(t)
    proxy_head = {p: f'{HEAD[p]} (in {C[p]["sub"]})' for p in proxies}

    def anchor(n):
        return slug(proxy_head[n]) if n in proxy_head and n not in nameset else slug(HEAD[n])

    # ---- markdown
    lines = ['---', f'title: {sub}', f"color: '{SUB_COLOR[sub]}'", 'tags: [class-map, canvas]', '---', '',
             f'**{sub}**: {len(names)} classes from the Apolune engine, one card each. '
             f'[[Home|Back to the subsystem map]] · [[Diagrams/{sub}|Mermaid class diagrams]]', '',
             'Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a '
             'member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it '
             'points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. '
             f'Very common types ({", ".join(sorted(HUBS))}) are listed on each card instead of wired, '
             'because hundreds of wires to them would hide everything else.', '']
    order = sorted(names, key=lambda n: (C[n]['sec'], C[n]['file'].lower(), n.lower()))
    for n in order:
        c = C[n]
        bases = [b for b in c['bases']]
        decl = f"{c['kind']} {n}" + (f" : {', '.join(bases)}" if bases else '')
        lines.append(f'## {HEAD[n]}')
        lines.append(f"`{decl}`  ")
        lines.append(f"{c['file']} line {c['line']} · {c['filter'].replace(chr(92), ' / ')}"
                     + (' · template' if c.get('template') else ''))
        m = out_members[n]
        many = m.get('owns-many', set())
        own = m.get('owns', set()) - many
        ref = m.get('refs', set()) - many - own
        hubs_used = sorted((own | ref | many) & HUBS)
        if many - HUBS:
            lines.append(f"- Holds a list of {fmt_list(many - HUBS, sub)}")
        if own - HUBS:
            lines.append(f"- Contains {fmt_list(own - HUBS, sub)}")
        if ref - HUBS:
            lines.append(f"- References {fmt_list(ref - HUBS, sub)}")
        if hubs_used:
            lines.append(f"- Uses {', '.join('`'+h+'`' for h in hubs_used)}")
        kids = children.get(n, [])
        if kids:
            lines.append(f"- {len(kids)} derived class{'es' if len(kids) != 1 else ''}")
        lines.append('')
    if proxies:
        for p in sorted(proxies, key=str.lower):
            lines.append(f'## {proxy_head[p]}')
            pc = C[p]
            lines.append(f"Defined in [[Canvases/{pc['sub']}#{HEAD[p]}]] ({pc['file']} line {pc['line']}).")
            lines.append('')
    with open(os.path.join(vault, 'Canvases', f'{sub}.md'), 'w') as fh:
        fh.write('\n'.join(lines))

    # ---- groups and layout
    positions, groups, types, relations, notes = {}, {}, {}, {}, {}
    secs = defaultdict(lambda: defaultdict(list))
    for n in names:
        secs[C[n]['sec']][C[n]['file']].append(n)
    sec_boxes = []
    for si, (sec, files) in enumerate(sorted(secs.items())):
        color = PALETTE[(SUB_ORDER.index(sub) * 3 + si) % len(PALETTE)]
        gid = 'g-' + slug(sec)[:40] or 'g-root'
        child_ids, loose = [], []
        inner = []
        multi = [(f, ns) for f, ns in files.items() if len(ns) >= 2]
        single = [ns[0] for f, ns in files.items() if len(ns) < 2]
        one_file = len(files) == 1
        for f, ns in sorted(multi):
            items = topo(ns)
            pos, w, h = grid(items)
            if one_file:
                # a section that is one file needs no second box
                inner.append(Box(w, h, (lambda pos: lambda x, y: positions.update(
                    {anchor(k): {'x': x + px, 'y': y + py} for k, (px, py) in pos.items()}))(pos)))
                loose.extend(items)
                continue
            fid = f"{gid}--{slug(os.path.splitext(f)[0])[:40]}"
            groups[fid] = {'id': fid, 'name': f, 'color': color, 'icon': '▤',
                           'members': [anchor(k) for k in items], 'children': []}
            child_ids.append(fid)
            inner.append(Box(w + 2 * GPAD, h + 2 * GPAD + GTAB, (lambda pos: lambda x, y: positions.update(
                {anchor(k): {'x': x + GPAD + px, 'y': y + GPAD + GTAB + py} for k, (px, py) in pos.items()}))(pos)))
        if single:
            items = topo(single)
            pos, w, h = grid(items)
            inner.append(Box(w, h, (lambda pos: lambda x, y: positions.update(
                {anchor(k): {'x': x + px, 'y': y + py} for k, (px, py) in pos.items()}))(pos)))
            loose.extend(items)
        area = sum(b.w * b.h for b in inner)
        target = max(max(b.w for b in inner), math.sqrt(area) * 1.5)
        placed, w, h = pack(inner, target)
        total = len(loose) + sum(len(groups[g]['members']) for g in child_ids)
        if total >= 2:
            groups[gid] = {'id': gid, 'name': f'{sec} ({total})', 'color': color, 'icon': '▦',
                           'members': [anchor(k) for k in loose], 'children': child_ids}
        bw, bh = w + 2 * GPAD, h + 2 * GPAD + GTAB

        def place_sec(x, y, placed=placed):
            for b, bx, by in placed:
                b.place(x + GPAD + bx, y + GPAD + GTAB + by)
        sec_boxes.append(Box(bw, bh, place_sec))
    if proxies:
        items = sorted(proxies, key=lambda p: (C[p]['sub'], p.lower()))
        pos, w, h = grid(items)
        groups['g-elsewhere'] = {'id': 'g-elsewhere', 'name': f'Elsewhere ({len(items)})', 'color': '#f778ba',
                                 'icon': '⌖', 'members': [anchor(k) for k in items], 'children': []}
        sec_boxes.append(Box(w + 2 * GPAD, h + 2 * GPAD + GTAB, lambda x, y, pos=pos: positions.update(
            {anchor(k): {'x': x + GPAD + px, 'y': y + GPAD + GTAB + py} for k, (px, py) in pos.items()})))
    area = sum(b.w * b.h for b in sec_boxes)
    target = max(max(b.w for b in sec_boxes), math.sqrt(area) * 1.6)
    placed, W, H = pack(sec_boxes, target)
    for b, x, y in placed:
        b.place(26 + x, TOP + y)

    for n in names:
        types[anchor(n)] = node_type(n)
    for p in proxies:
        types[anchor(p)] = 'location'
    allnodes = nameset | proxies
    for n in names:
        for b in C[n]['bases']:
            if b in allnodes and b not in LISTBASE:
                relations[f'{anchor(b)}->{anchor(n)}'] = 'parent'
        for kind, tos in out_members[n].items():
            for t in tos:
                if t in HUBS or t not in allnodes:
                    continue
                key = f'{anchor(n)}->{anchor(t)}'
                rev = f'{anchor(t)}->{anchor(n)}'
                if key in relations or rev in relations:
                    continue
                relations[key] = 'contains' if kind in ('owns', 'owns-many') else 'references'
                if kind == 'owns-many':
                    notes[key] = f'{n} holds a list of {t}'
    patches[f'Canvases/{sub}.md'] = {
        'positions': positions, 'groups': groups, 'types': types, 'relations': relations,
        'bondNotes': notes, 'routing': 'curve',
    }
    print(f'{sub}: {len(names)} classes, {len(proxies)} link cards, {len(groups)} groups, '
          f'{len(relations)} bonds, canvas {W}x{H}')

# ---------------------------------------------------------------- Home (top map)
home = ['---', 'title: Apolune class map', "color: '#ffd700'", 'tags: [class-map, home]', '---', '',
        f'**Apolune class map.** {len(C)} classes and structs from `LAGameStudio/apolune`, sorted into '
        f'{len(SUB_ORDER)} subsystems that follow the Visual Studio filters. Each card below opens a canvas of '
        'that subsystem, where every class is a card. A wire between two subsystems carries the number of '
        'inheritance and member links that cross it. [[Subsystem Diagram]] has the same map in Mermaid, '
        'and [[Legend]] explains card icons and wire kinds.', '']
sub_classes = {s: by_sub[s] for s in SUB_ORDER}
for s in SUB_ORDER:
    ns = sub_classes[s]
    top = sorted(ns, key=lambda n: -(len(children.get(n, [])) + indeg.get(n, 0)))[:6]
    secs = Counter(C[n]['sec'] for n in ns)
    home.append(f'## {s}')
    home.append(f'**{len(ns)} classes.** Open [[Canvases/{s}|the {s} canvas]] or its [[Diagrams/{s}|Mermaid diagrams]].  ')
    home.append('Most connected: ' + ', '.join(f'`{n}`' for n in top) + '.  ')
    home.append('Sections: ' + ', '.join(f'{k} ({v})' for k, v in secs.most_common(8))
                + ('…' if len(secs) > 8 else '') + '.')
    home.append('')
with open(os.path.join(vault, 'Home.md'), 'w') as fh:
    fh.write('\n'.join(home))

hpos, hgroups, hrel, hnotes, htypes = {}, {}, {}, {}, {}
y = TOP + 160
for li, (layer, color, subs) in enumerate(reversed(LAYERS)):
    gid = 'g-' + slug(layer)
    hgroups[gid] = {'id': gid, 'name': layer, 'color': color, 'icon': '▦',
                    'members': [slug(s) for s in subs], 'children': []}
    for i, s in enumerate(subs):
        hpos[slug(s)] = {'x': 26 + GPAD + i * (CW + GX + 40), 'y': y + GPAD + GTAB}
        htypes[slug(s)] = 'place'
    y += CH + 2 * GPAD + GTAB + GGAP + 60
pairs = defaultdict(lambda: {'inherit': 0, 'member': 0})
for (a, b, k), v in cross.items():
    pairs[(a, b)][k] += v
for (a, b), v in pairs.items():
    tot = v['inherit'] + v['member']
    if tot < 3:
        continue
    key, rev = f'{slug(a)}->{slug(b)}', f'{slug(b)}->{slug(a)}'
    if rev in hrel:
        hnotes[rev] += f"; back: {v['inherit']} inheritance, {v['member']} member"
        continue
    hrel[key] = 'parent' if v['inherit'] > v['member'] else ('references' if tot < 25 else 'affects')
    hnotes[key] = f"{a} uses {b}: {v['inherit']} inheritance, {v['member']} member links"
patches['Home.md'] = {'positions': hpos, 'groups': hgroups, 'relations': hrel, 'bondNotes': hnotes,
                      'types': htypes, 'routing': 'curve'}

# ---------------------------------------------------------------- Legend
leg = ['---', 'title: Legend', 'tags: [class-map]', '---', '', '# Legend', '', '## Card icons', '',
       '| Icon | Meaning |', '| --- | --- |']
leg += [f'| {i} | {m} |' for _, i, m in TYPE_LEGEND]
leg += ['', '## Wires', '',
        '| Wire word | Meaning |', '| --- | --- |',
        '| Parent | base class → derived class |',
        '| Contains | owner → member held by value, `Zdis<>`/`Zdisposable<>`, or as a ONE/MANY list (the bond note says "holds a list of") |',
        '| References | class → class it points at through `Zp<>`, `Zpointer<>` or a raw pointer |',
        '| Affects (home map) | 25 or more links between two subsystems |',
        '', '## Groups', '',
        'Each canvas groups cards by Visual Studio filter, then by header file when a filter holds several files. '
        'The **Elsewhere** group holds link cards for classes defined in another subsystem. Collapse a group '
        'from its tab to fold it into one summary card.', '',
        '## What is left out', '',
        f'- Wires to `ListItem` and `LinkedList` (the card icon shows them instead) and to the very common types '
        f'{", ".join("`"+h+"`" for h in sorted(HUBS))}.',
        '- Relationships through function parameters and local variables: only base classes and data members count.',
        '- Classes declared only inside `.cpp` files, and forward declarations.',
        '', '## How it was made', '',
        '`tools/extract_classes.py` reads every header and expands the engine\'s ONE/MANY/DONE list macros into '
        'the classes they declare (`Foo`, `FooHandle`, `FooHandles`, `Foos`). `tools/gen_vault.py` writes this '
        'vault and `tools/apply_canvas.mjs` lays out the canvases through the Macusanite API. Run all three again '
        'after the code changes.']
with open(os.path.join(vault, 'Legend.md'), 'w') as fh:
    fh.write('\n'.join(leg))

json.dump(patches, open(patch_out, 'w'))

# ---------------------------------------------------------------- graph data for the web page
gnodes = [{'id': n, 'sub': C[n]['sub'], 'sec': C[n]['sec'], 'file': C[n]['file'], 'line': C[n]['line'],
           'type': node_type(n), 'bases': C[n]['bases']} for n in C]
gedges = []
for n, c in C.items():
    for b in c['bases']:
        if b in C:
            gedges.append([b, n, 'inherit'])
for e in EDGES:
    gedges.append([e['from'], e['to'], e['kind']])
json.dump({'subs': [[s, SUB_COLOR[s]] for s in SUB_ORDER], 'layers': [[l, c, s] for l, c, s in LAYERS],
           'hubs': sorted(HUBS), 'nodes': gnodes, 'edges': gedges}, open(graph_out, 'w'), separators=(',', ':'))
print('cross-subsystem pairs on home map:', len(hrel))
