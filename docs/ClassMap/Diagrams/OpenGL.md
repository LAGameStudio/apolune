---
title: OpenGL diagrams
tags: [class-map, mermaid]
---

# OpenGL: class diagrams

Mermaid class diagrams for the OpenGL subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/OpenGL|Open the canvas]] · [[Home|Subsystem map]]

## GL
12 classes from GLCubeMap.h, GLPrimitives.h, GLScissor.h, GLTransform.h, GeometryInstancer.h.

```mermaid
classDiagram
  direction LR
  class GLCubeMap
  namespace file_GLPrimitives_h {
    class GLPrimitive
    class GLPrimitives
    class GLQuad
    class GLQuads
    class GLRect
    class GLRects
    class GLTriangle
  }
  class GLClipStack
  namespace file_GLTransform_h {
    class GLTransform
    class GLTransforms
  }
  class GeometryInstancer
  class Cartesians
  style Cartesians fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLSetup
  style GLSetup fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LoadedTexture
  style LoadedTexture fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<LinkedList>> GLClipStack
  <<LinkedList>> GLCubeMap
  <<ListItem>> GLPrimitive
  <<LinkedList>> GLPrimitives
  <<ListItem>> GLQuad
  <<LinkedList>> GLQuads
  <<ListItem>> GLRect
  <<LinkedList>> GLRects
  <<ListItem>> GLTransform
  <<LinkedList>> GLTransforms
  <<ListItem>> GLTriangle
  Cartesians <|-- GLClipStack
  GLClipStack *-- Cartesians
  GLCubeMap "1" *-- "many" LoadedTexture : list
  GLCubeMap o-- GLSetup
  GLPrimitive <|-- GLRect
  GLPrimitive <|-- GLTriangle
  GLPrimitives "1" *-- "many" GLPrimitive : list
  GLQuads "1" *-- "many" GLQuad : list
  GLRects "1" *-- "many" GLRect : list
  GLTransforms "1" *-- "many" GLTransform : list
```

## GL / Context
6 classes from GLSetup.h, glext.h.

```mermaid
classDiagram
  direction LR
  namespace file_GLSetup_h {
    class BlendModes
    class BlendOp
    class Blends
    class GLSetup
    class GLTexImage
  }
  class _GPU_DEVICE
  class ZIndexed
  style ZIndexed fill:#e6e6e6,stroke:#9a9a9a,color:#555
  GLTexImage *-- ZIndexed
```

## GL / Display Lists (defunct)
12 classes from DisplayList.h, GLDisplayListTest.h, Shape.h.

```mermaid
classDiagram
  direction LR
  namespace file_DisplayList_h {
    class DisplayList
    class DisplayListSet
    class DisplayListSets
    class DisplayLists
    class DisplayListses
  }
  namespace file_GLDisplayListTest_h {
    class DisplayListTest
    class DisplayListTest2
    class DisplayListTest3
    class DisplayListTest4
    class DisplayListTest5
    class GLDisplayListTest
  }
  class DLCircle2d
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class matrix2d
  style matrix2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> DisplayList
  <<ListItem>> DisplayListSet
  <<LinkedList>> DisplayListSets
  <<ListItem>> DisplayListTest
  <<ListItem>> DisplayListTest2
  <<ListItem>> DisplayListTest3
  <<ListItem>> DisplayListTest4
  <<ListItem>> DisplayListTest5
  <<LinkedList>> DisplayLists
  <<ListItem>> DisplayListses
  DLCircle2d *-- DisplayList
  DisplayList <|-- DisplayListTest
  DisplayList <|-- DisplayListTest2
  DisplayList <|-- DisplayListTest3
  DisplayList <|-- DisplayListTest4
  DisplayList <|-- DisplayListTest5
  DisplayLists "1" *-- "many" DisplayList : list
  DisplayListses *-- matrix2d
  GLDisplayListTest *-- DisplayListTest2
  GLDisplayListTest *-- DisplayLists
  GLWindow <|-- GLDisplayListTest
```

## GL / FBO
16 classes from FBO.h, FObject.h, ForeverWrappingQuadLayers.h.

```mermaid
classDiagram
  direction LR
  namespace file_FBO_h {
    class DepthStencilBuffer
    class FBO
    class FBOBindings
    class FBOBound
    class FBOColor
    class FBOColorDepth
    class FBOColorDepthStencil
  }
  class FObject
  namespace file_ForeverWrappingQuadLayers_h {
    class ForeverWrappingQuadLayer
    class ForeverWrappingQuadLayers
    class ForeverWrappingTiledFilm
    class ForeverWrappingTiledFilms
    class ParallaxFWQL
    class ParallaxFWQLs
    class ParallaxFWTF
    class ParallaxFWTFs
  }
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FireAndForgetLimitedWrappingProce55Viewer2d
  style FireAndForgetLimitedWrappingProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MapPosition
  style MapPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScreenPosition
  style ScreenPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ZoneData
  style ZoneData fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<LinkedList>> FBOBindings
  <<ListItem>> FBOBound
  <<ListItem>> FObject
  <<ListItem>> ForeverWrappingQuadLayer
  <<LinkedList>> ForeverWrappingQuadLayers
  <<ListItem>> ForeverWrappingTiledFilm
  <<LinkedList>> ForeverWrappingTiledFilms
  <<ListItem>> ParallaxFWQL
  <<LinkedList>> ParallaxFWQLs
  <<ListItem>> ParallaxFWTF
  <<LinkedList>> ParallaxFWTFs
  FBO <|-- FBOColor
  FBOBindings "1" *-- "many" FBOBound : list
  FBOBound o-- FBO
  FBOColor <|-- FBOColorDepth
  FBOColorDepth <|-- FBOColorDepthStencil
  FObject *-- FBOColor
  FObject *-- FBOColorDepthStencil
  FObject *-- FireAndForgetLimitedWrappingProce55Viewer2d
  FObject *-- MapPosition
  FObject *-- ScreenPosition
  FObject *-- ZoneData
  ForeverWrappingQuadLayers "1" *-- "many" ForeverWrappingQuadLayer : list
  ForeverWrappingQuadLayers *-- ScreenPosition
  ForeverWrappingTiledFilm o-- Film
  ForeverWrappingTiledFilms "1" *-- "many" ForeverWrappingQuadLayer : list
  ForeverWrappingTiledFilms *-- ScreenPosition
  ParallaxFWQL *-- ForeverWrappingQuadLayers
  ParallaxFWQLs "1" *-- "many" ParallaxFWQL : list
  ParallaxFWTF *-- ForeverWrappingTiledFilms
  ParallaxFWTFs "1" *-- "many" ParallaxFWTF : list
```

## GL / GLSL
11 classes from GLSL2Shader.h, LoadProgram.h, Shader.h.

```mermaid
classDiagram
  direction LR
  class GLSLShader
  class SimpleShader
  namespace file_Shader_h {
    class Attribute
    class Attributes
    class Shader
    class ShaderLibrary
    class ShaderProgram
    class ShaderPrograms
    class Shaders
    class Uniform
    class Uniforms
  }
  <<ListItem>> Attribute
  <<LinkedList>> Attributes
  <<ListItem>> Shader
  <<ListItem>> ShaderProgram
  <<LinkedList>> ShaderPrograms
  <<LinkedList>> Shaders
  <<ListItem>> SimpleShader
  <<ListItem>> Uniform
  <<LinkedList>> Uniforms
  Attributes "1" *-- "many" Attribute : list
  ShaderLibrary *-- ShaderPrograms
  ShaderLibrary *-- Shaders
  ShaderProgram *-- Attributes
  ShaderProgram *-- Uniforms
  ShaderProgram o-- Shader
  ShaderPrograms "1" *-- "many" ShaderProgram : list
  Shaders "1" *-- "many" Shader : list
  Uniforms "1" *-- "many" Uniform : list
```

## GL / PBUFFER
2 classes from pBuffer.h, pBufferWindow.h.

```mermaid
classDiagram
  direction LR
  class pBuffer
  class pBufferWindow
  class Display
  style Display fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class gCamera
  style gCamera fill:#e6e6e6,stroke:#9a9a9a,color:#555
  GLWindow <|-- pBufferWindow
  pBuffer o-- Display
  pBufferWindow *-- gCamera
  pBufferWindow o-- pBuffer
```

## GL / Textures
29 classes from GLGenTextureSettings.h, GLImage.h, SpriteSheet.h, TextureLibrary.h, TextureRolodex.h.

```mermaid
classDiagram
  direction LR
  class GLGenTextureSettings
  namespace file_GLImage_h {
    class GLImage
    class ImageHandle
    class ImageSet
    class ImageSets
    class Images
  }
  namespace file_SpriteSheet_h {
    class SpriteSheet
    class SpriteSheetFilm
    class SpriteSheetFilmFrame
    class SpriteSheetFilmFrameHandle
    class SpriteSheetFilmFrameHandles
    class SpriteSheetFilmFrames
    class SpriteSheetFilmHandle
    class SpriteSheetFilmHandles
    class SpriteSheetFilms
    class SpriteSheetHandle
    class SpriteSheetHandles
    class SpriteSheetSprite
    class SpriteSheetSpriteHandle
    class SpriteSheetSpriteHandles
    class SpriteSheetSprites
    class SpriteSheets
  }
  namespace file_TextureLibrary_h {
    class LoadedTexture
    class LoadedTextureHandle
    class LoadedTextureHandles
    class LoadedTextures
    class TextureLibrary
  }
  namespace file_TextureRolodex_h {
    class TextureCard
    class TextureRolodex
  }
  class CPUImage
  style CPUImage fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLSetup
  style GLSetup fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class NamedHandle
  style NamedHandle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVT
  style VBOStaticVT fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ZIndexed
  style ZIndexed fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> GLImage
  <<Handle>> ImageHandle
  <<ListItem>> ImageSet
  <<LinkedList>> ImageSets
  <<LinkedList>> Images
  <<ListItem>> LoadedTexture
  <<Handle>> LoadedTextureHandle
  <<LinkedList>> LoadedTextureHandles
  <<LinkedList>> LoadedTextures
  <<ListItem>> SpriteSheet
  <<ListItem>> SpriteSheetFilm
  <<ListItem>> SpriteSheetFilmFrame
  <<Handle>> SpriteSheetFilmFrameHandle
  <<LinkedList>> SpriteSheetFilmFrameHandles
  <<LinkedList>> SpriteSheetFilmFrames
  <<Handle>> SpriteSheetFilmHandle
  <<LinkedList>> SpriteSheetFilmHandles
  <<LinkedList>> SpriteSheetFilms
  <<Handle>> SpriteSheetHandle
  <<LinkedList>> SpriteSheetHandles
  <<ListItem>> SpriteSheetSprite
  <<Handle>> SpriteSheetSpriteHandle
  <<LinkedList>> SpriteSheetSpriteHandles
  <<LinkedList>> SpriteSheetSprites
  <<LinkedList>> SpriteSheets
  <<ListItem>> TextureCard
  <<ListItem>> TextureLibrary
  <<LinkedList>> TextureRolodex
  GLImage o-- CPUImage
  ImageSet *-- Images
  ImageSets "1" *-- "many" ImageSet : list
  Images "1" *-- "many" ImageHandle : list
  LoadedTextureHandle o-- LoadedTexture
  LoadedTextureHandles "1" *-- "many" LoadedTextureHandle : list
  LoadedTextures "1" *-- "many" LoadedTexture : list
  NamedHandle <|-- TextureCard
  SpriteSheet *-- SpriteSheetFilms
  SpriteSheet *-- ZIndexed
  SpriteSheetFilm *-- SpriteSheetFilmFrames
  SpriteSheetFilm o-- SpriteSheetFilmFrame
  SpriteSheetFilmFrame o-- SpriteSheetSprite
  SpriteSheetFilmFrameHandle o-- SpriteSheetFilmFrame
  SpriteSheetFilmFrameHandles "1" *-- "many" SpriteSheetFilmFrameHandle : list
  SpriteSheetFilmFrames "1" *-- "many" SpriteSheetFilmFrame : list
  SpriteSheetFilmHandle o-- SpriteSheetFilm
  SpriteSheetFilmHandles "1" *-- "many" SpriteSheetFilmHandle : list
  SpriteSheetFilms "1" *-- "many" SpriteSheetFilm : list
  SpriteSheetHandle o-- SpriteSheet
  SpriteSheetHandles "1" *-- "many" SpriteSheetHandle : list
  SpriteSheetSprite *-- VBOStaticVT
  SpriteSheetSpriteHandle o-- SpriteSheetSprite
  SpriteSheetSpriteHandles "1" *-- "many" SpriteSheetSpriteHandle : list
  SpriteSheetSprites "1" *-- "many" SpriteSheetSprite : list
  SpriteSheets "1" *-- "many" SpriteSheet : list
  TextureLibrary o-- GLSetup
  TextureRolodex "1" *-- "many" TextureCard : list
```

## GL / VBO
26 classes from Dynamic_VBO_VC.h, GLMVBO.h, ModernVBO.h, OldVBO.h, PanningWrappingMultiVBODetail.h, VBOFlavors.h, VBOGroup.h, VBOTriangles.h.

```mermaid
classDiagram
  direction LR
  class VBODynamicVC
  namespace file_GLMVBO_h {
    class GLMPackedVertex
    class GLMVBO
  }
  namespace file_ModernVBO_h {
    class MVBO
    class MVBOs
    class ModernVBO
  }
  namespace file_OldVBO_h {
    class VBO
    class VBO16
    class VBO_Vertex12
    class VBO_Vertex16
    class VBO_Vertex8
    class VBOs
  }
  namespace file_PanningWrappingMultiVBODetail_h {
    class PWMVDTest
    class PanningWrappingMultiVBODetailSet
    class PanningWrappingMultiVBODetailSets
    class WrappingPWMVD
  }
  namespace file_VBOFlavors_h {
    class ModernVBOs
    class VBOStaticVCs
  }
  namespace file_VBOGroup_h {
    class VBOGroup
    class VBOGroupedNormalsPolys
    class VBONormalsPolysGroup
    class VBONormalsPolysGroupHandle
    class VBONormalsPolysGroupHandles
    class VBONormalsPolysGroups
  }
  namespace file_VBOTriangles_h {
    class VBOTriangle
    class VBOTriangles
  }
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Integers
  style Integers fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Matrix3
  style Matrix3 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Matrix4
  style Matrix4 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MultiColorMultiPointSprite
  style MultiColorMultiPointSprite fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MultiColorMultiPointSprites
  style MultiColorMultiPointSprites fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScreenPosition
  style ScreenPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVC
  style VBOStaticVC fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVCLines
  style VBOStaticVCLines fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VertexHandles
  style VertexHandles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Vertices
  style Vertices fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> MVBO
  <<LinkedList>> MVBOs
  <<ListItem>> ModernVBO
  <<LinkedList>> ModernVBOs
  <<ListItem>> PanningWrappingMultiVBODetailSet
  <<LinkedList>> PanningWrappingMultiVBODetailSets
  <<ListItem>> VBO
  <<ListItem>> VBO16
  <<ListItem>> VBODynamicVC
  <<ListItem>> VBOGroup
  <<ListItem>> VBOGroupedNormalsPolys
  <<LinkedList>> VBONormalsPolysGroup
  <<Handle>> VBONormalsPolysGroupHandle
  <<LinkedList>> VBONormalsPolysGroupHandles
  <<LinkedList>> VBONormalsPolysGroups
  <<LinkedList>> VBOStaticVCs
  <<ListItem>> VBOTriangle
  <<LinkedList>> VBOTriangles
  <<LinkedList>> VBOs
  GLWindow <|-- PWMVDTest
  MVBO <|-- ModernVBO
  MVBOs "1" *-- "many" MVBO : list
  ModernVBO <|-- VBODynamicVC
  ModernVBOs <|-- VBOStaticVCs
  PWMVDTest *-- LookAtPerspective
  PWMVDTest *-- MultiColorMultiPointSprite
  PWMVDTest *-- PanningWrappingMultiVBODetailSets
  PanningWrappingMultiVBODetailSet o-- MultiColorMultiPointSprite
  PanningWrappingMultiVBODetailSets *-- ScreenPosition
  PanningWrappingMultiVBODetailSets *-- VertexHandles
  VBO *-- Matrix3
  VBO *-- Matrix4
  VBO *-- Vertices
  VBO <|-- VBO16
  VBO16 o-- VBO_Vertex16
  VBOGroup <|-- VBOGroupedNormalsPolys
  VBOGroupedNormalsPolys *-- VBOStaticVC
  VBOGroupedNormalsPolys *-- VBOStaticVCLines
  VBONormalsPolysGroup "1" *-- "many" VBOGroupedNormalsPolys : list
  VBONormalsPolysGroupHandle o-- VBONormalsPolysGroup
  VBONormalsPolysGroupHandles "1" *-- "many" VBONormalsPolysGroupHandle : list
  VBONormalsPolysGroups "1" *-- "many" VBONormalsPolysGroup : list
  VBOTriangle *-- Integers
  VBOTriangles "1" *-- "many" VBOTriangle : list
  VBOs "1" *-- "many" VBO : list
  WrappingPWMVD *-- LookAtPerspective
  WrappingPWMVD *-- MultiColorMultiPointSprites
  WrappingPWMVD *-- PanningWrappingMultiVBODetailSets
```

## GL / VBO / Flavors
23 classes from VBO_V.h, VBO_VC.h, VBO_VCLines.h, VBO_VN.h, VBO_VNC.h, VBO_VNT.h, VBO_VNTC.h, VBO_VNTCTan.h, VBO_VNTTan.h, VBO_VNTTanBi.h, VBO_VT.h, VBO_Vw.h.

```mermaid
classDiagram
  direction LR
  namespace file_VBO_V_h {
    class VBOStaticV
    class VBO_V
  }
  namespace file_VBO_VC_h {
    class VBOStaticVC
    class VBO_VC
  }
  class VBOStaticVCLines
  namespace file_VBO_VN_h {
    class VBOStaticVN
    class VBO_VN
  }
  namespace file_VBO_VNC_h {
    class VBOStaticVNC
    class VBO_VNC
  }
  namespace file_VBO_VNT_h {
    class VBOStaticVNT
    class VBO_VNT
  }
  namespace file_VBO_VNTC_h {
    class VBOStaticVNTC
    class VBO_VNTC
  }
  namespace file_VBO_VNTCTan_h {
    class VBOStaticVNTCTan
    class VBO_VNTCTan
  }
  namespace file_VBO_VNTTan_h {
    class VBOStaticVNTTan
    class VBO_VNTTan
  }
  namespace file_VBO_VNTTanBi_h {
    class VBOStaticVNTTanBi
    class VBO_VNTTanBi
  }
  namespace file_VBO_VT_h {
    class VBOStaticVT
    class VBO_VT
  }
  namespace file_VBO_Vw_h {
    class VBOStaticVw
    class VBO_Vw
  }
  class ModernVBO
  style ModernVBO fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> VBOStaticV
  <<ListItem>> VBOStaticVC
  <<ListItem>> VBOStaticVCLines
  <<ListItem>> VBOStaticVN
  <<ListItem>> VBOStaticVNC
  <<ListItem>> VBOStaticVNT
  <<ListItem>> VBOStaticVNTC
  <<ListItem>> VBOStaticVNTCTan
  <<ListItem>> VBOStaticVNTTan
  <<ListItem>> VBOStaticVNTTanBi
  <<ListItem>> VBOStaticVT
  <<ListItem>> VBOStaticVw
  ModernVBO <|-- VBOStaticV
  ModernVBO <|-- VBOStaticVC
  ModernVBO <|-- VBOStaticVN
  ModernVBO <|-- VBOStaticVNC
  ModernVBO <|-- VBOStaticVNT
  ModernVBO <|-- VBOStaticVNTC
  ModernVBO <|-- VBOStaticVNTCTan
  ModernVBO <|-- VBOStaticVNTTan
  ModernVBO <|-- VBOStaticVNTTanBi
  ModernVBO <|-- VBOStaticVT
  ModernVBO <|-- VBOStaticVw
  VBOStaticVC <|-- VBOStaticVCLines
```
