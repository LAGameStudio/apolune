---
title: Fonts diagrams
tags: [class-map, mermaid]
---

# Fonts: class diagrams

Mermaid class diagrams for the Fonts subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Fonts|Open the canvas]] · [[Home|Subsystem map]]

## Fonts
33 classes from ATFont.h, AtlasFontViewer.h, FreeType.h, TexFont.h, UglyGlyphs.h.

```mermaid
classDiagram
  direction LR
  namespace file_ATFont_h {
    class ATexFont
    class ATexFontCache
    class ATexFontCacheHandle
    class ATexFontCacheHandles
    class ATexFontCacheList
    class ATexFontCached
    class ATexFontCachedHandle
    class ATexFontCachedHandles
    class ATexFontCaches
    class ATexFontHandle
    class ATexFontHandles
    class ATexFontLibrary
    class ATexGlyph
    class ATexGlyphHandle
    class ATexGlyphHandles
    class ATexGlyphs
  }
  class AtlasFontViewer
  namespace file_FreeType_h {
    class Freetype
    class FreetypeContour
    class FreetypeContours
    class FreetypeFont
    class FreetypeFonts
    class FreetypeGlyph
    class FreetypeGlyphs
  }
  namespace file_TexFont_h {
    class TexFont
    class TexFontHandle
    class TexFontHandles
    class TexFontLibrary
    class TexGlyph
  }
  namespace file_UglyGlyphs_h {
    class UglyCachedText
    class UglyTextCache
    class UglyTextHandle
    class UglyTextHandles
  }
  class AtlasFont
  style AtlasFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateModel
  style ImmediateModel fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Polygons
  style Polygons fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Vertices
  style Vertices fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ZIndexed
  style ZIndexed fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> ATexFont
  <<ListItem>> ATexFontCache
  <<Handle>> ATexFontCacheHandle
  <<LinkedList>> ATexFontCacheHandles
  <<LinkedList>> ATexFontCacheList
  <<ListItem>> ATexFontCached
  <<Handle>> ATexFontCachedHandle
  <<LinkedList>> ATexFontCachedHandles
  <<LinkedList>> ATexFontCaches
  <<Handle>> ATexFontHandle
  <<LinkedList>> ATexFontHandles
  <<LinkedList>> ATexFontLibrary
  <<ListItem>> ATexGlyph
  <<Handle>> ATexGlyphHandle
  <<LinkedList>> ATexGlyphHandles
  <<LinkedList>> ATexGlyphs
  <<ListItem>> FreetypeContour
  <<LinkedList>> FreetypeContours
  <<ListItem>> FreetypeFont
  <<LinkedList>> FreetypeFonts
  <<ListItem>> FreetypeGlyph
  <<LinkedList>> FreetypeGlyphs
  <<ListItem>> TexFont
  <<Handle>> TexFontHandle
  <<LinkedList>> TexFontHandles
  <<LinkedList>> TexFontLibrary
  <<ListItem>> UglyCachedText
  <<LinkedList>> UglyTextCache
  <<Handle>> UglyTextHandle
  <<LinkedList>> UglyTextHandles
  ATexFont *-- ATexFontCache
  ATexFontCache *-- ZIndexed
  ATexFontCacheHandle o-- ATexFontCache
  ATexFontCacheHandles "1" *-- "many" ATexFontCacheHandle : list
  ATexFontCacheList "1" *-- "many" ATexFontCached : list
  ATexFontCachedHandle o-- ATexFontCached
  ATexFontCachedHandles "1" *-- "many" ATexFontCachedHandle : list
  ATexFontCaches "1" *-- "many" ATexFontCache : list
  ATexFontHandle o-- ATexFont
  ATexFontHandles "1" *-- "many" ATexFontHandle : list
  ATexFontLibrary "1" *-- "many" ATexFont : list
  ATexGlyphHandle o-- ATexGlyph
  ATexGlyphHandles "1" *-- "many" ATexGlyphHandle : list
  ATexGlyphs "1" *-- "many" ATexGlyph : list
  AtlasFontViewer o-- AtlasFont
  Freetype *-- FreetypeFonts
  FreetypeContour *-- Vertices
  FreetypeContours "1" *-- "many" FreetypeContour : list
  FreetypeFont *-- FreetypeGlyphs
  FreetypeFonts "1" *-- "many" FreetypeFont : list
  FreetypeGlyph *-- FreetypeContours
  FreetypeGlyph *-- ImmediateModel
  FreetypeGlyph *-- Polygons
  FreetypeGlyph *-- Vertices
  FreetypeGlyphs "1" *-- "many" FreetypeGlyph : list
  GLWindow <|-- AtlasFontViewer
  TexFont o-- ATexFont
  TexFontHandle o-- TexFont
  TexFontHandles "1" *-- "many" TexFontHandle : list
  TexFontLibrary "1" *-- "many" TexFont : list
  UglyTextCache "1" *-- "many" UglyCachedText : list
  UglyTextHandle o-- UglyCachedText
  UglyTextHandles "1" *-- "many" UglyTextHandle : list
```

## Fonts / TTF
54 classes from TTFCoreTest.h, TTFExceptions.h, TTFFont.h, TTFLibrary.h, TTFLibraryBrowser.h, TTFMath.h, TTFTriangulator.h, TTFTriangulatorI.h, TTFTriangulatorII.h, TTFTriangulatorIII.h.

```mermaid
classDiagram
  direction LR
  class TTFCoreTest
  namespace file_TTFExceptions_h {
    class ChecksumException
    class FileFailure
    class FileLengthError
    class FontException
    class InvalidFontException
    class TableDoesNotExist
    class UnsupportedCap
    class VersionException
  }
  namespace file_TTFFont_h {
    class CodePoint
    class Font
    class FontMetrics
    class GlyphMetrics
    class GlyphProfile
    class HeadTable
    class MapFromData
    class TTFHeader
    class TableEntry
    class VFontMetrics
    class VGlyphMetrics
  }
  namespace file_TTFLibrary_h {
    class TTFGlyph
    class TTFGlyphs
    class TTFLibrary
    class TTFRuleup
    class TTFRuleupPlacement
    class TTFRuleupPlacements
    class TTFRuleups
    class TTFTypeset
    class TTFTypesets
  }
  class TTFLibraryBrowser
  namespace file_TTFMath_h {
    class matrix3x2f
    class matrix3x2s
    class vec2f
    class vec2s
    class vec3f
    class vec3s
    class vec4f
    class vec4s
  }
  namespace file_TTFTriangulator_h {
    class Bound
    class ContourPoint
    class Edge
    class LineSegment
    class MeshIndexTriangle
    class MeshLarge
    class MeshSmall
    class MeshTriangle
    class TriEdge
    class Triangle
    class Triangulator
  }
  class TriangulatorI
  namespace file_TTFTriangulatorII_h {
    class TriangulatorII
    class TriangulatorIIFixed
  }
  namespace file_TTFTriangulatorIII_h {
    class TriangulatorIII
    class TriangulatorIIIFixed
  }
  class FreetypeFont
  style FreetypeFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateModel
  style ImmediateModel fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Mesh
  style Mesh fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Polygons
  style Polygons fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVNT
  style VBOStaticVNT fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Zpointer
  style Zpointer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> TTFGlyph
  <<LinkedList>> TTFGlyphs
  <<ListItem>> TTFRuleup
  <<ListItem>> TTFRuleupPlacement
  <<LinkedList>> TTFRuleupPlacements
  <<LinkedList>> TTFRuleups
  <<ListItem>> TTFTypeset
  <<LinkedList>> TTFTypesets
  ContourPoint *-- vec2s
  FontException <|-- ChecksumException
  FontException <|-- FileFailure
  FontException <|-- FileLengthError
  FontException <|-- InvalidFontException
  FontException <|-- TableDoesNotExist
  FontException <|-- UnsupportedCap
  FontException <|-- VersionException
  FontMetrics *-- vec2s
  GLWindow <|-- TTFCoreTest
  GLWindow <|-- TTFLibraryBrowser
  MeshIndexTriangle *-- vec2f
  MeshTriangle *-- vec2f
  MeshTriangle *-- vec3f
  TTFCoreTest *-- Mesh
  TTFCoreTest *-- Polygons
  TTFCoreTest o-- FreetypeFont
  TTFGlyph *-- GlyphMetrics
  TTFGlyph *-- ImmediateModel
  TTFGlyph *-- VBOStaticVNT
  TTFGlyph *-- Zpointer
  TTFGlyphs "1" *-- "many" TTFGlyph : list
  TTFLibrary *-- TTFRuleups
  TTFLibrary *-- TTFTypesets
  TTFLibraryBrowser o-- TTFGlyph
  TTFLibraryBrowser o-- TTFTypeset
  TTFRuleup *-- TTFRuleupPlacements
  TTFRuleupPlacement o-- TTFGlyph
  TTFRuleupPlacements "1" *-- "many" TTFRuleupPlacement : list
  TTFRuleups "1" *-- "many" TTFRuleup : list
  TTFTypeset *-- TTFGlyphs
  TTFTypeset *-- Zpointer
  TTFTypesets "1" *-- "many" TTFTypeset : list
  Triangulator <|-- TriangulatorI
  Triangulator <|-- TriangulatorII
  Triangulator <|-- TriangulatorIII
  TriangulatorII <|-- TriangulatorIIFixed
  TriangulatorIII <|-- TriangulatorIIIFixed
  VFontMetrics *-- vec2s
```

## Fonts / TTFEx
9 classes from TTFEx.h, TTFExLibraryBrowser.h.

```mermaid
classDiagram
  direction LR
  namespace file_TTFEx_h {
    class Generated3DText
    class TFFExFonts
    class TTFExFont
    class TTFExFontHandle
    class TTFExFontHandles
    class TTFExFontLibrary
    class TTFExGlyph
    class TTFExGlyphs
  }
  class TTFExLibraryBrowser
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateModel
  style ImmediateModel fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class STLFacets
  style STLFacets fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBONormalsPolysGroup
  style VBONormalsPolysGroup fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Generated3DText
  <<LinkedList>> TFFExFonts
  <<ListItem>> TTFExFont
  <<Handle>> TTFExFontHandle
  <<LinkedList>> TTFExFontHandles
  <<ListItem>> TTFExGlyph
  <<LinkedList>> TTFExGlyphs
  GLWindow <|-- TTFExLibraryBrowser
  Generated3DText *-- ImmediateModel
  Generated3DText *-- VBONormalsPolysGroup
  Generated3DText o-- TTFExFont
  TFFExFonts "1" *-- "many" TTFExFont : list
  TTFExFont *-- TTFExGlyphs
  TTFExFontHandle o-- TTFExFont
  TTFExFontHandles "1" *-- "many" TTFExFontHandle : list
  TTFExFontLibrary *-- TFFExFonts
  TTFExGlyph *-- ImmediateModel
  TTFExGlyph *-- STLFacets
  TTFExGlyphs "1" *-- "many" TTFExGlyph : list
  TTFExLibraryBrowser *-- LookAtPerspective
  TTFExLibraryBrowser *-- VBONormalsPolysGroup
  TTFExLibraryBrowser o-- TTFExFont
  TTFExLibraryBrowser o-- TTFExGlyph
```
