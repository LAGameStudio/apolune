#!/usr/bin/env python3
"""Write Mermaid class diagrams for the class-map vault.

Usage: gen_mermaid.py <graph.json> <vault dir>
Writes Diagrams/<subsystem>.md (one classDiagram per section, split into
chunks of at most CHUNK classes, header files as namespaces),
Subsystem Diagram.md, and All classes.mmd.
"""
import json, os, re, sys
from collections import Counter, defaultdict

G = json.load(open(sys.argv[1]))
vault = sys.argv[2]
N = {n['id']: n for n in G['nodes']}
HUBS = set(G['hubs'])
SKIP = HUBS | {'ListItem', 'LinkedList'}
CHUNK = 70
ARROW = {'inherit': '<|--', 'owns': '*--', 'owns-many': '*--', 'refs': 'o--'}

out_e = defaultdict(list)
for a, b, k in G['edges']:
    if b in SKIP and k != 'inherit':
        continue
    if a in SKIP and k == 'inherit':
        continue
    out_e[a].append((b, k)) if k != 'inherit' else None
    if k == 'inherit':
        out_e[a].append((b, 'child'))     # a is base of b


def ns_name(f):
    return 'file_' + re.sub(r'\W', '_', f)


def edge_line(a, b, k):
    if k == 'child':
        return f'  {a} <|-- {b}'
    if k == 'owns-many':
        return f'  {a} "1" *-- "many" {b} : list'
    return f'  {a} {ARROW[k]} {b}'


def diagram(names, title=None):
    names = set(names)
    lines = ['```mermaid', 'classDiagram', '  direction LR'] if True else []
    by_file = defaultdict(list)
    for n in sorted(names):
        by_file[N[n]['file']].append(n)
    ext = set()
    edges = []
    for a in sorted(names):
        for b, k in out_e.get(a, []):
            if k == 'child':
                if b in names:
                    edges.append(edge_line(a, b, k))
                continue
            if b in names or b in N:
                edges.append(edge_line(a, b, k))
                if b not in names:
                    ext.add(b)
    # inheritance from bases outside the chunk
    for n in names:
        for base in N[n]['bases']:
            if base in N and base not in SKIP and base not in names:
                ext.add(base)
                edges.append(edge_line(base, n, 'child'))
    for f, ns in sorted(by_file.items()):
        if len(ns) > 1:
            lines.append(f'  namespace {ns_name(f)} {{')
            lines += [f'    class {n}' for n in ns]
            lines.append('  }')
        else:
            lines.append(f'  class {ns[0]}')
    for n in sorted(ext):
        lines.append(f'  class {n}')
        lines.append(f'  style {n} fill:#e6e6e6,stroke:#9a9a9a,color:#555')
    for n in sorted(names):
        t = N[n]['type']
        if t in ('thing', 'prop', 'line'):
            lines.append(f'  <<{ {"thing": "ListItem", "prop": "LinkedList", "line": "Handle"}[t] }>> {n}')
    lines += sorted(set(edges))
    lines.append('```')
    return lines, len(set(edges))


os.makedirs(os.path.join(vault, 'Diagrams'), exist_ok=True)
by_sub = defaultdict(lambda: defaultdict(list))
for n in N.values():
    by_sub[n['sub']][n['sec']].append(n['id'])
stats = []
for sub, _ in G['subs']:
    doc = ['---', f'title: {sub} diagrams', 'tags: [class-map, mermaid]', '---', '',
           f'# {sub}: class diagrams', '',
           f'Mermaid class diagrams for the {sub} subsystem, one per section, with each header file that holds '
           'several classes drawn as a namespace. Grey boxes are classes from outside the diagram. '
           f'`<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. '
           f'[[Canvases/{sub}|Open the canvas]] · [[Home|Subsystem map]]', '']
    for sec, names in sorted(by_sub[sub].items()):
        # chunk by file so files stay whole where possible
        files = defaultdict(list)
        for n in names:
            files[N[n]['file']].append(n)
        chunks, cur = [], []
        for f, ns in sorted(files.items(), key=lambda kv: kv[0].lower()):
            if cur and len(cur) + len(ns) > CHUNK:
                chunks.append(cur); cur = []
            cur += ns
            while len(cur) > CHUNK:
                chunks.append(cur[:CHUNK]); cur = cur[CHUNK:]
        if cur:
            chunks.append(cur)
        for i, ch in enumerate(chunks):
            head = sec + (f' (part {i + 1} of {len(chunks)})' if len(chunks) > 1 else '')
            doc.append(f'## {head}')
            doc.append(f'{len(ch)} classes from ' + ', '.join(sorted({N[n]["file"] for n in ch})) + '.')
            doc.append('')
            lines, ne = diagram(ch)
            doc += lines
            doc.append('')
            stats.append((sub, head, len(ch), ne))
    with open(os.path.join(vault, 'Diagrams', f'{sub}.md'), 'w') as fh:
        fh.write('\n'.join(doc))

# ---- subsystem flowchart
pair = Counter()
for a, b, k in G['edges']:
    if a not in N or b not in N:
        continue
    if k == 'inherit':
        a, b = b, a        # derived uses base
        if b in ('ListItem', 'LinkedList'):
            continue
    elif b in HUBS:
        pass
    sa, sb = N[a]['sub'], N[b]['sub']
    if sa != sb:
        pair[(sa, sb)] += 1
sid = {s: 'S' + str(i) for i, (s, _) in enumerate(G['subs'])}
cnt = Counter(n['sub'] for n in N.values())
fl = ['```mermaid', 'flowchart TB']
for layer, color, subs in G['layers']:
    lid = re.sub(r'\W', '_', layer)
    fl.append(f'  subgraph {lid}["{layer}"]')
    for s in subs:
        fl.append(f'    {sid[s]}["{s}<br/>{cnt[s]} classes"]')
    fl.append('  end')
    fl.append(f'  style {lid} fill:none,stroke:{color},stroke-width:2px')
for (a, b), v in sorted(pair.items(), key=lambda kv: -kv[1]):
    if v >= 40:
        fl.append(f'  {sid[a]} -->|{v}| {sid[b]}')
for s, _ in G['subs']:
    fl.append(f'  click {sid[s]} "#"')  # harmless placeholder, removed below
fl = [l for l in fl if 'click' not in l]
fl.append('```')
doc = ['---', 'title: Subsystem Diagram', 'tags: [class-map, mermaid]', '---', '', '# Subsystem diagram', '',
       'Each arrow means "uses": the number counts inheritance and data-member links from classes in one '
       'subsystem to classes in the other. Arrows under 40 links are left out to keep the picture readable; '
       '[[Home]] shows every pair of 3 or more on its canvas.', ''] + fl + ['', '## Detail', '',
       '| From | To | Links |', '| --- | --- | ---: |']
doc += [f'| {a} | {b} | {v} |' for (a, b), v in sorted(pair.items(), key=lambda kv: -kv[1])]
with open(os.path.join(vault, 'Subsystem Diagram.md'), 'w') as fh:
    fh.write('\n'.join(doc))

# ---- everything in one file
allc = ['%% Every Apolune class in one Mermaid class diagram.',
        '%% Too large for a browser at Mermaid\'s default limits: render with mermaid-cli and a config file',
        '%% that raises maxTextSize and maxEdges, e.g.  mmdc -i "All classes.mmd" -o all.svg -c big.json',
        'classDiagram', '  direction LR']
by_s = defaultdict(list)
for n in N.values():
    by_s[n['sub']].append(n['id'])
for s, _ in G['subs']:
    allc.append(f'  namespace {re.sub(chr(92) + "W", "_", s)} {{')
    allc += [f'    class {n}' for n in sorted(by_s[s])]
    allc.append('  }')
seen = set()
for a, b, k in G['edges']:
    if k == 'inherit':
        if a in SKIP:
            continue
        l = f'  {a} <|-- {b}'
    else:
        if b in SKIP:
            continue
        l = edge_line(a, b, k)
    if l not in seen:
        seen.add(l); allc.append(l)
open(os.path.join(vault, 'All classes.mmd'), 'w').write('\n'.join(allc) + '\n')
json.dump({'maxTextSize': 20000000, 'maxEdges': 50000}, open(os.path.join(vault, 'big.json'), 'w'))
print(len(stats), 'diagrams; largest by edges:', sorted(stats, key=lambda s: -s[3])[:5])
print('all-classes edges', len(seen))
