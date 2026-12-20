---
title: Examples and Tests
color: '#ffa657'
tags: [class-map, canvas]
---

**Examples and Tests**: 82 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Examples and Tests|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## ATFontTest
`class ATFontTest : GLWindow`  
ATFontTest.h line 20 · Framework / Examples and Tests

## BestRectTest
`class BestRectTest : GLWindow`  
BestRectTest.h line 20 · Framework / Examples and Tests
- Uses `Cartesiand`

## Blend8WayTest
`class Blend8WayTest : GLWindow`  
Blend8WayTest.h line 21 · Framework / Examples and Tests
- Uses `GLImage`

## Blur3D
`class Blur3D : GLWindow`  
Blur3D.h line 26 · Framework / Examples and Tests

## BouncingBall
`class BouncingBall : GLWindow`  
BouncingBall.h line 21 · Framework / Examples and Tests
- Uses `Cartesian`, `GLImage`

## Curve2dTest
`class Curve2dTest : GLWindow`  
Curve2dTest.h line 21 · Framework / Examples and Tests
- References [[Canvases/3D#Vertices]]
- Uses `Cartesiand`

## DJTest
`class DJTest : GLWindow`  
DJTest.h line 19 · Framework / Examples and Tests

## DLTilemapTest
`class DLTilemapTest : GLWindow`  
DLTilemapTest.h line 20 · Framework / Examples and Tests
- Contains [[Canvases/2D#MassiveTileMap2d]], [[Canvases/2D#TileSet2d]]
- Uses `Cartesian`

## FastGUITest
`class FastGUITest : GLWindow`  
FastGUITest.h line 25 · Framework / Examples and Tests

## FBOBoxCameraTest
`class FBOBoxCameraTest : GLWindow`  
FBOBoxCameraTest.h line 19 · Framework / Examples and Tests
- Contains [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#LookAtPerspective]]
- Uses `Vertexd`

## FBOSwapperTest
`class FBOSwapperTest : GLWindow`  
FBOSwapperTest.h line 21 · Framework / Examples and Tests
- References [[Canvases/OpenGL#FBOColor]]
- Uses `GLImage`

## MultiDepthFBOTest
`class MultiDepthFBOTest : GLWindow`  
FBOTests.h line 20 · Framework / Examples and Tests
- Contains [[Canvases/OpenGL#FBOColorDepth]]

## MultiFBOStackTest
`class MultiFBOStackTest : GLWindow`  
FBOTests.h line 56 · Framework / Examples and Tests
- Contains [[Canvases/OpenGL#FBOColorDepth]], [[Canvases/OpenGL#FBOColorDepthStencil]]

## Fluid3dTest
`class Fluid3dTest : GLWindow`  
Fluid3dTest.h line 19 · Framework / Examples and Tests

## FreetypeTest
`class FreetypeTest : GLWindow`  
FreetypeTest.h line 25 · Framework / Examples and Tests
- References [[Canvases/Fonts#FreetypeFont]], [[Canvases/Fonts#FreetypeGlyph]]

## FWTFTest
`class FWTFTest : GLWindow`  
FWTFTest.h line 19 · Framework / Examples and Tests
- Contains [[Canvases/OpenGL#ForeverWrappingTiledFilms]]

## GLFAFTester
`class GLFAFTester : FireAndForgetLimitedWrappingProce55Viewer2d`  
GLFAFTester.h line 22 · Framework / Examples and Tests

## GLFBOColorDepthStencilTest
`class GLFBOColorDepthStencilTest : GLWindow`  
GLFBOColorDepthStencilTest.h line 21 · Framework / Examples and Tests
- Contains [[Canvases/OpenGL#FBOColorDepthStencil]], [[Canvases/3D#LookAtPerspective]]
- References [[Canvases/3D#PLY]]

## GLFontsTest
`class GLFontsTest : Presentation`  
GLFontsTest.h line 29 · Framework / Examples and Tests

## GLSimpleCubeTest
`class GLSimpleCubeTest : GLWindow`  
GLSimpleCubeTest.h line 28 · Framework / Examples and Tests
- Contains [[Canvases/OpenGL#FBOColorDepth]]
- Uses `Cartesian`

## GLSkyboxTest
`class GLSkyboxTest : GLWindow`  
GLSkyboxTest.h line 19 · Framework / Examples and Tests
- Contains [[Canvases/3D#CubicSkyboxDefinitions]]

## GLSL2ShaderTest
`class GLSL2ShaderTest : LimitedProce55Viewer2d`  
GLSL2ShaderTest.h line 44 · Framework / Examples and Tests
- References [[Canvases/Proce55 Processes#fx_Shader2d]]
- Uses `Cartesian`

## GLWindowGLTest
`class GLWindowGLTest : GLWindow`  
GLWindowGLTest.h line 19 · Framework / Examples and Tests

## GLWindowHeightmapTest
`class GLWindowHeightmapTest : GLWindow`  
GLWindowHeightmapTest.h line 23 · Framework / Examples and Tests

## SceneTest
`class SceneTest : Scene`  
GLWindowSceneTest.h line 19 · Framework / Examples and Tests

## GLWindowTest2
`class GLWindowTest2 : GLWindow`  
GLWindowTest2.h line 24 · Framework / Examples and Tests
- Uses `Crayon`

## GLWindowTest3
`class GLWindowTest3 : GLWindow`  
GLWindowTest3.h line 21 · Framework / Examples and Tests

## GLWindowTotalWidgetTest
`class GLWindowTotalWidgetTest : Presentation`  
GLWindowTotalWidgetTest.h line 29 · Framework / Examples and Tests

## GravitronTest
`class GravitronTest : GLWindow`  
GravitronTest.h line 33 · Framework / Examples and Tests
- Contains [[Canvases/2D#GravitronEmitterf2d]]
- Uses `GLImage`

## GridSplitterTest
`class GridSplitterTest : GLWindow`  
GridSplitterTest.h line 21 · Framework / Examples and Tests
- Contains [[Canvases/Core and Platform#Delay]], [[Canvases/2D#GridSplitter]]
- Uses `Cartesian`

## LatheTest
`class LatheTest : GLWindow`  
LatheTest.h line 36 · Framework / Examples and Tests
- Contains [[Canvases/3D#Cube3d]], [[Canvases/Proce55 Processes#fx_LineGraph]], [[Canvases/Proce55 Processes#fx_SectionalPercentages]], [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#Lathe]], [[Canvases/3D#LookAtPerspective]], [[Canvases/3D#PolygonList]], [[Canvases/3D#Vertices]]
- References [[Canvases/3D#LatheGuide]], [[Canvases/3D#LatheLayer]]
- Uses `Cartesiand`, `Vertexd`

## LithophaneTest
`class LithophaneTest : GLWindow`  
LithophaneTest.h line 21 · Framework / Examples and Tests
- Contains [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#Lithophane]], [[Canvases/3D#LookAtPerspective]]
- Uses `Cartesiand`

## LithophaneTest2
`class LithophaneTest2 : GLWindow`  
LithophaneTest2.h line 26 · Framework / Examples and Tests
- Contains [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#Lithophane]], [[Canvases/3D#LookAtPerspective]], [[Canvases/3D#STLFile]], [[Canvases/OpenGL#VBONormalsPolysGroup]]
- Uses `Cartesiand`

## ModernVBOTest
`class ModernVBOTest : GLWindow`  
ModernVBOTest.h line 23 · Framework / Examples and Tests
- Contains [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#LookAtPerspective]], [[Canvases/OpenGL#VBOStaticVNT]]
- References [[Canvases/3D#PLY]]
- Uses `Cartesiand`, `GLImage`

## MultiCirclePlacerTest
`class MultiCirclePlacerTest : GLWindow`  
MultiCirclePlacerTest.h line 19 · Framework / Examples and Tests
- Contains [[Canvases/2D#MultiCirclePlacer]]

## NewShaderTest
`class NewShaderTest : GLWindow`  
NewShaderTest.h line 25 · Framework / Examples and Tests
- Uses `GLImage`

## NormalAlphaMapTest
`class NormalAlphaMapTest : GLWindow`  
NormalAlphaMapTest.h line 29 · Framework / Examples and Tests
- Contains [[Canvases/3D#Cube3d]], [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#ImmediateModel]], [[Canvases/3D#LookAtPerspective]], [[Canvases/3D#PolygonList]], [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- References [[Canvases/2D#QuadGridVBO]]
- Uses `GLImage`

## NormalMap3LightTest
`class NormalMap3LightTest : GLWindow`  
NormalMapTest.h line 198 · Framework / Examples and Tests
- Contains [[Canvases/3D#Cube3d]], [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#ImmediateModel]], [[Canvases/3D#LookAtPerspective]], [[Canvases/3D#PolygonList]], [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- References [[Canvases/2D#QuadGridVBO]]
- Uses `GLImage`

## NormalMapTest
`class NormalMapTest : GLWindow`  
NormalMapTest.h line 29 · Framework / Examples and Tests
- Contains [[Canvases/3D#Cube3d]], [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#ImmediateModel]], [[Canvases/3D#LookAtPerspective]], [[Canvases/3D#PolygonList]], [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- References [[Canvases/2D#QuadGridVBO]]
- Uses `GLImage`

## NormalTest
`class NormalTest : GLWindow`  
NormalTest.h line 22 · Framework / Examples and Tests
- Contains [[Canvases/3D#LookAtPerspective]], [[Canvases/3D#mPolygon]]
- Uses `Vertex`

## PagedLithophaneTest
`class PagedLithophaneTest : GLWindow`  
PagedLithophaneTest.h line 36 · Framework / Examples and Tests
- Contains [[Canvases/3D#Cube3d]], [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#LookAtPerspective]], [[Canvases/3D#PagedLithophane]], [[Canvases/3D#PolygonList]]
- Uses `Cartesiand`, `GLImage`

## ParallaxTest
`class ParallaxTest : GLWindow`  
ParallaxTest.h line 115 · Framework / Examples and Tests
- Contains [[Canvases/2D#ParallaxPresentation2d]]

## ParallaxTest2
`class ParallaxTest2 : GLWindow`  
ParallaxTest.h line 131 · Framework / Examples and Tests
- Contains [[Canvases/2D#Parallax2di]]

## ParallaxTestBackgroundLayer
`class ParallaxTestBackgroundLayer : Presentation`  
ParallaxTest.h line 38 · Framework / Examples and Tests

## ParallaxTestLayer
`class ParallaxTestLayer : Presentation`  
ParallaxTest.h line 76 · Framework / Examples and Tests

## PixelatedFBOTest
`class PixelatedFBOTest : GLWindow`  
PixelatedFBOTest.h line 28 · Framework / Examples and Tests
- Uses `GLImage`

## PointInTriangleTest
`class PointInTriangleTest : GLWindow`  
PointInTriangleTest.h line 21 · Framework / Examples and Tests
- Contains [[Canvases/3D#ImmediateModel]], [[Canvases/3D#mPolygon]], [[Canvases/3D#PolygonList]], [[Canvases/3D#STLFile]]
- Uses `Crayon`, `Vertex`

## QuadGridVBOTest
`class QuadGridVBOTest : GLWindow`  
QuadGridVBOTest.h line 21 · Framework / Examples and Tests
- References [[Canvases/2D#QuadGridVBO]]
- Uses `Blends`, `GLImage`, `Vertexd`

## QuarterCircleTest
`class QuarterCircleTest : GLWindow`  
QuarterCircleTest.h line 19 · Framework / Examples and Tests
- Contains [[Canvases/3D#ImmediateModel]]

## RectPackTest
`class RectPackTest : GLWindow`  
RectPackTest.h line 20 · Framework / Examples and Tests
- Uses `Cartesian`

## RotatedTextureTest
`class RotatedTextureTest : GLWindow`  
RotatedTextureTest.h line 24 · Framework / Examples and Tests
- Uses `Crayon`, `GLImage`

## ScreenPositionTest
`class ScreenPositionTest : GLWindow`  
ScreenPositionTest.h line 21 · Framework / Examples and Tests
- Contains [[Canvases/2D#ScreenPosition]]

## Shaded2dShadowTest
`class Shaded2dShadowTest : GLWindow`  
Shaded2dShadowTest.h line 23 · Framework / Examples and Tests

## Shadow2DTest
`class Shadow2DTest : GLWindow`  
Shadow2DTest.h line 20 · Framework / Examples and Tests
- Contains [[Canvases/Shaders#Shadow2DProfile]]

## SmokeTest
`class SmokeTest : GLWindow`  
SmokeTest.h line 33 · Framework / Examples and Tests
- Contains [[Canvases/2D#Smoked2d]]

## SnowTest
`class SnowTest : GLWindow`  
SnowTest.h line 33 · Framework / Examples and Tests
- Contains [[Canvases/2D#Snowd2d]]

## SpaceShaderTest
`class SpaceShaderTest : GLWindow`  
SpaceShaderTest.h line 23 · Framework / Examples and Tests
- Contains [[Canvases/Shaders#ElectronCloudsProfile]], [[Canvases/Shaders#EmissionCloudsProfile]], [[Canvases/Shaders#WaterAndGroundProfile]]
- Uses `GLImage`

## SparksTest
`class SparksTest : GLWindow`  
SparksTest.h line 33 · Framework / Examples and Tests

## SpherePainterTest
`class SpherePainterTest : GLWindow`  
SpherePainterTest.h line 19 · Framework / Examples and Tests
- Contains [[Canvases/3D#SpherePainter]], [[Canvases/3D#SphereStrokes]]

## SpiralTest
`class SpiralTest : GLWindow`  
SpiralTest.h line 21 · Framework / Examples and Tests
- References [[Canvases/3D#Vertices]]

## StarfieldTestView
`class StarfieldTestView : GLWindow`  
StarfieldTestView.h line 22 · Framework / Examples and Tests
- References [[Canvases/Application and Game#SolarSystem]], [[Canvases/Application and Game#SolarSystemStarfield]]
- Uses `Cartesiand`, `Vertexd`

## StarNestTest
`class StarNestTest : GLWindow`  
StarNestTest.h line 19 · Framework / Examples and Tests
- References [[Canvases/OpenGL#FBOColor]]
- Uses `GLImage`

## MicrosoftDemo
`class MicrosoftDemo : ListItem`  
SuperSimpleMacroTest.h line 22 · Framework / Examples and Tests

## MicrosoftDemoHandle
`class MicrosoftDemoHandle : ListItem`  
SuperSimpleMacroTest.h line 23 · Framework / Examples and Tests
- References `MicrosoftDemo`

## MicrosoftDemoHandles
`class MicrosoftDemoHandles : LinkedList`  
SuperSimpleMacroTest.h line 23 · Framework / Examples and Tests
- Holds a list of `MicrosoftDemoHandle`

## MicrosoftDemos
`class MicrosoftDemos : LinkedList`  
SuperSimpleMacroTest.h line 23 · Framework / Examples and Tests
- Holds a list of `MicrosoftDemo`

## TexFontTest
`class TexFontTest : GLWindow`  
TexFontTest.h line 18 · Framework / Examples and Tests
- References [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Crayon`

## TexturedFBOPLYTest
`class TexturedFBOPLYTest : GLWindow`  
TexturedFBOPLYTest.h line 25 · Framework / Examples and Tests
- Contains [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#LookAtPerspective]], [[Canvases/2D#MapPosition]], [[Canvases/3D#Matters]]
- References [[Canvases/3D#Matter]]
- Uses `GLImage`

## LoadingSequenceThreadTester
`class LoadingSequenceThreadTester : LoadingSequenceThread`  
ThreadedLoadingTest.h line 22 · Framework / Examples and Tests

## ThreadedLoadingTest
`class ThreadedLoadingTest : ThreadedLoadingSequence`  
ThreadedLoadingTest.h line 42 · Framework / Examples and Tests
- References `LoadingSequenceThreadTester`

## TileMapTest
`class TileMapTest : GLWindow`  
TileMapTest.h line 30 · Framework / Examples and Tests
- Contains [[Canvases/2D#TileMap2d]], [[Canvases/2D#TileSet2d]]
- Uses `Cartesian`

## TileMapTest2
`class TileMapTest2 : GLWindow`  
TileMapTest.h line 108 · Framework / Examples and Tests
- Contains [[Canvases/2D#MassiveTileMap2d]], [[Canvases/2D#TileSet2d]]
- Uses `Cartesian`

## TileMapTest3
`class TileMapTest3 : GLWindow`  
TileMapTest.h line 224 · Framework / Examples and Tests
- Contains [[Canvases/2D#MassiveTileMapParallax2d]], [[Canvases/2D#TileSet2d]]
- Uses `GLImage`

## TileMapTest4
`class TileMapTest4 : GLWindow`  
TileMapTest.h line 375 · Framework / Examples and Tests
- Contains [[Canvases/2D#MassiveTileMapParallax2d]], [[Canvases/2D#TileSet2d]]
- Uses `GLImage`

## TouchGestureDetectorTest
`class TouchGestureDetectorTest : GLWindow`  
TouchGestureDetectorTest.h line 21 · Framework / Examples and Tests
- Contains [[Canvases/Interface and GUI#TouchGestureDetector]]

## TouchTest
`class TouchTest : GLWindow`  
TouchTest.h line 19 · Framework / Examples and Tests
- Uses `Crayon`

## TraerParticleTest
`class TraerParticleTest : GLWindow`  
TraerParticleTest.h line 33 · Framework / Examples and Tests
- Contains [[Canvases/Lighting and Particles#ParticleSystem]]
- References [[Canvases/Lighting and Particles#Particle]]
- Uses `GLImage`

## WindowsKeyboardTest
`class WindowsKeyboardTest : GLWindow`  
WindowsKeyboardTest.h line 21 · Framework / Examples and Tests

## WireframeTest
`class WireframeTest : GLWindow`  
WireframeTest.h line 24 · Framework / Examples and Tests
- Contains [[Canvases/3D#LookAtPerspective]], [[Canvases/OpenGL#VBOStaticVw]]
- References [[Canvases/3D#PLY]]

## WorldShaderTest
`class WorldShaderTest : GLWindow`  
WorldShaderTest.h line 21 · Framework / Examples and Tests
- References [[Canvases/OpenGL#VBO]], [[Canvases/Shaders#WorldShader]]

## ZigguratTest
`class ZigguratTest : GLWindow`  
ZigguratTest.h line 20 · Framework / Examples and Tests

## ZonedProce55orsTest
`class ZonedProce55orsTest : ZSortedFAFZonedProce55Viewer2d`  
ZonedProce55orsTest.h line 21 · Framework / Examples and Tests

## Cube3d (in 3D)
Defined in [[Canvases/3D#Cube3d]] (Cube.h line 30).

## CubicSkyboxDefinitions (in 3D)
Defined in [[Canvases/3D#CubicSkyboxDefinitions]] (Skybox.h line 617).

## Delay (in Core and Platform)
Defined in [[Canvases/Core and Platform#Delay]] (Delay.h line 25).

## ElectronCloudsProfile (in Shaders)
Defined in [[Canvases/Shaders#ElectronCloudsProfile]] (SpaceShaders.h line 2708).

## EmissionCloudsProfile (in Shaders)
Defined in [[Canvases/Shaders#EmissionCloudsProfile]] (SpaceShaders.h line 220).

## FBOColor (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColor]] (FBO.h line 1036).

## FBOColorDepth (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColorDepth]] (FBO.h line 1115).

## FBOColorDepthStencil (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColorDepthStencil]] (FBO.h line 1141).

## FireAndForgetLimitedWrappingProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#FireAndForgetLimitedWrappingProce55Viewer2d]] (FireAndForgetLimitedWrappingProce55Viewer2d.h line 20).

## ForeverWrappingTiledFilms (in OpenGL)
Defined in [[Canvases/OpenGL#ForeverWrappingTiledFilms]] (ForeverWrappingQuadLayers.h line 218).

## FreetypeFont (in Fonts)
Defined in [[Canvases/Fonts#FreetypeFont]] (FreeType.h line 391).

## FreetypeGlyph (in Fonts)
Defined in [[Canvases/Fonts#FreetypeGlyph]] (FreeType.h line 212).

## fx_LineGraph (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_LineGraph]] (fx_LineGraph.h line 29).

## fx_SectionalPercentages (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_SectionalPercentages]] (fx_SectionalPercentages.h line 22).

## fx_Shader2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Shader2d]] (fx_Shader2d.h line 77).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## GravitronEmitterf2d (in 2D)
Defined in [[Canvases/2D#GravitronEmitterf2d]] (Gravitron2d.h line 153).

## GridSplitter (in 2D)
Defined in [[Canvases/2D#GridSplitter]] (GridSplitter.h line 438).

## ImmediateLighting (in 3D)
Defined in [[Canvases/3D#ImmediateLighting]] (LookAtPerspective.h line 299).

## ImmediateModel (in 3D)
Defined in [[Canvases/3D#ImmediateModel]] (Model.h line 74).

## Lathe (in 3D)
Defined in [[Canvases/3D#Lathe]] (Lathe.h line 233).

## LatheGuide (in 3D)
Defined in [[Canvases/3D#LatheGuide]] (Lathe.h line 42).

## LatheLayer (in 3D)
Defined in [[Canvases/3D#LatheLayer]] (Lathe.h line 131).

## LimitedProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#LimitedProce55Viewer2d]] (LimitedProce55Viewer2d.h line 20).

## Lithophane (in 3D)
Defined in [[Canvases/3D#Lithophane]] (Lithophane.h line 153).

## LoadingSequenceThread (in Core and Platform)
Defined in [[Canvases/Core and Platform#LoadingSequenceThread]] (LoadingSequence.h line 73).

## LookAtPerspective (in 3D)
Defined in [[Canvases/3D#LookAtPerspective]] (LookAtPerspective.h line 38).

## MapPosition (in 2D)
Defined in [[Canvases/2D#MapPosition]] (MapPosition.h line 18).

## MassiveTileMap2d (in 2D)
Defined in [[Canvases/2D#MassiveTileMap2d]] (TileMap2d.h line 544).

## MassiveTileMapParallax2d (in 2D)
Defined in [[Canvases/2D#MassiveTileMapParallax2d]] (Parallax2D.h line 217).

## Matter (in 3D)
Defined in [[Canvases/3D#Matter]] (Matter.h line 37).

## Matters (in 3D)
Defined in [[Canvases/3D#Matters]] (Matter.h line 369).

## mPolygon (in 3D)
Defined in [[Canvases/3D#mPolygon]] (Polygon.h line 40).

## MultiCirclePlacer (in 2D)
Defined in [[Canvases/2D#MultiCirclePlacer]] (MultiCirclePlacer.h line 101).

## PagedLithophane (in 3D)
Defined in [[Canvases/3D#PagedLithophane]] (PagedLithophane.h line 487).

## Parallax2di (in 2D)
Defined in [[Canvases/2D#Parallax2di]] (Parallax2D.h line 126).

## ParallaxPresentation2d (in 2D)
Defined in [[Canvases/2D#ParallaxPresentation2d]] (Parallax2D.h line 52).

## Particle (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#Particle]] (Particle.h line 34).

## ParticleSystem (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#ParticleSystem]] (Particles.h line 41).

## PLY (in 3D)
Defined in [[Canvases/3D#PLY]] (PLY.h line 81).

## PolygonList (in 3D)
Defined in [[Canvases/3D#PolygonList]] (Polygon.h line 1032).

## Presentation (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Presentation]] (Presentation.h line 27).

## QuadGridVBO (in 2D)
Defined in [[Canvases/2D#QuadGridVBO]] (QuadGridVBO.h line 48).

## Scene (in 3D)
Defined in [[Canvases/3D#Scene]] (Scene.h line 35).

## ScreenPosition (in 2D)
Defined in [[Canvases/2D#ScreenPosition]] (ScreenPosition.h line 21).

## Shadow2DProfile (in Shaders)
Defined in [[Canvases/Shaders#Shadow2DProfile]] (Shadows2DShader.h line 725).

## Smoked2d (in 2D)
Defined in [[Canvases/2D#Smoked2d]] (Smoke2d.h line 115).

## Snowd2d (in 2D)
Defined in [[Canvases/2D#Snowd2d]] (Snow2d.h line 100).

## SolarSystem (in Application and Game)
Defined in [[Canvases/Application and Game#SolarSystem]] (Universe.h line 412).

## SolarSystemStarfield (in Application and Game)
Defined in [[Canvases/Application and Game#SolarSystemStarfield]] (SolarSystemStarfield.h line 601).

## SpherePainter (in 3D)
Defined in [[Canvases/3D#SpherePainter]] (SpherePainter.h line 534).

## SphereStrokes (in 3D)
Defined in [[Canvases/3D#SphereStrokes]] (SpherePainter.h line 438).

## STLFile (in 3D)
Defined in [[Canvases/3D#STLFile]] (STLFile.h line 500).

## TexFont (in Fonts)
Defined in [[Canvases/Fonts#TexFont]] (TexFont.h line 71).

## ThreadedLoadingSequence (in Core and Platform)
Defined in [[Canvases/Core and Platform#ThreadedLoadingSequence]] (LoadingSequence.h line 83).

## TileMap2d (in 2D)
Defined in [[Canvases/2D#TileMap2d]] (TileMap2d.h line 450).

## TileSet2d (in 2D)
Defined in [[Canvases/2D#TileSet2d]] (TileMap2d.h line 253).

## TouchGestureDetector (in Interface and GUI)
Defined in [[Canvases/Interface and GUI#TouchGestureDetector]] (TouchGestureDetector.h line 23).

## VBO (in OpenGL)
Defined in [[Canvases/OpenGL#VBO]] (OldVBO.h line 86).

## VBONormalsPolysGroup (in OpenGL)
Defined in [[Canvases/OpenGL#VBONormalsPolysGroup]] (VBOGroup.h line 207).

## VBOStaticVNT (in OpenGL)
Defined in [[Canvases/OpenGL#VBOStaticVNT]] (VBO_VNT.h line 29).

## VBOStaticVNTTanBi (in OpenGL)
Defined in [[Canvases/OpenGL#VBOStaticVNTTanBi]] (VBO_VNTTanBi.h line 27).

## VBOStaticVw (in OpenGL)
Defined in [[Canvases/OpenGL#VBOStaticVw]] (VBO_Vw.h line 26).

## Vertices (in 3D)
Defined in [[Canvases/3D#Vertices]] (Vertex.h line 943).

## WaterAndGroundProfile (in Shaders)
Defined in [[Canvases/Shaders#WaterAndGroundProfile]] (SpaceShaders.h line 44).

## WorldShader (in Shaders)
Defined in [[Canvases/Shaders#WorldShader]] (WorldShader.h line 53).

## ZSortedFAFZonedProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#ZSortedFAFZonedProce55Viewer2d]] (ZSortedFAFZonedProce55Viewer2d.h line 21).
