---
title: OpenGL
color: '#58a6ff'
tags: [class-map, canvas]
---

**OpenGL**: 137 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/OpenGL|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## GeometryInstancer
`class GeometryInstancer`  
GeometryInstancer.h line 24 · Framework / GL

## GLCubeMap
`class GLCubeMap : LinkedList`  
GLCubeMap.h line 23 · Framework / GL
- Holds a list of `LoadedTexture`
- References `GLSetup`

## GLPrimitive
`struct GLPrimitive : ListItem`  
GLPrimitives.h line 25 · Framework / GL
- 2 derived classes

## GLPrimitives
`struct GLPrimitives : LinkedList`  
GLPrimitives.h line 111 · Framework / GL
- Holds a list of `GLPrimitive`

## GLQuad
`struct GLQuad : ListItem`  
GLPrimitives.h line 74 · Framework / GL
- Uses `Cartesian`

## GLQuads
`struct GLQuads : LinkedList`  
GLPrimitives.h line 87 · Framework / GL
- Holds a list of `GLQuad`

## GLRect
`struct GLRect : GLPrimitive`  
GLPrimitives.h line 46 · Framework / GL

## GLRects
`struct GLRects : LinkedList`  
GLPrimitives.h line 65 · Framework / GL
- Holds a list of `GLRect`

## GLTriangle
`struct GLTriangle : GLPrimitive`  
GLPrimitives.h line 27 · Framework / GL

## GLClipStack
`class GLClipStack : Cartesians`  
GLScissor.h line 22 · Framework / GL
- Contains [[Canvases/3D#Cartesians]]
- Uses `Cartesian`

## GLTransform
`class GLTransform : ListItem`  
GLTransform.h line 20 · Framework / GL
- Uses `Vertexd`

## GLTransforms
`class GLTransforms : LinkedList`  
GLTransform.h line 241 · Framework / GL
- Holds a list of `GLTransform`

## _GPU_DEVICE
`struct _GPU_DEVICE`  
glext.h line 438 · Framework / GL / Context

## BlendModes
`class BlendModes`  
GLSetup.h line 154 · Framework / GL / Context
- Uses `Indexed`

## BlendOp
`struct BlendOp`  
GLSetup.h line 106 · Framework / GL / Context

## Blends
`class Blends`  
GLSetup.h line 411 · Framework / GL / Context

## GLSetup
`class GLSetup`  
GLSetup.h line 563 · Framework / GL / Context
- Uses `Indexed`

## GLTexImage
`class GLTexImage`  
GLSetup.h line 1389 · Framework / GL / Context
- Contains [[Canvases/Data and Color#ZIndexed]]

## DisplayList
`class DisplayList : ListItem`  
DisplayList.h line 63 · Framework / GL / Display Lists (defunct)
- 6 derived classes

## DisplayLists
`class DisplayLists : LinkedList`  
DisplayList.h line 136 · Framework / GL / Display Lists (defunct)
- Holds a list of `DisplayList`

## DisplayListses
`class DisplayListses : ListItem`  
DisplayList.h line 211 · Framework / GL / Display Lists (defunct)
- Contains [[Canvases/Core and Platform#matrix2d]]

## DisplayListSet
`class DisplayListSet : ListItem`  
DisplayList.h line 218 · Framework / GL / Display Lists (defunct)

## DisplayListSets
`class DisplayListSets : LinkedList`  
DisplayList.h line 222 · Framework / GL / Display Lists (defunct)

## DisplayListTest
`class DisplayListTest : DisplayList`  
GLDisplayListTest.h line 25 · Framework / GL / Display Lists (defunct)
- Uses `GLImage`

## DisplayListTest2
`class DisplayListTest2 : DisplayList`  
GLDisplayListTest.h line 41 · Framework / GL / Display Lists (defunct)

## DisplayListTest3
`class DisplayListTest3 : DisplayList`  
GLDisplayListTest.h line 52 · Framework / GL / Display Lists (defunct)

## DisplayListTest4
`class DisplayListTest4 : DisplayList`  
GLDisplayListTest.h line 63 · Framework / GL / Display Lists (defunct)

## DisplayListTest5
`class DisplayListTest5 : DisplayList`  
GLDisplayListTest.h line 75 · Framework / GL / Display Lists (defunct)

## GLDisplayListTest
`class GLDisplayListTest : GLWindow`  
GLDisplayListTest.h line 86 · Framework / GL / Display Lists (defunct)
- Contains `DisplayLists`, `DisplayListTest2`

## DLCircle2d
`class DLCircle2d`  
Shape.h line 23 · Framework / GL / Display Lists (defunct)
- Contains `DisplayList`

## DepthStencilBuffer
`struct DepthStencilBuffer`  
FBO.h line 37 · Framework / GL / FBO

## FBO
`class FBO`  
FBO.h line 93 · Framework / GL / FBO
- Uses `Blends`, `Crayon`
- 1 derived class

## FBOBindings
`class FBOBindings : LinkedList`  
FBO.h line 81 · Framework / GL / FBO
- Holds a list of `FBOBound`

## FBOBound
`class FBOBound : ListItem`  
FBO.h line 74 · Framework / GL / FBO
- References `FBO`

## FBOColor
`class FBOColor : FBO`  
FBO.h line 1036 · Framework / GL / FBO
- Uses `Cartesian`, `Crayon`
- 1 derived class

## FBOColorDepth
`class FBOColorDepth : FBOColor`  
FBO.h line 1115 · Framework / GL / FBO
- 1 derived class

## FBOColorDepthStencil
`class FBOColorDepthStencil : FBOColorDepth`  
FBO.h line 1141 · Framework / GL / FBO
- Uses `Cartesian`

## FObject
`class FObject : ListItem`  
FObject.h line 32 · Framework / GL / FBO
- Contains `FBOColor`, `FBOColorDepthStencil`, [[Canvases/Proce55 Processes#FireAndForgetLimitedWrappingProce55Viewer2d]], [[Canvases/2D#MapPosition]], [[Canvases/2D#ScreenPosition]], [[Canvases/Proce55 Processes#ZoneData]]

## ForeverWrappingQuadLayer
`class ForeverWrappingQuadLayer : ListItem`  
ForeverWrappingQuadLayers.h line 25 · Framework / GL / FBO
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`

## ForeverWrappingQuadLayers
`class ForeverWrappingQuadLayers : LinkedList`  
ForeverWrappingQuadLayers.h line 67 · Framework / GL / FBO
- Holds a list of `ForeverWrappingQuadLayer`
- Contains [[Canvases/2D#ScreenPosition]]
- Uses `Cartesian`, `Cartesiand`

## ForeverWrappingTiledFilm
`class ForeverWrappingTiledFilm : ListItem`  
ForeverWrappingQuadLayers.h line 171 · Framework / GL / FBO
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Cartesiand`, `Crayon`

## ForeverWrappingTiledFilms
`class ForeverWrappingTiledFilms : LinkedList`  
ForeverWrappingQuadLayers.h line 218 · Framework / GL / FBO
- Holds a list of `ForeverWrappingQuadLayer`
- Contains [[Canvases/2D#ScreenPosition]]
- Uses `Cartesian`, `Cartesiand`

## ParallaxFWQL
`class ParallaxFWQL : ListItem`  
ForeverWrappingQuadLayers.h line 140 · Framework / GL / FBO
- Contains `ForeverWrappingQuadLayers`

## ParallaxFWQLs
`class ParallaxFWQLs : LinkedList`  
ForeverWrappingQuadLayers.h line 146 · Framework / GL / FBO
- Holds a list of `ParallaxFWQL`
- Uses `Cartesian`

## ParallaxFWTF
`class ParallaxFWTF : ListItem`  
ForeverWrappingQuadLayers.h line 293 · Framework / GL / FBO
- Contains `ForeverWrappingTiledFilms`

## ParallaxFWTFs
`class ParallaxFWTFs : LinkedList`  
ForeverWrappingQuadLayers.h line 299 · Framework / GL / FBO
- Holds a list of `ParallaxFWTF`
- Uses `Cartesian`

## GLSLShader
`class GLSLShader`  
GLSL2Shader.h line 27 · Framework / GL / GLSL
- Uses `Blends`, `Cartesian`
- 196 derived classes

## SimpleShader
`class SimpleShader : ListItem`  
LoadProgram.h line 38 · Framework / GL / GLSL

## Attribute
`class Attribute : ListItem`  
Shader.h line 203 · Framework / GL / GLSL

## Attributes
`class Attributes : LinkedList`  
Shader.h line 208 · Framework / GL / GLSL
- Holds a list of `Attribute`

## Shader
`class Shader : ListItem`  
Shader.h line 219 · Framework / GL / GLSL

## ShaderLibrary
`class ShaderLibrary`  
Shader.h line 311 · Framework / GL / GLSL
- Contains `ShaderPrograms`, `Shaders`

## ShaderProgram
`class ShaderProgram : ListItem`  
Shader.h line 262 · Framework / GL / GLSL
- Contains `Attributes`, `Uniforms`
- References `Shader`

## ShaderPrograms
`class ShaderPrograms : LinkedList`  
Shader.h line 293 · Framework / GL / GLSL
- Holds a list of `ShaderProgram`

## Shaders
`class Shaders : LinkedList`  
Shader.h line 253 · Framework / GL / GLSL
- Holds a list of `Shader`

## Uniform
`class Uniform : ListItem`  
Shader.h line 53 · Framework / GL / GLSL

## Uniforms
`class Uniforms : LinkedList`  
Shader.h line 185 · Framework / GL / GLSL
- Holds a list of `Uniform`

## pBuffer
`class pBuffer`  
pBuffer.h line 23 · Framework / GL / PBUFFER
- References [[Canvases/Interface and GUI#Display]]

## pBufferWindow
`class pBufferWindow : GLWindow`  
pBufferWindow.h line 28 · Framework / GL / PBUFFER
- Contains [[Canvases/3D#gCamera]]
- References `pBuffer`

## GLGenTextureSettings
`class GLGenTextureSettings`  
GLGenTextureSettings.h line 18 · Framework / GL / Textures

## GLImage
`class GLImage : ListItem`  
GLImage.h line 39 · Framework / GL / Textures
- References [[Canvases/2D#CPUImage]]

## ImageHandle
`class ImageHandle : ListItem`  
GLImage.h line 145 · Framework / GL / Textures
- Uses `GLImage`
- 1 derived class

## Images
`class Images : LinkedList`  
GLImage.h line 152 · Framework / GL / Textures
- Holds a list of `ImageHandle`

## ImageSet
`class ImageSet : ListItem`  
GLImage.h line 230 · Framework / GL / Textures
- Contains `Images`

## ImageSets
`class ImageSets : LinkedList`  
GLImage.h line 242 · Framework / GL / Textures
- Holds a list of `ImageSet`

## SpriteSheet
`class SpriteSheet : ListItem`  
SpriteSheet.h line 72 · Framework / GL / Textures
- Contains `SpriteSheetFilms`, [[Canvases/Data and Color#ZIndexed]]
- Uses `GLImage`

## SpriteSheetFilm
`class SpriteSheetFilm : ListItem`  
SpriteSheet.h line 65 · Framework / GL / Textures
- Contains `SpriteSheetFilmFrames`
- References `SpriteSheetFilmFrame`

## SpriteSheetFilmFrame
`class SpriteSheetFilmFrame : ListItem`  
SpriteSheet.h line 60 · Framework / GL / Textures
- References `SpriteSheetSprite`

## SpriteSheetFilmFrameHandle
`class SpriteSheetFilmFrameHandle : ListItem`  
SpriteSheet.h line 62 · Framework / GL / Textures
- References `SpriteSheetFilmFrame`

## SpriteSheetFilmFrameHandles
`class SpriteSheetFilmFrameHandles : LinkedList`  
SpriteSheet.h line 62 · Framework / GL / Textures
- Holds a list of `SpriteSheetFilmFrameHandle`

## SpriteSheetFilmFrames
`class SpriteSheetFilmFrames : LinkedList`  
SpriteSheet.h line 62 · Framework / GL / Textures
- Holds a list of `SpriteSheetFilmFrame`

## SpriteSheetFilmHandle
`class SpriteSheetFilmHandle : ListItem`  
SpriteSheet.h line 69 · Framework / GL / Textures
- References `SpriteSheetFilm`

## SpriteSheetFilmHandles
`class SpriteSheetFilmHandles : LinkedList`  
SpriteSheet.h line 69 · Framework / GL / Textures
- Holds a list of `SpriteSheetFilmHandle`

## SpriteSheetFilms
`class SpriteSheetFilms : LinkedList`  
SpriteSheet.h line 69 · Framework / GL / Textures
- Holds a list of `SpriteSheetFilm`

## SpriteSheetHandle
`class SpriteSheetHandle : ListItem`  
SpriteSheet.h line 128 · Framework / GL / Textures
- References `SpriteSheet`

## SpriteSheetHandles
`class SpriteSheetHandles : LinkedList`  
SpriteSheet.h line 128 · Framework / GL / Textures
- Holds a list of `SpriteSheetHandle`

## SpriteSheets
`class SpriteSheets : LinkedList`  
SpriteSheet.h line 128 · Framework / GL / Textures
- Holds a list of `SpriteSheet`

## SpriteSheetSprite
`class SpriteSheetSprite : ListItem`  
SpriteSheet.h line 26 · Framework / GL / Textures
- Contains `VBOStaticVT`
- Uses `Cartesian`, `Cartesiand`

## SpriteSheetSpriteHandle
`class SpriteSheetSpriteHandle : ListItem`  
SpriteSheet.h line 57 · Framework / GL / Textures
- References `SpriteSheetSprite`

## SpriteSheetSpriteHandles
`class SpriteSheetSpriteHandles : LinkedList`  
SpriteSheet.h line 57 · Framework / GL / Textures
- Holds a list of `SpriteSheetSpriteHandle`

## SpriteSheetSprites
`class SpriteSheetSprites : LinkedList`  
SpriteSheet.h line 57 · Framework / GL / Textures
- Holds a list of `SpriteSheetSprite`

## LoadedTexture
`class LoadedTexture : ListItem`  
TextureLibrary.h line 39 · Framework / GL / Textures
- Uses `GLImage`

## LoadedTextureHandle
`class LoadedTextureHandle : ListItem`  
TextureLibrary.h line 76 · Framework / GL / Textures
- References `LoadedTexture`

## LoadedTextureHandles
`class LoadedTextureHandles : LinkedList`  
TextureLibrary.h line 76 · Framework / GL / Textures
- Holds a list of `LoadedTextureHandle`

## LoadedTextures
`class LoadedTextures : LinkedList`  
TextureLibrary.h line 76 · Framework / GL / Textures
- Holds a list of `LoadedTexture`

## TextureLibrary
`class TextureLibrary : ListItem`  
TextureLibrary.h line 158 · Framework / GL / Textures
- References `GLSetup`

## TextureCard
`class TextureCard : NamedHandle`  
TextureRolodex.h line 23 · Framework / GL / Textures
- Uses `GLImage`

## TextureRolodex
`class TextureRolodex : LinkedList`  
TextureRolodex.h line 35 · Framework / GL / Textures
- Holds a list of `TextureCard`

## VBODynamicVC
`class VBODynamicVC : ModernVBO`  
Dynamic_VBO_VC.h line 18 · Framework / GL / VBO

## GLMPackedVertex
`struct GLMPackedVertex`  
GLMVBO.h line 27 · Framework / GL / VBO

## GLMVBO
`class GLMVBO`  
GLMVBO.h line 36 · Framework / GL / VBO

## ModernVBO
`class ModernVBO : MVBO`  
ModernVBO.h line 60 · Framework / GL / VBO · template
- 12 derived classes

## MVBO
`class MVBO : ListItem`  
ModernVBO.h line 43 · Framework / GL / VBO
- 1 derived class

## MVBOs
`class MVBOs : LinkedList`  
ModernVBO.h line 55 · Framework / GL / VBO
- Holds a list of `MVBO`

## VBO
`class VBO : ListItem`  
OldVBO.h line 86 · Framework / GL / VBO
- Contains [[Canvases/3D#Matrix3]], [[Canvases/3D#Matrix4]], [[Canvases/3D#Vertices]]
- 1 derived class

## VBO16
`class VBO16 : VBO`  
OldVBO.h line 186 · Framework / GL / VBO
- References `VBO_Vertex16`

## VBO_Vertex12
`struct VBO_Vertex12`  
OldVBO.h line 69 · Framework / GL / VBO

## VBO_Vertex16
`struct VBO_Vertex16`  
OldVBO.h line 77 · Framework / GL / VBO

## VBO_Vertex8
`struct VBO_Vertex8`  
OldVBO.h line 62 · Framework / GL / VBO

## VBOs
`class VBOs : LinkedList`  
OldVBO.h line 354 · Framework / GL / VBO
- Holds a list of `VBO`

## PanningWrappingMultiVBODetailSet
`class PanningWrappingMultiVBODetailSet : ListItem`  
PanningWrappingMultiVBODetail.h line 20 · Framework / GL / VBO
- References [[Canvases/Lighting and Particles#MultiColorMultiPointSprite]]
- Uses `GLImage`, `Vertexd`

## PanningWrappingMultiVBODetailSets
`class PanningWrappingMultiVBODetailSets : LinkedList`  
PanningWrappingMultiVBODetail.h line 70 · Framework / GL / VBO
- Contains [[Canvases/2D#ScreenPosition]], [[Canvases/3D#VertexHandles]]

## PWMVDTest
`class PWMVDTest : GLWindow`  
PanningWrappingMultiVBODetail.h line 133 · Framework / GL / VBO
- Contains [[Canvases/3D#LookAtPerspective]], [[Canvases/Lighting and Particles#MultiColorMultiPointSprite]], `PanningWrappingMultiVBODetailSets`
- Uses `Vertexd`

## WrappingPWMVD
`class WrappingPWMVD`  
PanningWrappingMultiVBODetail.h line 215 · Framework / GL / VBO
- Contains [[Canvases/3D#LookAtPerspective]], [[Canvases/Lighting and Particles#MultiColorMultiPointSprites]], `PanningWrappingMultiVBODetailSets`
- Uses `Vertexd`

## ModernVBOs
`class ModernVBOs : LinkedList`  
VBOFlavors.h line 33 · Framework / GL / VBO · template
- 1 derived class

## VBOStaticVCs
`class VBOStaticVCs : ModernVBOs`  
VBOFlavors.h line 38 · Framework / GL / VBO

## VBOGroup
`class VBOGroup : ListItem`  
VBOGroup.h line 21 · Framework / GL / VBO
- 1 derived class

## VBOGroupedNormalsPolys
`class VBOGroupedNormalsPolys : VBOGroup`  
VBOGroup.h line 26 · Framework / GL / VBO
- Contains `VBOStaticVC`, `VBOStaticVCLines`

## VBONormalsPolysGroup
`class VBONormalsPolysGroup : LinkedList`  
VBOGroup.h line 207 · Framework / GL / VBO
- Holds a list of `VBOGroupedNormalsPolys`

## VBONormalsPolysGroupHandle
`class VBONormalsPolysGroupHandle : ListItem`  
VBOGroup.h line 438 · Framework / GL / VBO
- References `VBONormalsPolysGroup`

## VBONormalsPolysGroupHandles
`class VBONormalsPolysGroupHandles : LinkedList`  
VBOGroup.h line 438 · Framework / GL / VBO
- Holds a list of `VBONormalsPolysGroupHandle`

## VBONormalsPolysGroups
`class VBONormalsPolysGroups : LinkedList`  
VBOGroup.h line 416 · Framework / GL / VBO
- Holds a list of `VBONormalsPolysGroup`

## VBOTriangle
`class VBOTriangle : ListItem`  
VBOTriangles.h line 26 · Framework / GL / VBO
- Contains [[Canvases/Data and Color#Integers]]
- Uses `Indexed`

## VBOTriangles
`class VBOTriangles : LinkedList`  
VBOTriangles.h line 54 · Framework / GL / VBO
- Holds a list of `VBOTriangle`

## VBO_V
`struct VBO_V`  
VBO_V.h line 18 · Framework / GL / VBO / Flavors

## VBOStaticV
`class VBOStaticV : ModernVBO`  
VBO_V.h line 25 · Framework / GL / VBO / Flavors

## VBO_VC
`struct VBO_VC`  
VBO_VC.h line 18 · Framework / GL / VBO / Flavors

## VBOStaticVC
`class VBOStaticVC : ModernVBO`  
VBO_VC.h line 27 · Framework / GL / VBO / Flavors
- 1 derived class

## VBOStaticVCLines
`class VBOStaticVCLines : VBOStaticVC`  
VBO_VCLines.h line 18 · Framework / GL / VBO / Flavors

## VBO_VN
`struct VBO_VN`  
VBO_VN.h line 18 · Framework / GL / VBO / Flavors

## VBOStaticVN
`class VBOStaticVN : ModernVBO`  
VBO_VN.h line 27 · Framework / GL / VBO / Flavors
- Uses `Vertex`

## VBO_VNC
`struct VBO_VNC`  
VBO_VNC.h line 18 · Framework / GL / VBO / Flavors

## VBOStaticVNC
`class VBOStaticVNC : ModernVBO`  
VBO_VNC.h line 29 · Framework / GL / VBO / Flavors
- Uses `Vertex`

## VBO_VNT
`struct VBO_VNT`  
VBO_VNT.h line 18 · Framework / GL / VBO / Flavors

## VBOStaticVNT
`class VBOStaticVNT : ModernVBO`  
VBO_VNT.h line 29 · Framework / GL / VBO / Flavors
- Uses `Vertex`

## VBO_VNTC
`struct VBO_VNTC`  
VBO_VNTC.h line 18 · Framework / GL / VBO / Flavors

## VBOStaticVNTC
`class VBOStaticVNTC : ModernVBO`  
VBO_VNTC.h line 25 · Framework / GL / VBO / Flavors
- Uses `Vertex`

## VBO_VNTCTan
`struct VBO_VNTCTan`  
VBO_VNTCTan.h line 18 · Framework / GL / VBO / Flavors

## VBOStaticVNTCTan
`class VBOStaticVNTCTan : ModernVBO`  
VBO_VNTCTan.h line 26 · Framework / GL / VBO / Flavors
- Uses `Vertex`

## VBO_VNTTan
`struct VBO_VNTTan`  
VBO_VNTTan.h line 24 · Framework / GL / VBO / Flavors

## VBOStaticVNTTan
`class VBOStaticVNTTan : ModernVBO`  
VBO_VNTTan.h line 31 · Framework / GL / VBO / Flavors
- Uses `Vertex`

## VBO_VNTTanBi
`struct VBO_VNTTanBi`  
VBO_VNTTanBi.h line 19 · Framework / GL / VBO / Flavors

## VBOStaticVNTTanBi
`class VBOStaticVNTTanBi : ModernVBO`  
VBO_VNTTanBi.h line 27 · Framework / GL / VBO / Flavors

## VBO_VT
`struct VBO_VT`  
VBO_VT.h line 18 · Framework / GL / VBO / Flavors

## VBOStaticVT
`class VBOStaticVT : ModernVBO`  
VBO_VT.h line 27 · Framework / GL / VBO / Flavors

## VBO_Vw
`struct VBO_Vw`  
VBO_Vw.h line 18 · Framework / GL / VBO / Flavors

## VBOStaticVw
`class VBOStaticVw : ModernVBO`  
VBO_Vw.h line 26 · Framework / GL / VBO / Flavors

## Cartesians (in 3D)
Defined in [[Canvases/3D#Cartesians]] (Cartesian.h line 565).

## CPUImage (in 2D)
Defined in [[Canvases/2D#CPUImage]] (ImageLoader.h line 25).

## Display (in Interface and GUI)
Defined in [[Canvases/Interface and GUI#Display]] (Display.h line 24).

## Film (in 2D)
Defined in [[Canvases/2D#Film]] (Film.h line 34).

## FireAndForgetLimitedWrappingProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#FireAndForgetLimitedWrappingProce55Viewer2d]] (FireAndForgetLimitedWrappingProce55Viewer2d.h line 20).

## gCamera (in 3D)
Defined in [[Canvases/3D#gCamera]] (Camera.h line 30).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## Integers (in Data and Color)
Defined in [[Canvases/Data and Color#Integers]] (Numbers.h line 90).

## LookAtPerspective (in 3D)
Defined in [[Canvases/3D#LookAtPerspective]] (LookAtPerspective.h line 38).

## MapPosition (in 2D)
Defined in [[Canvases/2D#MapPosition]] (MapPosition.h line 18).

## matrix2d (in Core and Platform)
Defined in [[Canvases/Core and Platform#matrix2d]] (macros.h line 105).

## Matrix3 (in 3D)
Defined in [[Canvases/3D#Matrix3]] (dhpowareMath.h line 769).

## Matrix4 (in 3D)
Defined in [[Canvases/3D#Matrix4]] (dhpowareMath.h line 1070).

## MultiColorMultiPointSprite (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#MultiColorMultiPointSprite]] (MultiPointSprite.h line 109).

## MultiColorMultiPointSprites (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#MultiColorMultiPointSprites]] (MultiPointSprite.h line 255).

## NamedHandle (in Data and Color)
Defined in [[Canvases/Data and Color#NamedHandle]] (ListItem.h line 105).

## ScreenPosition (in 2D)
Defined in [[Canvases/2D#ScreenPosition]] (ScreenPosition.h line 21).

## VertexHandles (in 3D)
Defined in [[Canvases/3D#VertexHandles]] (Vertex.h line 889).

## Vertices (in 3D)
Defined in [[Canvases/3D#Vertices]] (Vertex.h line 943).

## ZIndexed (in Data and Color)
Defined in [[Canvases/Data and Color#ZIndexed]] (ZIndexed.h line 22).

## ZoneData (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#ZoneData]] (Proce55or.h line 42).
