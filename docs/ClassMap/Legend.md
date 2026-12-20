---
title: Legend
tags: [class-map]
---

# Legend

## Card icons

| Icon | Meaning |
| --- | --- |
| ✎ | plain class or struct |
| ◉ | list item (derives from ListItem) |
| ▣ | list (derives from LinkedList) |
| ➖ | handle: a list item that points at another object |
| ▶ | window or screen (derives from GLWindow) |
| 🎭 | Proce55or: an object living in a window |
| ⇒ | GLSL shader (derives from GLSLShader) |
| ⚡ | Alacrity bound function |
| ⌖ | class that lives in another subsystem (link card) |

## Wires

| Wire word | Meaning |
| --- | --- |
| Parent | base class → derived class |
| Contains | owner → member held by value, `Zdis<>`/`Zdisposable<>`, or as a ONE/MANY list (the bond note says "holds a list of") |
| References | class → class it points at through `Zp<>`, `Zpointer<>` or a raw pointer |
| Affects (home map) | 25 or more links between two subsystems |

## Groups

Each canvas groups cards by Visual Studio filter, then by header file when a filter holds several files. The **Elsewhere** group holds link cards for classes defined in another subsystem. Collapse a group from its tab to fold it into one summary card.

## What is left out

- Wires to `ListItem` and `LinkedList` (the card icon shows them instead) and to the very common types `Blends`, `Cartesian`, `Cartesiand`, `Consulate`, `Crayon`, `GLImage`, `Indexed`, `Tween`, `Vertex`, `Vertexd`, `b2Vec2`.
- Relationships through function parameters and local variables: only base classes and data members count.
- Classes declared only inside `.cpp` files, and forward declarations.

## How it was made

`tools/extract_classes.py` reads every header and expands the engine's ONE/MANY/DONE list macros into the classes they declare (`Foo`, `FooHandle`, `FooHandles`, `Foos`). `tools/gen_vault.py` writes this vault and `tools/apply_canvas.mjs` lays out the canvases through the Macusanite API. Run all three again after the code changes.