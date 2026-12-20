---
title: Examples and Tests diagrams
tags: [class-map, mermaid]
---

# Examples and Tests: class diagrams

Mermaid class diagrams for the Examples and Tests subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Examples and Tests|Open the canvas]] · [[Home|Subsystem map]]

## Examples and Tests (part 1 of 2)
70 classes from ATFontTest.h, BestRectTest.h, Blend8WayTest.h, Blur3D.h, BouncingBall.h, Curve2dTest.h, DJTest.h, DLTilemapTest.h, FBOBoxCameraTest.h, FBOSwapperTest.h, FBOTests.h, FWTFTest.h, FastGUITest.h, Fluid3dTest.h, FreetypeTest.h, GLFAFTester.h, GLFBOColorDepthStencilTest.h, GLFontsTest.h, GLSL2ShaderTest.h, GLSimpleCubeTest.h, GLSkyboxTest.h, GLWindowGLTest.h, GLWindowHeightmapTest.h, GLWindowSceneTest.h, GLWindowTest2.h, GLWindowTest3.h, GLWindowTotalWidgetTest.h, GravitronTest.h, GridSplitterTest.h, LatheTest.h, LithophaneTest.h, LithophaneTest2.h, ModernVBOTest.h, MultiCirclePlacerTest.h, NewShaderTest.h, NormalAlphaMapTest.h, NormalMapTest.h, NormalTest.h, PagedLithophaneTest.h, ParallaxTest.h, PixelatedFBOTest.h, PointInTriangleTest.h, QuadGridVBOTest.h, QuarterCircleTest.h, RectPackTest.h, RotatedTextureTest.h, ScreenPositionTest.h, Shaded2dShadowTest.h, Shadow2DTest.h, SmokeTest.h, SnowTest.h, SpaceShaderTest.h, SparksTest.h, SpherePainterTest.h, SpiralTest.h, StarNestTest.h, StarfieldTestView.h, SuperSimpleMacroTest.h, TexFontTest.h, TexturedFBOPLYTest.h, ThreadedLoadingTest.h.

```mermaid
classDiagram
  direction LR
  class ATFontTest
  class BestRectTest
  class Blend8WayTest
  class Blur3D
  class BouncingBall
  class Curve2dTest
  class DJTest
  class DLTilemapTest
  class FBOBoxCameraTest
  class FBOSwapperTest
  namespace file_FBOTests_h {
    class MultiDepthFBOTest
    class MultiFBOStackTest
  }
  class FWTFTest
  class FastGUITest
  class Fluid3dTest
  class FreetypeTest
  class GLFAFTester
  class GLFBOColorDepthStencilTest
  class GLFontsTest
  class GLSL2ShaderTest
  class GLSimpleCubeTest
  class GLSkyboxTest
  class GLWindowGLTest
  class GLWindowHeightmapTest
  class SceneTest
  class GLWindowTest2
  class GLWindowTest3
  class GLWindowTotalWidgetTest
  class GravitronTest
  class GridSplitterTest
  class LatheTest
  class LithophaneTest
  class LithophaneTest2
  class ModernVBOTest
  class MultiCirclePlacerTest
  class NewShaderTest
  class NormalAlphaMapTest
  namespace file_NormalMapTest_h {
    class NormalMap3LightTest
    class NormalMapTest
  }
  class NormalTest
  class PagedLithophaneTest
  namespace file_ParallaxTest_h {
    class ParallaxTest
    class ParallaxTest2
    class ParallaxTestBackgroundLayer
    class ParallaxTestLayer
  }
  class PixelatedFBOTest
  class PointInTriangleTest
  class QuadGridVBOTest
  class QuarterCircleTest
  class RectPackTest
  class RotatedTextureTest
  class ScreenPositionTest
  class Shaded2dShadowTest
  class Shadow2DTest
  class SmokeTest
  class SnowTest
  class SpaceShaderTest
  class SparksTest
  class SpherePainterTest
  class SpiralTest
  class StarNestTest
  class StarfieldTestView
  namespace file_SuperSimpleMacroTest_h {
    class MicrosoftDemo
    class MicrosoftDemoHandle
    class MicrosoftDemoHandles
    class MicrosoftDemos
  }
  class TexFontTest
  class TexturedFBOPLYTest
  namespace file_ThreadedLoadingTest_h {
    class LoadingSequenceThreadTester
    class ThreadedLoadingTest
  }
  class Cube3d
  style Cube3d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class CubicSkyboxDefinitions
  style CubicSkyboxDefinitions fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Delay
  style Delay fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ElectronCloudsProfile
  style ElectronCloudsProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class EmissionCloudsProfile
  style EmissionCloudsProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColorDepth
  style FBOColorDepth fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColorDepthStencil
  style FBOColorDepthStencil fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FireAndForgetLimitedWrappingProce55Viewer2d
  style FireAndForgetLimitedWrappingProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ForeverWrappingTiledFilms
  style ForeverWrappingTiledFilms fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FreetypeFont
  style FreetypeFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FreetypeGlyph
  style FreetypeGlyph fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GravitronEmitterf2d
  style GravitronEmitterf2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GridSplitter
  style GridSplitter fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateLighting
  style ImmediateLighting fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateModel
  style ImmediateModel fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Lathe
  style Lathe fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LatheGuide
  style LatheGuide fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LatheLayer
  style LatheLayer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LimitedProce55Viewer2d
  style LimitedProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Lithophane
  style Lithophane fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LoadingSequenceThread
  style LoadingSequenceThread fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MapPosition
  style MapPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MassiveTileMap2d
  style MassiveTileMap2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Matter
  style Matter fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Matters
  style Matters fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MultiCirclePlacer
  style MultiCirclePlacer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PLY
  style PLY fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PagedLithophane
  style PagedLithophane fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Parallax2di
  style Parallax2di fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ParallaxPresentation2d
  style ParallaxPresentation2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PolygonList
  style PolygonList fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class QuadGridVBO
  style QuadGridVBO fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class STLFile
  style STLFile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Scene
  style Scene fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScreenPosition
  style ScreenPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Shadow2DProfile
  style Shadow2DProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Smoked2d
  style Smoked2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Snowd2d
  style Snowd2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SolarSystem
  style SolarSystem fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SolarSystemStarfield
  style SolarSystemStarfield fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SpherePainter
  style SpherePainter fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SphereStrokes
  style SphereStrokes fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexFont
  style TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ThreadedLoadingSequence
  style ThreadedLoadingSequence fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TileSet2d
  style TileSet2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBONormalsPolysGroup
  style VBONormalsPolysGroup fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVNT
  style VBOStaticVNT fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVNTTanBi
  style VBOStaticVNTTanBi fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Vertices
  style Vertices fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class WaterAndGroundProfile
  style WaterAndGroundProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_LineGraph
  style fx_LineGraph fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_SectionalPercentages
  style fx_SectionalPercentages fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Shader2d
  style fx_Shader2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class mPolygon
  style mPolygon fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> LoadingSequenceThreadTester
  <<ListItem>> MicrosoftDemo
  <<Handle>> MicrosoftDemoHandle
  <<LinkedList>> MicrosoftDemoHandles
  <<LinkedList>> MicrosoftDemos
  Curve2dTest o-- Vertices
  DLTilemapTest *-- MassiveTileMap2d
  DLTilemapTest *-- TileSet2d
  FBOBoxCameraTest *-- ImmediateLighting
  FBOBoxCameraTest *-- LookAtPerspective
  FBOSwapperTest o-- FBOColor
  FWTFTest *-- ForeverWrappingTiledFilms
  FireAndForgetLimitedWrappingProce55Viewer2d <|-- GLFAFTester
  FreetypeTest o-- FreetypeFont
  FreetypeTest o-- FreetypeGlyph
  GLFBOColorDepthStencilTest *-- FBOColorDepthStencil
  GLFBOColorDepthStencilTest *-- LookAtPerspective
  GLFBOColorDepthStencilTest o-- PLY
  GLSL2ShaderTest o-- fx_Shader2d
  GLSimpleCubeTest *-- FBOColorDepth
  GLSkyboxTest *-- CubicSkyboxDefinitions
  GLWindow <|-- ATFontTest
  GLWindow <|-- BestRectTest
  GLWindow <|-- Blend8WayTest
  GLWindow <|-- Blur3D
  GLWindow <|-- BouncingBall
  GLWindow <|-- Curve2dTest
  GLWindow <|-- DJTest
  GLWindow <|-- DLTilemapTest
  GLWindow <|-- FBOBoxCameraTest
  GLWindow <|-- FBOSwapperTest
  GLWindow <|-- FWTFTest
  GLWindow <|-- FastGUITest
  GLWindow <|-- Fluid3dTest
  GLWindow <|-- FreetypeTest
  GLWindow <|-- GLFBOColorDepthStencilTest
  GLWindow <|-- GLSimpleCubeTest
  GLWindow <|-- GLSkyboxTest
  GLWindow <|-- GLWindowGLTest
  GLWindow <|-- GLWindowHeightmapTest
  GLWindow <|-- GLWindowTest2
  GLWindow <|-- GLWindowTest3
  GLWindow <|-- GravitronTest
  GLWindow <|-- GridSplitterTest
  GLWindow <|-- LatheTest
  GLWindow <|-- LithophaneTest
  GLWindow <|-- LithophaneTest2
  GLWindow <|-- ModernVBOTest
  GLWindow <|-- MultiCirclePlacerTest
  GLWindow <|-- MultiDepthFBOTest
  GLWindow <|-- MultiFBOStackTest
  GLWindow <|-- NewShaderTest
  GLWindow <|-- NormalAlphaMapTest
  GLWindow <|-- NormalMap3LightTest
  GLWindow <|-- NormalMapTest
  GLWindow <|-- NormalTest
  GLWindow <|-- PagedLithophaneTest
  GLWindow <|-- ParallaxTest
  GLWindow <|-- ParallaxTest2
  GLWindow <|-- PixelatedFBOTest
  GLWindow <|-- PointInTriangleTest
  GLWindow <|-- QuadGridVBOTest
  GLWindow <|-- QuarterCircleTest
  GLWindow <|-- RectPackTest
  GLWindow <|-- RotatedTextureTest
  GLWindow <|-- ScreenPositionTest
  GLWindow <|-- Shaded2dShadowTest
  GLWindow <|-- Shadow2DTest
  GLWindow <|-- SmokeTest
  GLWindow <|-- SnowTest
  GLWindow <|-- SpaceShaderTest
  GLWindow <|-- SparksTest
  GLWindow <|-- SpherePainterTest
  GLWindow <|-- SpiralTest
  GLWindow <|-- StarNestTest
  GLWindow <|-- StarfieldTestView
  GLWindow <|-- TexFontTest
  GLWindow <|-- TexturedFBOPLYTest
  GravitronTest *-- GravitronEmitterf2d
  GridSplitterTest *-- Delay
  GridSplitterTest *-- GridSplitter
  LatheTest *-- Cube3d
  LatheTest *-- ImmediateLighting
  LatheTest *-- Lathe
  LatheTest *-- LookAtPerspective
  LatheTest *-- PolygonList
  LatheTest *-- Vertices
  LatheTest *-- fx_LineGraph
  LatheTest *-- fx_SectionalPercentages
  LatheTest o-- LatheGuide
  LatheTest o-- LatheLayer
  LimitedProce55Viewer2d <|-- GLSL2ShaderTest
  LithophaneTest *-- ImmediateLighting
  LithophaneTest *-- Lithophane
  LithophaneTest *-- LookAtPerspective
  LithophaneTest2 *-- ImmediateLighting
  LithophaneTest2 *-- Lithophane
  LithophaneTest2 *-- LookAtPerspective
  LithophaneTest2 *-- STLFile
  LithophaneTest2 *-- VBONormalsPolysGroup
  LoadingSequenceThread <|-- LoadingSequenceThreadTester
  MicrosoftDemoHandle o-- MicrosoftDemo
  MicrosoftDemoHandles "1" *-- "many" MicrosoftDemoHandle : list
  MicrosoftDemos "1" *-- "many" MicrosoftDemo : list
  ModernVBOTest *-- ImmediateLighting
  ModernVBOTest *-- LookAtPerspective
  ModernVBOTest *-- VBOStaticVNT
  ModernVBOTest o-- PLY
  MultiCirclePlacerTest *-- MultiCirclePlacer
  MultiDepthFBOTest *-- FBOColorDepth
  MultiFBOStackTest *-- FBOColorDepth
  MultiFBOStackTest *-- FBOColorDepthStencil
  NormalAlphaMapTest *-- Cube3d
  NormalAlphaMapTest *-- ImmediateLighting
  NormalAlphaMapTest *-- ImmediateModel
  NormalAlphaMapTest *-- LookAtPerspective
  NormalAlphaMapTest *-- PolygonList
  NormalAlphaMapTest *-- VBOStaticVNTTanBi
  NormalAlphaMapTest o-- QuadGridVBO
  NormalMap3LightTest *-- Cube3d
  NormalMap3LightTest *-- ImmediateLighting
  NormalMap3LightTest *-- ImmediateModel
  NormalMap3LightTest *-- LookAtPerspective
  NormalMap3LightTest *-- PolygonList
  NormalMap3LightTest *-- VBOStaticVNTTanBi
  NormalMap3LightTest o-- QuadGridVBO
  NormalMapTest *-- Cube3d
  NormalMapTest *-- ImmediateLighting
  NormalMapTest *-- ImmediateModel
  NormalMapTest *-- LookAtPerspective
  NormalMapTest *-- PolygonList
  NormalMapTest *-- VBOStaticVNTTanBi
  NormalMapTest o-- QuadGridVBO
  NormalTest *-- LookAtPerspective
  NormalTest *-- mPolygon
  PagedLithophaneTest *-- Cube3d
  PagedLithophaneTest *-- ImmediateLighting
  PagedLithophaneTest *-- LookAtPerspective
  PagedLithophaneTest *-- PagedLithophane
  PagedLithophaneTest *-- PolygonList
  ParallaxTest *-- ParallaxPresentation2d
  ParallaxTest2 *-- Parallax2di
  PointInTriangleTest *-- ImmediateModel
  PointInTriangleTest *-- PolygonList
  PointInTriangleTest *-- STLFile
  PointInTriangleTest *-- mPolygon
  Presentation <|-- GLFontsTest
  Presentation <|-- GLWindowTotalWidgetTest
  Presentation <|-- ParallaxTestBackgroundLayer
  Presentation <|-- ParallaxTestLayer
  QuadGridVBOTest o-- QuadGridVBO
  QuarterCircleTest *-- ImmediateModel
  Scene <|-- SceneTest
  ScreenPositionTest *-- ScreenPosition
  Shadow2DTest *-- Shadow2DProfile
  SmokeTest *-- Smoked2d
  SnowTest *-- Snowd2d
  SpaceShaderTest *-- ElectronCloudsProfile
  SpaceShaderTest *-- EmissionCloudsProfile
  SpaceShaderTest *-- WaterAndGroundProfile
  SpherePainterTest *-- SpherePainter
  SpherePainterTest *-- SphereStrokes
  SpiralTest o-- Vertices
  StarNestTest o-- FBOColor
  StarfieldTestView o-- SolarSystem
  StarfieldTestView o-- SolarSystemStarfield
  TexFontTest o-- TexFont
  TexturedFBOPLYTest *-- ImmediateLighting
  TexturedFBOPLYTest *-- LookAtPerspective
  TexturedFBOPLYTest *-- MapPosition
  TexturedFBOPLYTest *-- Matters
  TexturedFBOPLYTest o-- Matter
  ThreadedLoadingSequence <|-- ThreadedLoadingTest
  ThreadedLoadingTest o-- LoadingSequenceThreadTester
```

## Examples and Tests (part 2 of 2)
12 classes from TileMapTest.h, TouchGestureDetectorTest.h, TouchTest.h, TraerParticleTest.h, WindowsKeyboardTest.h, WireframeTest.h, WorldShaderTest.h, ZigguratTest.h, ZonedProce55orsTest.h.

```mermaid
classDiagram
  direction LR
  namespace file_TileMapTest_h {
    class TileMapTest
    class TileMapTest2
    class TileMapTest3
    class TileMapTest4
  }
  class TouchGestureDetectorTest
  class TouchTest
  class TraerParticleTest
  class WindowsKeyboardTest
  class WireframeTest
  class WorldShaderTest
  class ZigguratTest
  class ZonedProce55orsTest
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MassiveTileMap2d
  style MassiveTileMap2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MassiveTileMapParallax2d
  style MassiveTileMapParallax2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PLY
  style PLY fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Particle
  style Particle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ParticleSystem
  style ParticleSystem fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TileMap2d
  style TileMap2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TileSet2d
  style TileSet2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TouchGestureDetector
  style TouchGestureDetector fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBO
  style VBO fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVw
  style VBOStaticVw fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class WorldShader
  style WorldShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ZSortedFAFZonedProce55Viewer2d
  style ZSortedFAFZonedProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  GLWindow <|-- TileMapTest
  GLWindow <|-- TileMapTest2
  GLWindow <|-- TileMapTest3
  GLWindow <|-- TileMapTest4
  GLWindow <|-- TouchGestureDetectorTest
  GLWindow <|-- TouchTest
  GLWindow <|-- TraerParticleTest
  GLWindow <|-- WindowsKeyboardTest
  GLWindow <|-- WireframeTest
  GLWindow <|-- WorldShaderTest
  GLWindow <|-- ZigguratTest
  TileMapTest *-- TileMap2d
  TileMapTest *-- TileSet2d
  TileMapTest2 *-- MassiveTileMap2d
  TileMapTest2 *-- TileSet2d
  TileMapTest3 *-- MassiveTileMapParallax2d
  TileMapTest3 *-- TileSet2d
  TileMapTest4 *-- MassiveTileMapParallax2d
  TileMapTest4 *-- TileSet2d
  TouchGestureDetectorTest *-- TouchGestureDetector
  TraerParticleTest *-- ParticleSystem
  TraerParticleTest o-- Particle
  WireframeTest *-- LookAtPerspective
  WireframeTest *-- VBOStaticVw
  WireframeTest o-- PLY
  WorldShaderTest o-- VBO
  WorldShaderTest o-- WorldShader
  ZSortedFAFZonedProce55Viewer2d <|-- ZonedProce55orsTest
```
