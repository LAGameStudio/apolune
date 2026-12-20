---
title: Fonts
color: '#58a6ff'
tags: [class-map, canvas]
---

**Fonts**: 96 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Fonts|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## ATexFont
`class ATexFont : ListItem`  
ATFont.h line 114 · Framework / Fonts
- Contains `ATexFontCache`
- Uses `Blends`, `Cartesian`, `Cartesiand`, `GLImage`, `Indexed`

## ATexFontCache
`class ATexFontCache : ListItem`  
ATFont.h line 86 · Framework / Fonts
- Contains [[Canvases/Data and Color#ZIndexed]]

## ATexFontCached
`class ATexFontCached : ListItem`  
ATFont.h line 64 · Framework / Fonts
- Uses `Cartesiand`

## ATexFontCachedHandle
`class ATexFontCachedHandle : ListItem`  
ATFont.h line 74 · Framework / Fonts
- References `ATexFontCached`

## ATexFontCachedHandles
`class ATexFontCachedHandles : LinkedList`  
ATFont.h line 74 · Framework / Fonts
- Holds a list of `ATexFontCachedHandle`

## ATexFontCacheHandle
`class ATexFontCacheHandle : ListItem`  
ATFont.h line 109 · Framework / Fonts
- References `ATexFontCache`

## ATexFontCacheHandles
`class ATexFontCacheHandles : LinkedList`  
ATFont.h line 109 · Framework / Fonts
- Holds a list of `ATexFontCacheHandle`

## ATexFontCacheList
`class ATexFontCacheList : LinkedList`  
ATFont.h line 74 · Framework / Fonts
- Holds a list of `ATexFontCached`

## ATexFontCaches
`class ATexFontCaches : LinkedList`  
ATFont.h line 109 · Framework / Fonts
- Holds a list of `ATexFontCache`

## ATexFontHandle
`class ATexFontHandle : ListItem`  
ATFont.h line 239 · Framework / Fonts
- References `ATexFont`

## ATexFontHandles
`class ATexFontHandles : LinkedList`  
ATFont.h line 239 · Framework / Fonts
- Holds a list of `ATexFontHandle`

## ATexFontLibrary
`class ATexFontLibrary : LinkedList`  
ATFont.h line 239 · Framework / Fonts
- Holds a list of `ATexFont`

## ATexGlyph
`class ATexGlyph : ListItem`  
ATFont.h line 38 · Framework / Fonts
- Uses `Cartesian`, `Cartesiand`

## ATexGlyphHandle
`class ATexGlyphHandle : ListItem`  
ATFont.h line 60 · Framework / Fonts
- References `ATexGlyph`

## ATexGlyphHandles
`class ATexGlyphHandles : LinkedList`  
ATFont.h line 60 · Framework / Fonts
- Holds a list of `ATexGlyphHandle`

## ATexGlyphs
`class ATexGlyphs : LinkedList`  
ATFont.h line 60 · Framework / Fonts
- Holds a list of `ATexGlyph`

## AtlasFontViewer
`class AtlasFontViewer : GLWindow`  
AtlasFontViewer.h line 19 · Framework / Fonts
- References [[Canvases/2D#AtlasFont]]

## Freetype
`class Freetype`  
FreeType.h line 468 · Framework / Fonts
- Contains `FreetypeFonts`

## FreetypeContour
`class FreetypeContour : ListItem`  
FreeType.h line 37 · Framework / Fonts
- Contains [[Canvases/3D#Vertices]]

## FreetypeContours
`class FreetypeContours : LinkedList`  
FreeType.h line 169 · Framework / Fonts
- Holds a list of `FreetypeContour`

## FreetypeFont
`class FreetypeFont : ListItem`  
FreeType.h line 391 · Framework / Fonts
- Contains `FreetypeGlyphs`

## FreetypeFonts
`class FreetypeFonts : LinkedList`  
FreeType.h line 462 · Framework / Fonts
- Holds a list of `FreetypeFont`

## FreetypeGlyph
`class FreetypeGlyph : ListItem`  
FreeType.h line 212 · Framework / Fonts
- Contains `FreetypeContours`, [[Canvases/3D#ImmediateModel]], [[Canvases/3D#Polygons]], [[Canvases/3D#Vertices]]
- Uses `Cartesian`

## FreetypeGlyphs
`class FreetypeGlyphs : LinkedList`  
FreeType.h line 375 · Framework / Fonts
- Holds a list of `FreetypeGlyph`

## TexFont
`class TexFont : ListItem`  
TexFont.h line 71 · Framework / Fonts
- References `ATexFont`
- Uses `Blends`, `Cartesian`, `Indexed`

## TexFontHandle
`class TexFontHandle : ListItem`  
TexFont.h line 177 · Framework / Fonts
- References `TexFont`

## TexFontHandles
`class TexFontHandles : LinkedList`  
TexFont.h line 177 · Framework / Fonts
- Holds a list of `TexFontHandle`

## TexFontLibrary
`class TexFontLibrary : LinkedList`  
TexFont.h line 177 · Framework / Fonts
- Holds a list of `TexFont`

## TexGlyph
`class TexGlyph`  
TexFont.h line 63 · Framework / Fonts
- Uses `GLImage`

## UglyCachedText
`class UglyCachedText : ListItem`  
UglyGlyphs.h line 23 · Framework / Fonts

## UglyTextCache
`class UglyTextCache : LinkedList`  
UglyGlyphs.h line 31 · Framework / Fonts
- Holds a list of `UglyCachedText`

## UglyTextHandle
`class UglyTextHandle : ListItem`  
UglyGlyphs.h line 31 · Framework / Fonts
- References `UglyCachedText`

## UglyTextHandles
`class UglyTextHandles : LinkedList`  
UglyGlyphs.h line 31 · Framework / Fonts
- Holds a list of `UglyTextHandle`

## TTFCoreTest
`class TTFCoreTest : GLWindow`  
TTFCoreTest.h line 28 · Framework / Fonts / TTF
- Contains [[Canvases/3D#Mesh]], [[Canvases/3D#Polygons]]
- References `FreetypeFont`

## ChecksumException
`struct ChecksumException : FontException`  
TTFExceptions.h line 72 · Framework / Fonts / TTF

## FileFailure
`struct FileFailure : FontException`  
TTFExceptions.h line 59 · Framework / Fonts / TTF

## FileLengthError
`struct FileLengthError : FontException`  
TTFExceptions.h line 63 · Framework / Fonts / TTF

## FontException
`struct FontException : exception`  
TTFExceptions.h line 50 · Framework / Fonts / TTF
- 7 derived classes

## InvalidFontException
`struct InvalidFontException : FontException`  
TTFExceptions.h line 80 · Framework / Fonts / TTF

## TableDoesNotExist
`struct TableDoesNotExist : FontException`  
TTFExceptions.h line 68 · Framework / Fonts / TTF

## UnsupportedCap
`struct UnsupportedCap : FontException`  
TTFExceptions.h line 84 · Framework / Fonts / TTF

## VersionException
`struct VersionException : FontException`  
TTFExceptions.h line 76 · Framework / Fonts / TTF

## CodePoint
`struct CodePoint`  
TTFFont.h line 129 · Framework / Fonts / TTF

## Font
`class Font`  
TTFFont.h line 155 · Framework / Fonts / TTF

## FontMetrics
`struct FontMetrics`  
TTFFont.h line 79 · Framework / Fonts / TTF
- Contains `vec2s`

## GlyphMetrics
`struct GlyphMetrics`  
TTFFont.h line 100 · Framework / Fonts / TTF

## GlyphProfile
`struct GlyphProfile`  
TTFFont.h line 111 · Framework / Fonts / TTF

## HeadTable
`struct HeadTable`  
TTFFont.h line 59 · Framework / Fonts / TTF

## MapFromData
`struct MapFromData`  
TTFFont.h line 139 · Framework / Fonts / TTF

## TableEntry
`struct TableEntry`  
TTFFont.h line 48 · Framework / Fonts / TTF

## TTFHeader
`struct TTFHeader`  
TTFFont.h line 40 · Framework / Fonts / TTF

## VFontMetrics
`struct VFontMetrics`  
TTFFont.h line 89 · Framework / Fonts / TTF
- Contains `vec2s`

## VGlyphMetrics
`struct VGlyphMetrics`  
TTFFont.h line 105 · Framework / Fonts / TTF

## TTFGlyph
`class TTFGlyph : ListItem`  
TTFLibrary.h line 26 · Framework / Fonts / TTF
- Contains `GlyphMetrics`, [[Canvases/3D#ImmediateModel]], [[Canvases/OpenGL#VBOStaticVNT]], [[Canvases/Data and Color#Zpointer]]

## TTFGlyphs
`class TTFGlyphs : LinkedList`  
TTFLibrary.h line 102 · Framework / Fonts / TTF
- Holds a list of `TTFGlyph`

## TTFLibrary
`class TTFLibrary`  
TTFLibrary.h line 222 · Framework / Fonts / TTF
- Contains `TTFRuleups`, `TTFTypesets`

## TTFRuleup
`class TTFRuleup : ListItem`  
TTFLibrary.h line 190 · Framework / Fonts / TTF
- Contains `TTFRuleupPlacements`
- Uses `Vertexd`

## TTFRuleupPlacement
`class TTFRuleupPlacement : ListItem`  
TTFLibrary.h line 173 · Framework / Fonts / TTF
- References `TTFGlyph`
- Uses `Vertexd`

## TTFRuleupPlacements
`class TTFRuleupPlacements : LinkedList`  
TTFLibrary.h line 185 · Framework / Fonts / TTF
- Holds a list of `TTFRuleupPlacement`

## TTFRuleups
`class TTFRuleups : LinkedList`  
TTFLibrary.h line 209 · Framework / Fonts / TTF
- Holds a list of `TTFRuleup`

## TTFTypeset
`class TTFTypeset : ListItem`  
TTFLibrary.h line 117 · Framework / Fonts / TTF
- Contains `TTFGlyphs`, [[Canvases/Data and Color#Zpointer]]

## TTFTypesets
`class TTFTypesets : LinkedList`  
TTFLibrary.h line 146 · Framework / Fonts / TTF
- Holds a list of `TTFTypeset`

## TTFLibraryBrowser
`class TTFLibraryBrowser : GLWindow`  
TTFLibraryBrowser.h line 20 · Framework / Fonts / TTF
- References `TTFGlyph`, `TTFTypeset`

## matrix3x2f
`struct matrix3x2f`  
TTFMath.h line 80 · Framework / Fonts / TTF

## matrix3x2s
`struct matrix3x2s`  
TTFMath.h line 155 · Framework / Fonts / TTF

## vec2f
`struct vec2f`  
TTFMath.h line 40 · Framework / Fonts / TTF

## vec2s
`struct vec2s`  
TTFMath.h line 115 · Framework / Fonts / TTF

## vec3f
`struct vec3f`  
TTFMath.h line 92 · Framework / Fonts / TTF

## vec3s
`struct vec3s`  
TTFMath.h line 164 · Framework / Fonts / TTF

## vec4f
`struct vec4f`  
TTFMath.h line 100 · Framework / Fonts / TTF

## vec4s
`struct vec4s`  
TTFMath.h line 176 · Framework / Fonts / TTF

## Bound
`struct Bound`  
TTFTriangulator.h line 180 · Framework / Fonts / TTF

## ContourPoint
`struct ContourPoint`  
TTFTriangulator.h line 138 · Framework / Fonts / TTF
- Contains `vec2s`

## Edge
`struct Edge`  
TTFTriangulator.h line 168 · Framework / Fonts / TTF

## LineSegment
`struct LineSegment`  
TTFTriangulator.h line 174 · Framework / Fonts / TTF

## MeshIndexTriangle
`struct MeshIndexTriangle`  
TTFTriangulator.h line 73 · Framework / Fonts / TTF
- Contains `vec2f`

## MeshLarge
`struct MeshLarge`  
TTFTriangulator.h line 106 · Framework / Fonts / TTF

## MeshSmall
`struct MeshSmall`  
TTFTriangulator.h line 81 · Framework / Fonts / TTF

## MeshTriangle
`struct MeshTriangle`  
TTFTriangulator.h line 67 · Framework / Fonts / TTF
- Contains `vec2f`, `vec3f`

## Triangle
`struct Triangle`  
TTFTriangulator.h line 161 · Framework / Fonts / TTF

## Triangulator
`class Triangulator`  
TTFTriangulator.h line 201 · Framework / Fonts / TTF
- 3 derived classes

## TriEdge
`struct TriEdge`  
TTFTriangulator.h line 185 · Framework / Fonts / TTF

## TriangulatorI
`class TriangulatorI : Triangulator`  
TTFTriangulatorI.h line 43 · Framework / Fonts / TTF

## TriangulatorII
`class TriangulatorII : Triangulator`  
TTFTriangulatorII.h line 43 · Framework / Fonts / TTF
- 1 derived class

## TriangulatorIIFixed
`class TriangulatorIIFixed : TriangulatorII`  
TTFTriangulatorII.h line 87 · Framework / Fonts / TTF

## TriangulatorIII
`class TriangulatorIII : Triangulator`  
TTFTriangulatorIII.h line 41 · Framework / Fonts / TTF
- 1 derived class

## TriangulatorIIIFixed
`class TriangulatorIIIFixed : TriangulatorIII`  
TTFTriangulatorIII.h line 88 · Framework / Fonts / TTF

## Generated3DText
`class Generated3DText : ListItem`  
TTFEx.h line 392 · Framework / Fonts / TTFEx
- Contains [[Canvases/3D#ImmediateModel]], [[Canvases/OpenGL#VBONormalsPolysGroup]]
- References `TTFExFont`
- Uses `Vertexd`

## TFFExFonts
`class TFFExFonts : LinkedList`  
TTFEx.h line 316 · Framework / Fonts / TTFEx
- Holds a list of `TTFExFont`

## TTFExFont
`class TTFExFont : ListItem`  
TTFEx.h line 195 · Framework / Fonts / TTFEx
- Contains `TTFExGlyphs`

## TTFExFontHandle
`class TTFExFontHandle : ListItem`  
TTFEx.h line 314 · Framework / Fonts / TTFEx
- References `TTFExFont`

## TTFExFontHandles
`class TTFExFontHandles : LinkedList`  
TTFEx.h line 314 · Framework / Fonts / TTFEx
- Holds a list of `TTFExFontHandle`

## TTFExFontLibrary
`class TTFExFontLibrary`  
TTFEx.h line 325 · Framework / Fonts / TTFEx
- Contains `TFFExFonts`

## TTFExGlyph
`class TTFExGlyph : ListItem`  
TTFEx.h line 37 · Framework / Fonts / TTFEx
- Contains [[Canvases/3D#ImmediateModel]], [[Canvases/3D#STLFacets]]

## TTFExGlyphs
`class TTFExGlyphs : LinkedList`  
TTFEx.h line 99 · Framework / Fonts / TTFEx
- Holds a list of `TTFExGlyph`
- Uses `Vertexd`

## TTFExLibraryBrowser
`class TTFExLibraryBrowser : GLWindow`  
TTFExLibraryBrowser.h line 33 · Framework / Fonts / TTFEx
- Contains [[Canvases/3D#LookAtPerspective]], [[Canvases/OpenGL#VBONormalsPolysGroup]]
- References `TTFExFont`, `TTFExGlyph`
- Uses `Vertexd`

## AtlasFont (in 2D)
Defined in [[Canvases/2D#AtlasFont]] (Atlas.h line 270).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## ImmediateModel (in 3D)
Defined in [[Canvases/3D#ImmediateModel]] (Model.h line 74).

## LookAtPerspective (in 3D)
Defined in [[Canvases/3D#LookAtPerspective]] (LookAtPerspective.h line 38).

## Mesh (in 3D)
Defined in [[Canvases/3D#Mesh]] (Mesh.h line 85).

## Polygons (in 3D)
Defined in [[Canvases/3D#Polygons]] (Polygon.h line 544).

## STLFacets (in 3D)
Defined in [[Canvases/3D#STLFacets]] (STLFile.h line 63).

## VBONormalsPolysGroup (in OpenGL)
Defined in [[Canvases/OpenGL#VBONormalsPolysGroup]] (VBOGroup.h line 207).

## VBOStaticVNT (in OpenGL)
Defined in [[Canvases/OpenGL#VBOStaticVNT]] (VBO_VNT.h line 29).

## Vertices (in 3D)
Defined in [[Canvases/3D#Vertices]] (Vertex.h line 943).

## ZIndexed (in Data and Color)
Defined in [[Canvases/Data and Color#ZIndexed]] (ZIndexed.h line 22).

## Zpointer (in Data and Color)
Defined in [[Canvases/Data and Color#Zpointer]] (ZeroTypes.h line 1564).
