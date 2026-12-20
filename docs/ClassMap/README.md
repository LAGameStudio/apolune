# Apolune class map

A map of every class and struct in the Apolune engine (2,908, counting the `Handle`, `Handles` and list classes made by the `ONE`/`MANY` macros in `LinkedList.h`), sorted into 17 subsystems that follow the Visual Studio filters in `Apolune.vcxproj.filters`.

This folder is a [Macusanite](https://github.com/h3rb/Macusanite) vault. Open it in Macusanite and start at `Home.md`. The Mermaid diagrams also render on GitHub.

## Contents

| Path | What it holds |
|---|---|
| `Home.md` | Subsystem map: one card per subsystem, wires show cross-subsystem links |
| `Canvases/<subsystem>.md` | Worldbuilding canvas with one card per class, grouped by filter and header file |
| `Diagrams/<subsystem>.md` | Mermaid class diagrams for the same subsystem, split into pages of 70 classes or fewer |
| `Subsystem Diagram.md` | The subsystem map in Mermaid |
| `Legend.md` | Card icons and wire kinds |
| `All classes.mmd` | Every class in one Mermaid file; render with `mmdc -i "All classes.mmd" -c big.json` |
| `.macusanite/` | Vault state that holds the canvas layouts |
| `tools/` | Scripts that regenerate everything above |

## Regenerating

Run from the repository root after the engine's headers change:

```sh
python3 docs/ClassMap/tools/extract_classes.py Apolune /tmp/classes.json
python3 docs/ClassMap/tools/gen_vault.py /tmp/classes.json docs/ClassMap /tmp/patches.json /tmp/graph.json
node docs/ClassMap/tools/apply_canvas.mjs <Macusanite checkout> docs/ClassMap /tmp/patches.json
python3 docs/ClassMap/tools/gen_mermaid.py /tmp/graph.json docs/ClassMap
```

`apply_canvas.mjs` needs a local Macusanite checkout because it writes the canvases through Macusanite's API.

The interactive all-classes page is built from the same graph:

```sh
NODE_PATH=<dir with cytoscape and cytoscape-fcose> node docs/ClassMap/tools/layout_graph.cjs /tmp/graph.json /tmp/layout.json
python3 docs/ClassMap/tools/build_page_data.py /tmp/graph.json /tmp/layout.json /tmp/page-data.json
```

## Known gaps

Hub types that nearly everything uses (`Crayon`, `GLImage`, `Cartesian`, `Vertex`, `Blends`, `Indexed`, `Tween`, `Consulate`, `b2Vec2` and their double variants) are left unwired so the diagrams stay readable.
