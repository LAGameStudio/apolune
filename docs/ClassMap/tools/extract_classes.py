#!/usr/bin/env python3
"""Extract classes, inheritance and member relationships from Apolune headers.

Usage: extract_classes.py <Apolune source dir> <out.json>

Understands plain `class/struct X : public Y { ... }` and the engine's
ONE/MANY/DONE family of list macros (LinkedList.h), so macro-made classes
such as `FooHandle`, `FooHandles` and `Foos` are included.
"""
import json, os, re, sys, xml.etree.ElementTree as ET
from collections import defaultdict

src, out = sys.argv[1], sys.argv[2]

# ---------- filters (Visual Studio solution folders) ----------
filters = {}
ns = '{http://schemas.microsoft.com/developer/msbuild/2003}'
tree = ET.parse(os.path.join(src, 'Apolune.vcxproj.filters'))
for el in tree.getroot().iter():
    if el.tag in (ns + 'ClInclude', ns + 'ClCompile'):
        inc = el.get('Include', '').replace('\\', '/')
        f = el.find(ns + 'Filter')
        if f is not None and f.text:
            filters[os.path.basename(inc).lower()] = f.text.replace('%28', '(').replace('%29', ')')


def strip(text):
    """Remove comments and string/char literals, keep newlines for line numbers."""
    res, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        if text.startswith('//', i):
            j = text.find('\n', i)
            j = n if j < 0 else j
            i = j
        elif text.startswith('/*', i):
            j = text.find('*/', i + 2)
            j = n if j < 0 else j + 2
            res.append('\n' * text.count('\n', i, j))
            i = j
        elif c in '"\'':
            j = i + 1
            while j < n and text[j] != c:
                if text[j] == '\\':
                    j += 1
                if text[j] == '\n':
                    break
                j += 1
            res.append(c + c)
            i = j + 1
        else:
            res.append(c)
            i += 1
    return ''.join(res)


def match_paren(t, i, o='(', c=')'):
    d = 0
    for j in range(i, len(t)):
        if t[j] == o:
            d += 1
        elif t[j] == c:
            d -= 1
            if d == 0:
                return j
    return len(t) - 1


def split_args(s):
    args, d, cur = [], 0, []
    for ch in s:
        if ch in '({<[':
            d += 1
        elif ch in ')}>]':
            d -= 1
        if ch == ',' and d == 0:
            args.append(''.join(cur).strip()); cur = []
        else:
            cur.append(ch)
    args.append(''.join(cur).strip())
    return args


MACROS = {'ONE', 'IONE', '_ONE', 'MANY', 'IMANY', '_MANY', 'VERYMANY', 'DONE', 'IDONE', '_DONE',
          'C_ONE', 'CONEN', 'ITEM', 'ENDITEM', 'LIST', 'ENDLIST', 'CITEM', 'CENDITEM',
          'SINGLE', 'SINGLE_NAMED', 'PLURAL', 'PLURAL_NAMED', 'ENDSET', 'ENDSET_NAMED',
          'CSINGLE', 'CSINGLE_NAMED', 'HANDLES', 'HANDLEHANDLES'}
macro_re = re.compile(r'(?<![A-Za-z0-9_#])(' + '|'.join(sorted(MACROS, key=len, reverse=True)) + r')\s*\(')


def expand(t):
    """Rewrite list macros into plain class syntax the parser below understands."""
    out, pos = [], 0
    for m in macro_re.finditer(t):
        if m.start() < pos:
            continue
        # skip #define lines
        ls = t.rfind('\n', 0, m.start()) + 1
        if t[ls:m.start()].lstrip().startswith('#'):
            continue
        name = m.group(1)
        end = match_paren(t, m.end() - 1)
        a = split_args(t[m.end():end])
        rep = None
        H = lambda s, h, hs: (f' class {h} : public ListItem {{ public: {s} *p; }}; '
                              f' class {hs} : public LinkedList {{ public: CLEARLISTRESET({h}) }}; ')
        try:
            if name in ('ONE', 'IONE', '_ONE', 'ITEM', 'SINGLE', 'SINGLE_NAMED'):
                rep = f' class {a[0]} : public ListItem {{ public: '
            elif name in ('C_ONE', 'CONEN', 'CITEM', 'CSINGLE', 'CSINGLE_NAMED'):
                rep = f' class {a[0]} : public {a[1]} {{ public: '
            elif name in ('MANY', 'IMANY', 'PLURAL_NAMED'):
                rep = f' }}; {H(a[0], a[1], a[2])} class {a[4]} : public LinkedList {{ public: CLEARLISTRESET({a[0]}) '
            elif name == 'VERYMANY':
                rep = (f' }}; {H(a[0], a[1], a[2])} {H(a[2], a[3], a[4])} '
                       f' class {a[6]} : public LinkedList {{ public: CLEARLISTRESET({a[0]}) ')
            elif name in ('_MANY', 'PLURAL'):
                rep = f' }}; class {a[1]} : public LinkedList {{ public: CLEARLISTRESET({a[0]}) '
            elif name in ('LIST',):
                rep = f' class {a[0]} : public LinkedList {{ public: '
            elif name in ('DONE', 'IDONE', '_DONE', 'ENDSET', 'ENDSET_NAMED', 'ENDLIST', 'ENDITEM', 'CENDITEM'):
                rep = ' }; '
            elif name in ('HANDLES', 'HANDLEHANDLES'):
                rep = H(a[0], a[1], a[2])
        except IndexError:
            rep = None
        if rep is None:
            continue
        out.append(t[pos:m.start()])
        out.append(rep + '\n' * t.count('\n', m.start(), end + 1))
        pos = end + 1
        # swallow a following ';'
        k = pos
        while k < len(t) and t[k] in ' \t':
            k += 1
        if k < len(t) and t[k] == ';':
            pos = k + 1
    out.append(t[pos:])
    return ''.join(out)


class_re = re.compile(r'(?<![A-Za-z0-9_])(class|struct)\s+(?:__declspec\([^)]*\)\s*)?([A-Za-z_]\w*)\s*(?:final\s*)?(:[^{;()]*)?\{')
classes = {}
raw_members = defaultdict(list)   # class -> [(stmt)]

for fn in sorted(os.listdir(src)):
    if not fn.lower().endswith(('.h', '.hpp')):
        continue
    try:
        text = open(os.path.join(src, fn), encoding='utf-8', errors='replace').read()
    except OSError:
        continue
    t = expand(strip(text))
    for m in class_re.finditer(t):
        name = m.group(2)
        # template prefix?
        pre = t[max(0, m.start() - 200):m.start()]
        is_tmpl = bool(re.search(r'template\s*<[^;{}]*>\s*$', pre))
        bases = []
        if m.group(3):
            for b in split_args(m.group(3)[1:]):
                b = re.sub(r'\b(public|private|protected|virtual)\b', '', b).strip()
                b = re.sub(r'<.*', '', b).strip()
                if b:
                    bases.append(b.split('::')[-1])
        bo = m.end() - 1
        bc = match_paren(t, bo, '{', '}')
        body = t[bo + 1:bc]
        # flatten nested braces (method bodies, nested classes) out of body
        flat, d = [], 0
        for ch in body:
            if ch == '{':
                d += 1
                if d == 1:
                    flat.append(';')
                continue
            if ch == '}':
                d -= 1
                continue
            if d == 0:
                flat.append(ch)
        flat = ''.join(flat)
        line = t.count('\n', 0, m.start()) + 1
        if name in classes and classes[name]['file'] != fn:
            # keep the first definition but remember duplicates
            classes[name].setdefault('dupes', []).append(fn)
            continue
        if name in classes:
            continue
        classes[name] = dict(name=name, kind=m.group(1), file=fn, line=line, bases=bases,
                             template=is_tmpl,
                             filter=filters.get(fn.lower(), 'Not In Project'))
        raw_members[name].append(flat)

known = set(classes)
# Base types so common that drawing them adds only noise.
NOISE = {'ListItem', 'LinkedList', 'Zstring', 'Zint', 'Zfloat', 'Zdouble', 'Zbool', 'Zuint', 'Zbyte',
         'Zchar', 'Zushort', 'Zlong', 'string', 'String', 'Strings'}

ptr_wrap = re.compile(r'\b(Zp|Zpointer)\s*<\s*([A-Za-z_]\w*)\s*>')
own_wrap = re.compile(r'\b(Zdis|Zdisposable|Zindexed|Zdisposables)\s*<\s*([A-Za-z_]\w*)\s*>')
list_of = re.compile(r'CLEARLISTRESET\s*\(\s*([A-Za-z_]\w*)\s*\)')
ident = re.compile(r'[A-Za-z_]\w*')
SKIP_WORDS = {'virtual', 'static', 'const', 'inline', 'mutable', 'friend', 'typedef', 'using', 'enum',
              'public', 'private', 'protected', 'unsigned', 'signed', 'return', 'operator', 'template',
              'class', 'struct', 'explicit', 'volatile'}

edges = {}


def add(a, b, kind):
    if a == b or b not in known or b in NOISE:
        return
    key = (a, b)
    rank = {'owns-many': 4, 'owns': 3, 'refs': 2}
    if key not in edges or rank[kind] > rank[edges[key]]:
        edges[key] = kind


for name, bodies in raw_members.items():
    body = ' '.join(bodies)
    for m in list_of.finditer(body):
        add(name, m.group(1), 'owns-many')
    body = re.sub(r'\b[A-Z_]{3,}\s*\([^;]*', ';', body)  # drop other macro invocations
    for stmt in body.split(';'):
        s = re.sub(r'\s+', ' ', stmt.replace(':', ' ')).strip()
        if not s:
            continue
        for m in ptr_wrap.finditer(s):
            add(name, m.group(2), 'refs')
        for m in own_wrap.finditer(s):
            add(name, m.group(2), 'owns')
        if '(' in s:  # method declaration: count parameter/return types as references? no.
            continue
        s2 = own_wrap.sub(' ', ptr_wrap.sub(' ', s))
        toks = [w for w in ident.findall(s2) if w not in SKIP_WORDS]
        if len(toks) < 2:
            continue
        typ = toks[0]
        if typ in known:
            add(name, typ, 'refs' if '*' in s2 or '&' in s2 else 'owns')

out_classes = []
for n, c in classes.items():
    c['bases'] = [b for b in c['bases'] if b]
    out_classes.append(c)

json.dump({'classes': out_classes,
           'edges': [{'from': a, 'to': b, 'kind': k} for (a, b), k in sorted(edges.items())]},
          open(out, 'w'), indent=1)
inh = sum(1 for c in out_classes for b in c['bases'] if b in known)
print(f'{len(out_classes)} classes, {inh} inheritance links to known classes, {len(edges)} member links')
from collections import Counter
print(Counter(e for e in edges.values()))
print(Counter(c['filter'] for c in out_classes).most_common(12))
