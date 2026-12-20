#!/usr/bin/env python3
"""Usage: build_page_data.py <graph.json> <pos.json> <out data.json>"""
import json, sys
G = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2]))
subs = [s for s, _ in G['subs']]
secs, si, nodes, idx = [], {}, [], {}
types = ['note', 'thing', 'prop', 'line', 'scene', 'actor', 'effect', 'action']
for n in G['nodes']:
    k = (n['sub'], n['sec'])
    if k not in si:
        si[k] = len(secs); secs.append([subs.index(n['sub']), n['sec']])
    idx[n['id']] = len(nodes)
    x, y = P[n['id']]
    nodes.append([n['id'], si[k], n['file'], n['line'], types.index(n['type']), x, y])
kinds = ['inherit', 'owns', 'owns-many', 'refs']
edges, seen = [], set()
for a, b, k in G['edges']:
    if a == b or (a, b, k) in seen:
        continue
    seen.add((a, b, k)); edges.append([idx[a], idx[b], kinds.index(k)])
json.dump({'subs': G['subs'], 'layers': G['layers'], 'secs': secs, 'types': types, 'kinds': kinds,
           'hubs': G['hubs'], 'nodes': nodes, 'edges': edges}, open(sys.argv[3], 'w'), separators=(',', ':'))
print(len(nodes), 'nodes', len(edges), 'edges')
