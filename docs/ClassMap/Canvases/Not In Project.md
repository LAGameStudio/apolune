---
title: Not In Project
color: '#e8604c'
tags: [class-map, canvas]
---

**Not In Project**: 347 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Not In Project|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## ACTC
`class ACTC`  
ACTC.h line 304 · Not In Project
- References `ACTCTableIterator`, `ACTCTableRoot`, `ACTCVertex`

## ACTCEdge
`struct ACTCEdge`  
ACTC.h line 277 · Not In Project
- References `ACTCTriangle`, `ACTCVertex`

## ACTCTableIterator
`struct ACTCTableIterator`  
ACTC.h line 208 · Not In Project
- References `ACTCTableLevel3`

## ACTCTableLevel2
`struct ACTCTableLevel2`  
ACTC.h line 89 · Not In Project
- References `ACTCTableLevel3`

## ACTCTableLevel3
`struct ACTCTableLevel3`  
ACTC.h line 82 · Not In Project

## ACTCTableRoot
`struct ACTCTableRoot`  
ACTC.h line 95 · Not In Project
- References `ACTCTableLevel2`

## ACTCTriangle
`struct ACTCTriangle`  
ACTC.h line 272 · Not In Project
- References `ACTCVertex`

## ACTCVertex
`struct ACTCVertex`  
ACTC.h line 286 · Not In Project
- References `ACTCEdge`

## AtlasTileEditor
`class AtlasTileEditor : GLWindow`  
AtlasTileEditor.h line 23 · Not In Project
- References [[Canvases/2D#Atlas]], `AtlasTile`, `AtlasTileset`, [[Canvases/Core and Platform#GLWindow]], `MapTile`, [[Canvases/2D#Rotated2dQuad]], `Thing`
- Uses `Cartesiand`

## AtlasLookupGrid
`class AtlasLookupGrid : Indexed`  
AtlasTileset.h line 21 · Not In Project

## AtlasTile
`class AtlasTile : ListItem`  
AtlasTileset.h line 130 · Not In Project
- Contains `AtlasLookupGrid`, [[Canvases/2D#Rotated2dQuads]], [[Canvases/2D#TwoDeeTriangles]]
- References `AtlasTileset`

## AtlasTileHandle
`class AtlasTileHandle : ListItem`  
AtlasTileset.h line 329 · Not In Project
- References `AtlasTile`

## AtlasTileHandles
`class AtlasTileHandles : LinkedList`  
AtlasTileset.h line 329 · Not In Project
- Holds a list of `AtlasTileHandle`

## AtlasTiles
`class AtlasTiles : LinkedList`  
AtlasTileset.h line 329 · Not In Project
- Holds a list of `AtlasTile`

## AtlasTileset
`class AtlasTileset : ListItem`  
AtlasTileset.h line 340 · Not In Project
- Contains `AtlasTiles`
- References [[Canvases/2D#Atlas]]
- Uses `Crayon`

## AtlasTilesetHandle
`class AtlasTilesetHandle : ListItem`  
AtlasTileset.h line 370 · Not In Project
- References `AtlasTileset`

## AtlasTilesetHandles
`class AtlasTilesetHandles : LinkedList`  
AtlasTileset.h line 370 · Not In Project
- Holds a list of `AtlasTilesetHandle`

## AtlasTilesets
`class AtlasTilesets : LinkedList`  
AtlasTileset.h line 370 · Not In Project
- Holds a list of `AtlasTileset`

## AttachmentPoint
`class AttachmentPoint : ListItem`  
AttachmentPoint.h line 33 · Not In Project
- Uses `Cartesiand`

## AttachmentPointHandle
`class AttachmentPointHandle : ListItem`  
AttachmentPoint.h line 92 · Not In Project
- References `AttachmentPoint`

## AttachmentPointHHandles
`class AttachmentPointHHandles : LinkedList`  
AttachmentPoint.h line 92 · Not In Project
- Holds a list of `AttachmentPointHandle`

## AttachmentPoints
`class AttachmentPoints : LinkedList`  
AttachmentPoint.h line 92 · Not In Project
- Holds a list of `AttachmentPoint`

## BlendExplorer
`class BlendExplorer : GLWindow`  
BlendExplorer.h line 19 · Not In Project
- References [[Canvases/OpenGL#FBOColorDepth]]
- Uses `Crayon`, `GLImage`

## Boid2d
`class Boid2d : ListItem`  
Boids2d.h line 38 · Not In Project
- Contains `BoidForces`
- References [[Canvases/2D#MapPosition]]
- Uses `Vertexd`

## BoidForces
`struct BoidForces`  
Boids2d.h line 23 · Not In Project
- Uses `Vertexd`

## Boids2d
`class Boids2d : LinkedList`  
Boids2d.h line 104 · Not In Project

## BrickShader
`class BrickShader : GLSLShader`  
BrickShader.h line 26 · Not In Project

## BasesOverlay
`class BasesOverlay : LimitedProce55Viewer2d`  
BuildBases.h line 626 · Not In Project
- References `BuiltBases`

## BuiltBase
`class BuiltBase : ListItem`  
BuildBases.h line 74 · Not In Project
- Contains [[Canvases/2D#MassiveTileMapParallax2d]]
- References [[Canvases/2D#MassiveTileMapParallaxLayer2d]], [[Canvases/2D#TileSet2d]]
- Uses `Cartesian`, `Cartesiand`, `Vertexd`

## BuiltBaseHandle
`class BuiltBaseHandle : ListItem`  
BuildBases.h line 201 · Not In Project
- References `BuiltBase`

## BuiltBaseHandles
`class BuiltBaseHandles : LinkedList`  
BuildBases.h line 201 · Not In Project
- Holds a list of `BuiltBaseHandle`

## BuiltBases
`class BuiltBases : LinkedList`  
BuildBases.h line 201 · Not In Project
- Holds a list of `BuiltBase`
- Contains `BuiltBasesLightManager2d`, [[Canvases/2D#TileSet2d]]
- Uses `Cartesian`, `Cartesiand`

## BuiltBasesLightManager2d
`class BuiltBasesLightManager2d : LightManager2d`  
BuildBases.h line 61 · Not In Project
- Uses `GLImage`

## BuiltBasesTest
`class BuiltBasesTest : Engine`  
BuildBases.h line 557 · Not In Project
- Contains `BuiltBases`, [[Canvases/2D#MapPosition]]

## EnterBaseButton
`class EnterBaseButton : fx_UglyButton`  
BuildBases.h line 592 · Not In Project
- References [[Canvases/Application and Game#Planet]], [[Canvases/Application and Game#SolarSystem]]

## SpaceBuildMenu
`class SpaceBuildMenu : LimitedProce55Viewer2d`  
BuildBases.h line 372 · Not In Project
- References `StrutRGBPal`, `StrutSelector`
- Uses `Crayon`, `GLImage`

## SpaceBuiltBasesOverlay
`class SpaceBuiltBasesOverlay : LimitedProce55Viewer2d`  
BuildBases.h line 411 · Not In Project
- References `BuiltBases`
- Uses `Cartesian`, `GLImage`

## StrutRGBPal
`class StrutRGBPal : fx_CoolRGBPal3f`  
BuildBases.h line 363 · Not In Project
- References `StrutSelector`

## StrutSelector
`class StrutSelector : fx_IconSelect`  
BuildBases.h line 348 · Not In Project

## CatalogCategories
`class CatalogCategories : LinkedList`  
Catalog.h line 515 · Not In Project
- Holds a list of `CatalogCategory`
- References [[Canvases/Core and Platform#GLWindow]]

## CatalogCategory
`class CatalogCategory : ListItem`  
Catalog.h line 418 · Not In Project
- Contains [[Canvases/Proce55 Processes#Proce55ors]], [[Canvases/2D#ScreenPosition]]
- References `CatalogIcon`, [[Canvases/Core and Platform#GLWindow]], [[Canvases/Proce55 Processes#Proce55or]]

## CatalogCategoryHandle
`class CatalogCategoryHandle : ListItem`  
Catalog.h line 616 · Not In Project
- References `CatalogCategory`

## CatalogCategoryHandles
`class CatalogCategoryHandles : LinkedList`  
Catalog.h line 616 · Not In Project
- Holds a list of `CatalogCategoryHandle`

## CatalogCategoryTitles
`class CatalogCategoryTitles : LinkedList`  
Catalog.h line 618 · Not In Project
- References [[Canvases/Core and Platform#GLWindow]]

## CatalogGridSettings
`struct CatalogGridSettings`  
Catalog.h line 39 · Not In Project
- References [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Crayon`, `Tween`

## CatalogIcon
`class CatalogIcon : Proce55or`  
Catalog.h line 303 · Not In Project
- References `PersonalizeButton`
- Uses `Cartesian`, `Crayon`, `GLImage`, `Tween`

## CatalogView
`class CatalogView : GLWindow`  
Catalog.h line 629 · Not In Project
- Contains `CatalogCategoryHandles`
- References `CatalogCategories`, `NavArrows`

## NavArrows
`class NavArrows`  
Catalog.h line 186 · Not In Project
- Contains [[Canvases/Proce55 Processes#Proce55ors]]
- References [[Canvases/Core and Platform#GLWindow]], `NavButton`

## NavButton
`class NavButton : Proce55or`  
Catalog.h line 124 · Not In Project
- Contains [[Canvases/Data and Color#t]]
- Uses `Cartesian`, `Crayon`, `GLImage`, `Tween`

## PersonalizeButton
`class PersonalizeButton : Proce55or`  
Catalog.h line 246 · Not In Project
- Uses `Cartesian`, `Crayon`, `GLImage`

## CelestialFragment
`class CelestialFragment : ListItem`  
CelestialInstance.h line 31 · Not In Project
- References `PlanetProfile`
- Uses `Cartesiand`, `Crayon`

## CelestialFragmentHandle
`class CelestialFragmentHandle : ListItem`  
CelestialInstance.h line 49 · Not In Project
- References `CelestialFragment`

## CelestialFragmentHandles
`class CelestialFragmentHandles : LinkedList`  
CelestialInstance.h line 49 · Not In Project
- Holds a list of `CelestialFragmentHandle`

## CelestialFragments
`class CelestialFragments : LinkedList`  
CelestialInstance.h line 49 · Not In Project
- Holds a list of `CelestialFragment`

## CelestialInstanceHandle
`class CelestialInstanceHandle : ListItem`  
CelestialInstance.h line 169 · Not In Project

## CelestialInstanceHandles
`class CelestialInstanceHandles : LinkedList`  
CelestialInstance.h line 169 · Not In Project
- Holds a list of `CelestialInstanceHandle`

## CelestialInstances
`class CelestialInstances : LinkedList`  
CelestialInstance.h line 169 · Not In Project

## ClassicPlanetSurface
`class ClassicPlanetSurface : ListItem`  
ClassicPlanetSurface.h line 34 · Not In Project
- Contains [[Canvases/Proce55 Processes#FireAndForgetLimitedWrappingProce55Viewer2d]], `LandfallEnvironment`, `LithoRegions`, `RegionMapMaker`, `Sunlamps`
- References `ClassicPlanetSurfaceProfile`, [[Canvases/OpenGL#FBOColor]]
- Uses `Cartesian`, `Cartesiand`, `Crayon`, `GLImage`

## ClassicPlanetSurfaceProfile
`class ClassicPlanetSurfaceProfile : ListItem`  
ClassicPlanetSurfacer.h line 20 · Not In Project
- Contains `Sunlamps`
- Uses `Crayon`, `GLImage`, `Tween`

## ClassicPlanetSurfaceProfileHandle
`class ClassicPlanetSurfaceProfileHandle : ListItem`  
ClassicPlanetSurfacer.h line 320 · Not In Project
- References `ClassicPlanetSurfaceProfile`

## ClassicPlanetSurfaceProfileHandles
`class ClassicPlanetSurfaceProfileHandles : LinkedList`  
ClassicPlanetSurfacer.h line 320 · Not In Project
- Holds a list of `ClassicPlanetSurfaceProfileHandle`

## ClassicPlanetSurfaceProfiles
`class ClassicPlanetSurfaceProfiles : LinkedList`  
ClassicPlanetSurfacer.h line 320 · Not In Project
- Holds a list of `ClassicPlanetSurfaceProfile`

## CLog
`class CLog`  
CLog.h line 56 · Not In Project

## CColor
`class CColor`  
CMatrix.h line 709 · Not In Project

## CMatrix3
`class CMatrix3`  
CMatrix.h line 273 · Not In Project

## CMatrix4
`class CMatrix4`  
CMatrix.h line 459 · Not In Project

## CQuaternion
`class CQuaternion`  
CMatrix.h line 160 · Not In Project

## CSRTTransform
`class CSRTTransform`  
CMatrix.h line 620 · Not In Project
- Contains `CQuaternion`

## TVector
`class TVector`  
CMatrix.h line 44 · Not In Project · template

## CMixedHeightMapFactory
`class CMixedHeightMapFactory : CSimpleHeightMapFactory`  
CMixedHeightMapFactory.h line 34 · Not In Project
- Contains [[Canvases/Data and Color#TReference]]

## CFractal
`class CFractal : CNoise`  
CNoise.h line 257 · Not In Project

## CNoise
`class CNoise`  
CNoise.h line 198 · Not In Project
- 1 derived class

## CRandom
`class CRandom`  
CNoise.h line 48 · Not In Project

## CRandomLCG
`class CRandomLCG`  
CNoise.h line 74 · Not In Project

## CRandomR250
`class CRandomR250`  
CNoise.h line 110 · Not In Project

## CSeededNoise
`class CSeededNoise`  
CNoise.h line 229 · Not In Project

## CObjectBase
`class CObjectBase : CAutoRefCounter`  
CObject.h line 218 · Not In Project
- Contains `CObjectType`, [[Canvases/Data and Color#TReference]]

## CObjectType
`class CObjectType : CManualRefCounter`  
CObject.h line 52 · Not In Project
- Contains [[Canvases/Data and Color#TReference]]
- 1 derived class

## TObjectType
`class TObjectType : CObjectType, TAutoSingleton`  
CObject.h line 192 · Not In Project · template

## Commodities
`class Commodities : LinkedList`  
Commodity.h line 83 · Not In Project
- Holds a list of `Commodity`

## Commodity
`class Commodity : ListItem`  
Commodity.h line 34 · Not In Project
- Uses `Crayon`, `GLImage`

## CommodityHandle
`class CommodityHandle : ListItem`  
Commodity.h line 83 · Not In Project
- References `Commodity`

## CommodityHandles
`class CommodityHandles : LinkedList`  
Commodity.h line 83 · Not In Project
- Holds a list of `CommodityHandle`

## CommodityRatio
`class CommodityRatio : ListItem`  
Commodity.h line 93 · Not In Project
- References `Commodity`

## CommodityRatioHandle
`class CommodityRatioHandle : ListItem`  
Commodity.h line 107 · Not In Project
- References `CommodityRatio`

## CommodityRatioHandles
`class CommodityRatioHandles : LinkedList`  
Commodity.h line 107 · Not In Project
- Holds a list of `CommodityRatioHandle`

## CommodityRatios
`class CommodityRatios : LinkedList`  
Commodity.h line 107 · Not In Project
- Holds a list of `CommodityRatio`

## DLLImplementation
`class DLLImplementation : Interface`  
corona.h line 140 · Not In Project · template

## DLLInterface
`class DLLInterface`  
corona.h line 112 · Not In Project
- 2 derived classes

## File
`class File : DLLInterface`  
corona.h line 228 · Not In Project

## FileFormatDesc
`class FileFormatDesc`  
corona.h line 284 · Not In Project

## Image
`class Image : DLLInterface`  
corona.h line 170 · Not In Project

## Guard
`class Guard`  
coronaDebug.h line 33 · Not In Project

## Log
`class Log`  
coronaDebug.h line 17 · Not In Project

## CTexture
`class CTexture`  
CTexture.h line 47 · Not In Project
- 1 derived class

## CTextureArray
`class CTextureArray : CTexture`  
CTexture.h line 89 · Not In Project

## CTimerTask
`class CTimerTask : CKernelTask, TSingleton`  
CTimerTask.h line 39 · Not In Project

## DeathPanel
`class DeathPanel : GLWindow`  
DeathPanel.h line 23 · Not In Project
- Contains [[Canvases/Proce55 Processes#fx_Teletype]], [[Canvases/Proce55 Processes#Presentation]]
- References [[Canvases/OpenGL#FBOColor]]
- Uses `Cartesian`

## DI_Interface
`class DI_Interface`  
DI_Interface.h line 216 · Not In Project
- References [[Canvases/Interface and GUI#Display]]
- Uses `Crayon`

## KEY
`class KEY : ListItem`  
DI_Interface.h line 196 · Not In Project

## KeyList
`class KeyList : LinkedList`  
DI_Interface.h line 207 · Not In Project

## Driftwood
`class Driftwood : FAFProce55or`  
Driftwood.h line 27 · Not In Project
- Contains [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#LookAtPerspective]], [[Canvases/3D#Matters]]
- References [[Canvases/Data and Color#Variable]]
- Uses `Cartesiand`, `Vertexd`

## DriftwoodTest
`class DriftwoodTest : FireAndForgetLimitedWrappingProce55Viewer2d`  
Driftwood.h line 326 · Not In Project

## CDTLine
`class CDTLine`  
DTLine.h line 34 · Not In Project
- Contains `CDTPoint`

## CDTPoint
`class CDTPoint`  
DTPoint.h line 33 · Not In Project

## EmissionPoint
`class EmissionPoint : ListItem`  
EmissionPoint.h line 50 · Not In Project
- Contains [[Canvases/Application and Game#Mulligan]]
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Cartesiand`, `Crayon`

## EmissionPointHandle
`class EmissionPointHandle : ListItem`  
EmissionPoint.h line 128 · Not In Project
- References `EmissionPoint`

## EmissionPointHandles
`class EmissionPointHandles : LinkedList`  
EmissionPoint.h line 128 · Not In Project
- Holds a list of `EmissionPointHandle`

## EmissionPoints
`class EmissionPoints : LinkedList`  
EmissionPoint.h line 128 · Not In Project
- Holds a list of `EmissionPoint`

## fx_Jet
`class fx_Jet`  
fx_Jet.h line 16 · Not In Project

## fx_Model2d
`class fx_Model2d : Proce55or`  
fx_Model2d.h line 48 · Not In Project
- Uses `Crayon`

## fx_Snake
`class fx_Snake : Proce55or`  
fx_Snake.h line 34 · Not In Project

## GameDereference
`class GameDereference`  
GameDereference.h line 68 · Not In Project
- Contains `CommodityHandles`, `MunitionHandles`, `PlanetProfileHandles`, `ThingHandles`
- References `Commodity`, `Munition`, `PlanetProfile`, `Thing`
- Uses `GLImage`

## GameNotification
`class GameNotification : ListItem`  
GameNotifier.h line 36 · Not In Project
- Contains [[Canvases/Application and Game#fx_MoneyCounter]]
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`

## GameNotificationHandle
`class GameNotificationHandle : ListItem`  
GameNotifier.h line 106 · Not In Project
- References `GameNotification`

## GameNotificationHandles
`class GameNotificationHandles : LinkedList`  
GameNotifier.h line 106 · Not In Project
- Holds a list of `GameNotificationHandle`

## GameNotifications
`class GameNotifications : LinkedList`  
GameNotifier.h line 106 · Not In Project
- Holds a list of `GameNotification`

## GameNotifier
`class GameNotifier`  
GameNotifier.h line 109 · Not In Project
- Contains `GameNotification`, `GameNotifications`

## GameObject
`class GameObject : Proce55or`  
GameObject.h line 72 · Not In Project
- Contains [[Canvases/Physics#Box]], [[Canvases/Application and Game#CollisionProfile]], [[Canvases/OpenGL#GLTransform]], `ItemContentTree`, `ScriptSections`, `Skills`, `Stats`
- 1 derived class

## GameObjectHandle
`class GameObjectHandle : ListItem`  
GameObject.h line 164 · Not In Project
- References `GameObject`

## GameObjectHandles
`class GameObjectHandles : LinkedList`  
GameObject.h line 164 · Not In Project
- Holds a list of `GameObjectHandle`

## GameObjects
`class GameObjects : LinkedList`  
GameObject.h line 164 · Not In Project
- Holds a list of `GameObject`

## SpritePivot
`struct SpritePivot`  
GameObject.h line 38 · Not In Project

## GameWorldDatabase
`class GameWorldDatabase`  
GameWorldQuery.h line 100 · Not In Project
- Contains [[Canvases/Proce55 Processes#FarWorldStorageHandles]], [[Canvases/Proce55 Processes#Proce55ors]]

## GameWorldQuery
`class GameWorldQuery`  
GameWorldQuery.h line 67 · Not In Project

## ColorMapObject
`struct ColorMapObject`  
gif_lib.h line 53 · Not In Project
- References `GifColorType`

## GifColorType
`struct GifColorType`  
gif_lib.h line 49 · Not In Project

## GifFileType
`struct GifFileType`  
gif_lib.h line 67 · Not In Project
- Contains `GifImageDesc`
- References `ColorMapObject`, `SavedImage`

## GifImageDesc
`struct GifImageDesc`  
gif_lib.h line 61 · Not In Project
- References `ColorMapObject`

## SavedImage
`struct SavedImage`  
gif_lib.h line 251 · Not In Project
- Contains `GifImageDesc`

## GifFilePrivateType
`struct GifFilePrivateType`  
gif_lib_private.h line 24 · Not In Project

## GLWindowTemplate
`class GLWindowTemplate : GLWindow`  
GLWindowTemplate.h line 18 · Not In Project

## HQ2xShader
`class HQ2xShader : GLSLShader`  
HQ2xShader.h line 21 · Not In Project

## CollageCanvas
`class CollageCanvas : Proce55or`  
ImageCollage.h line 371 · Not In Project
- Contains `CollageCanvasImagePlacements`, `CollageCanvasTextGlyphs`, `ImageProcessingStack`
- References `CollageCanvasImagePlacement`, `CollagePalette`, [[Canvases/OpenGL#FBOColorDepth]]
- Uses `Cartesiand`, `GLImage`, `Vertexd`

## CollageCanvasImagePlacement
`class CollageCanvasImagePlacement : ListItem`  
ImageCollage.h line 107 · Not In Project
- Contains [[Canvases/3D#ImmediateModel]]
- References `CollagePaletteItem`, [[Canvases/3D#mPolygon]]
- Uses `Cartesiand`, `Vertexd`

## CollageCanvasImagePlacements
`class CollageCanvasImagePlacements : LinkedList`  
ImageCollage.h line 228 · Not In Project
- Holds a list of `CollageCanvasImagePlacement`

## CollageCanvasTextGlyph
`class CollageCanvasTextGlyph : ListItem`  
ImageCollage.h line 245 · Not In Project
- Contains [[Canvases/OpenGL#GLTransform]], [[Canvases/3D#ImmediateModel]], [[Canvases/OpenGL#VBOStaticVNT]]
- Uses `GLImage`, `Vertex`

## CollageCanvasTextGlyphs
`class CollageCanvasTextGlyphs : LinkedList`  
ImageCollage.h line 286 · Not In Project
- Contains [[Canvases/3D#ImmediateModel]]
- References [[Canvases/3D#mPolygon]]
- Uses `Cartesiand`, `Vertexd`

## CollagePalette
`class CollagePalette : Proce55or`  
ImageCollage.h line 629 · Not In Project
- Contains `CollagePaletteItems`
- References `CollageCanvas`, `CollagePaletteItem`
- Uses `Vertexd`

## CollagePaletteItem
`class CollagePaletteItem : ListItem`  
ImageCollage.h line 30 · Not In Project
- Contains [[Canvases/2D#ScreenPosition]]
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`

## CollagePaletteItems
`class CollagePaletteItems : LinkedList`  
ImageCollage.h line 81 · Not In Project
- Holds a list of `CollagePaletteItem`

## ImageCollageTest
`class ImageCollageTest : GLWindow`  
ImageCollage.h line 701 · Not In Project
- Contains `CollageCanvas`, `CollagePalette`, [[Canvases/OpenGL#VBOStaticVNT]]
- Uses `GLImage`

## ImageProcessingStack
`class ImageProcessingStack : LinkedList`  
ImageProcessingStack.h line 129 · Not In Project
- Holds a list of `ImageProcessLayer`
- References [[Canvases/2D#CPUImage]]
- Uses `Cartesian`, `Vertexd`

## ImageProcessLayer
`class ImageProcessLayer : ListItem`  
ImageProcessingStack.h line 37 · Not In Project
- Contains [[Canvases/OpenGL#GLTransform]]
- Uses `GLImage`, `Vertexd`

## ImageSlide
`class ImageSlide : ListItem`  
ImageSlideShow.h line 26 · Not In Project
- Contains [[Canvases/Core and Platform#Delay]]
- Uses `Crayon`, `GLImage`

## ImageSlides
`class ImageSlides : LinkedList`  
ImageSlideShow.h line 238 · Not In Project
- Holds a list of `ImageSlide`

## ImageSlideShow
`class ImageSlideShow : Proce55or`  
ImageSlideShow.h line 346 · Not In Project
- Contains [[Canvases/Core and Platform#Delay]], `ImageSlides`
- References `ImageSlide`
- Uses `Crayon`, `GLImage`, `Tween`

## Integrator
`class Integrator`  
Integrator.h line 17 · Not In Project
- 3 derived classes

## ItemContentNode
`class ItemContentNode : ListItem`  
ItemContentTree.h line 48 · Not In Project

## ItemContentNodeHandle
`class ItemContentNodeHandle : ListItem`  
ItemContentTree.h line 103 · Not In Project
- References `ItemContentNode`

## ItemContentNodeHandles
`class ItemContentNodeHandles : LinkedList`  
ItemContentTree.h line 103 · Not In Project
- Holds a list of `ItemContentNodeHandle`

## ItemContentTree
`class ItemContentTree : LinkedList`  
ItemContentTree.h line 103 · Not In Project
- Holds a list of `ItemContentNode`

## ItemContentTreeHandle
`class ItemContentTreeHandle : ListItem`  
ItemContentTree.h line 132 · Not In Project
- References `ItemContentTree`

## ItemContentTreeHandles
`class ItemContentTreeHandles : LinkedList`  
ItemContentTree.h line 132 · Not In Project
- Holds a list of `ItemContentTreeHandle`

## LandfallEnvironment
`class LandfallEnvironment`  
LandfallEnvironment.h line 24 · Not In Project
- Contains [[Canvases/Data and Color#ColorGear]], [[Canvases/OpenGL#ForeverWrappingTiledFilms]], `Magnetosphere`
- References `ClassicPlanetSurfaceProfile`, [[Canvases/OpenGL#ForeverWrappingTiledFilm]]
- Uses `Blends`, `Crayon`, `Tween`

## LithoRegion
`class LithoRegion : ListItem`  
Lithosphere.h line 31 · Not In Project
- Contains [[Canvases/OpenGL#ForeverWrappingQuadLayers]]
- References `ClassicPlanetSurfaceProfile`, [[Canvases/OpenGL#FBOColor]]

## LithoRegions
`class LithoRegions : LinkedList`  
Lithosphere.h line 178 · Not In Project
- Holds a list of `LithoRegion`
- References `ClassicPlanetSurfaceProfile`

## LoadGamePanel
`class LoadGamePanel : MoveableWindowManager`  
LoadGamePanel.h line 22 · Not In Project
- Contains [[Canvases/Core and Platform#Delay]], [[Canvases/Proce55 Processes#fx_Teletype]]
- References [[Canvases/Application and Game#GameOptionsEditor]], [[Canvases/Core and Platform#GLWindow]], [[Canvases/Application and Game#Player]]

## LocationEnviron
`class LocationEnviron : ListItem`  
LocationEnviron.h line 43 · Not In Project
- Contains [[Canvases/Shaders#ClassicPlanetProfile]], [[Canvases/Shaders#ElectronCloudsProfile]], [[Canvases/Shaders#EmissionCloudsProfile]], [[Canvases/Shaders#WaterAndGroundProfile]]
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`

## LocationEnvironHandle
`class LocationEnvironHandle : ListItem`  
LocationEnviron.h line 339 · Not In Project
- References `LocationEnviron`

## LocationEnvironHandles
`class LocationEnvironHandles : LinkedList`  
LocationEnviron.h line 339 · Not In Project
- Holds a list of `LocationEnvironHandle`

## LocationEnvirons
`class LocationEnvirons : LinkedList`  
LocationEnviron.h line 339 · Not In Project
- Holds a list of `LocationEnviron`

## CharacterList
`class CharacterList : fx_List`  
Login.h line 452 · Not In Project
- Uses `Crayon`

## CharacterSelect
`class CharacterSelect : Proce55Viewer2d`  
Login.h line 484 · Not In Project
- References `CharacterList`, `NewCharacter`, `NewCharacterButton`
- Uses `Cartesian`, `Crayon`, `GLImage`

## DeferredHUDLoader
`class DeferredHUDLoader : LoadingSequence`  
Login.h line 43 · Not In Project
- References [[Canvases/Application and Game#SolarSystem]]
- Uses `GLImage`

## HomeworldSelect
`class HomeworldSelect : fx_IconSelect`  
Login.h line 318 · Not In Project

## NewCharacter
`class NewCharacter : Proce55Viewer2d`  
Login.h line 372 · Not In Project
- References `HomeworldSelect`, `NewCharacterNameBox`, `NewCharacterSubmitButton`, `RadioTypeSelect`

## NewCharacterButton
`class NewCharacterButton : fx_UglyButton`  
Login.h line 445 · Not In Project

## NewCharacterNameBox
`class NewCharacterNameBox : fx_UglyTextBox`  
Login.h line 358 · Not In Project

## NewCharacterSubmitButton
`class NewCharacterSubmitButton : fx_UglyButton`  
Login.h line 341 · Not In Project

## NewPlayerProfile
`class NewPlayerProfile : Proce55Viewer2d`  
Login.h line 155 · Not In Project
- References `NewPlayerProfileDoneButton`, `NewPlayerProfilePassword`, `NewPlayerProfileUsername`

## NewPlayerProfileButton
`class NewPlayerProfileButton : fx_UglyButton`  
Login.h line 224 · Not In Project
- References `NewPlayerProfile`

## NewPlayerProfileDoneButton
`class NewPlayerProfileDoneButton : fx_UglyButton`  
Login.h line 146 · Not In Project
- References `NewPlayerProfile`, `NewPlayerProfilePassword`, `NewPlayerProfileUsername`

## NewPlayerProfilePassword
`class NewPlayerProfilePassword : fx_UglyTextBox`  
Login.h line 125 · Not In Project
- References [[Canvases/Proce55 Processes#fx_UglyButton]]

## NewPlayerProfileUsername
`class NewPlayerProfileUsername : fx_UglyTextBox`  
Login.h line 104 · Not In Project
- References [[Canvases/Proce55 Processes#fx_UglyTextBox]]

## OldPlayerProfile
`class OldPlayerProfile : Proce55Viewer2d`  
Login.h line 206 · Not In Project
- References `OldPlayerProfilePassword`

## OldPlayerProfileDoneButton
`class OldPlayerProfileDoneButton : fx_UglyButton`  
Login.h line 198 · Not In Project
- References `OldPlayerProfile`, `OldPlayerProfilePassword`

## OldPlayerProfilePassword
`class OldPlayerProfilePassword : fx_UglyTextBox`  
Login.h line 179 · Not In Project
- References [[Canvases/Proce55 Processes#fx_UglyButton]]

## PlayerProfileList
`class PlayerProfileList : fx_List`  
Login.h line 68 · Not In Project
- Uses `Crayon`

## PlayerProfileSelect
`class PlayerProfileSelect : Proce55Viewer2d`  
Login.h line 261 · Not In Project
- References `NewPlayerProfile`
- Uses `Cartesian`, `Crayon`, `GLImage`

## RadioTypeSelect
`class RadioTypeSelect : fx_IconSelect`  
Login.h line 288 · Not In Project

## Map
`class Map : ListItem`  
Map.h line 22 · Not In Project
- Uses `Cartesian`

## MapHandles
`class MapHandles : LinkedList`  
Map.h line 52 · Not In Project

## ZonedMaps
`class ZonedMaps : ListItem`  
Map.h line 79 · Not In Project · template
- Contains [[Canvases/Core and Platform#matrix2d]]
- Uses `Cartesian`, `Cartesiand`

## MapTile
`class MapTile : ListItem`  
MapTile.h line 30 · Not In Project
- Contains [[Canvases/3D#Cartesians]]
- References `AtlasTile`, `AtlasTileset`
- Uses `Crayon`, `GLImage`

## MapTileHandle
`class MapTileHandle : ListItem`  
MapTile.h line 87 · Not In Project
- References `MapTile`

## MapTileHandles
`class MapTileHandles : LinkedList`  
MapTile.h line 87 · Not In Project
- Holds a list of `MapTileHandle`

## MapTiles
`class MapTiles : LinkedList`  
MapTile.h line 87 · Not In Project
- Holds a list of `MapTile`

## MapTileset
`class MapTileset : ListItem`  
MapTile.h line 93 · Not In Project
- Contains `MapTiles`

## MapTilesetHandle
`class MapTilesetHandle : ListItem`  
MapTile.h line 108 · Not In Project
- References `MapTileset`

## MapTilesetHandles
`class MapTilesetHandles : LinkedList`  
MapTile.h line 108 · Not In Project
- Holds a list of `MapTilesetHandle`

## MapTilesets
`class MapTilesets : LinkedList`  
MapTile.h line 108 · Not In Project
- Holds a list of `MapTileset`

## MaterialBrowser
`class MaterialBrowser : GLWindow`  
MaterialBrowser.h line 24 · Not In Project
- References [[Canvases/3D#Substance]]
- Uses `Crayon`, `Indexed`

## ArticulatingJointToggle
`class ArticulatingJointToggle : fx_CoolToggle`  
Model2d.h line 263 · Not In Project

## HorizJointToggle
`class HorizJointToggle : fx_CoolToggle`  
Model2d.h line 224 · Not In Project

## LightTypeSelect
`class LightTypeSelect : fx_CoolToggle`  
Model2d.h line 147 · Not In Project

## Model2d
`class Model2d : GLWindow`  
Model2d.h line 302 · Not In Project
- Contains [[Canvases/3D#LookAtPerspective]]
- References [[Canvases/3D#Matter]], [[Canvases/3D#Matters]], `TechTypeSelect`
- Uses `Cartesian`, `Crayon`, `GLImage`

## TechColorChanger
`class TechColorChanger : fx_CoolRGBAPal4f`  
Model2d.h line 43 · Not In Project

## TechTypeSelect
`class TechTypeSelect : fx_IconSelect`  
Model2d.h line 47 · Not In Project

## VerticalJointToggle
`class VerticalJointToggle : fx_CoolToggle`  
Model2d.h line 186 · Not In Project

## MultiVehicleRenderTest
`class MultiVehicleRenderTest : LimitedProce55Viewer2d`  
MultiVehicleRenderTest.h line 24 · Not In Project
- Uses `Vertexd`

## Munition
`class Munition : ListItem`  
Munition.h line 47 · Not In Project
- Contains [[Canvases/Shaders#LayerCombinerProfile]], [[Canvases/Application and Game#Mulligan]], [[Canvases/Application and Game#SoundEffect]], [[Canvases/Shaders#TweenBeamProfile]]
- Uses `GLImage`

## MunitionHandle
`class MunitionHandle : ListItem`  
Munition.h line 172 · Not In Project
- References `Munition`

## MunitionHandles
`class MunitionHandles : LinkedList`  
Munition.h line 172 · Not In Project
- Holds a list of `MunitionHandle`

## Munitions
`class Munitions : LinkedList`  
Munition.h line 172 · Not In Project
- Holds a list of `Munition`

## Projectile
`class Projectile : GameObject`  
Munition.h line 187 · Not In Project
- References `GameObject`, `Munition`

## ProjectileHandle
`class ProjectileHandle : ListItem`  
Munition.h line 200 · Not In Project
- References `Projectile`

## ProjectileHandles
`class ProjectileHandles : LinkedList`  
Munition.h line 200 · Not In Project
- Holds a list of `ProjectileHandle`

## Projectiles
`class Projectiles : LinkedList`  
Munition.h line 200 · Not In Project
- Holds a list of `Projectile`

## NaturalEvent
`class NaturalEvent : ListItem`  
Nature.h line 53 · Not In Project
- Contains `ParticleBindings`, [[Canvases/Lighting and Particles#ParticleSystem]]
- 2 derived classes

## Nature
`class Nature : LinkedList`  
Nature.h line 69 · Not In Project

## NE_Outerspace
`class NE_Outerspace : NaturalEvent`  
Nature.h line 88 · Not In Project

## NE_Planet
`class NE_Planet : NaturalEvent`  
Nature.h line 80 · Not In Project

## ParticleBinding
`class ParticleBinding : ListItem`  
Nature.h line 27 · Not In Project
- References [[Canvases/Lighting and Particles#Particle]]

## ParticleBindings
`class ParticleBindings : LinkedList`  
Nature.h line 33 · Not In Project

## NewVBO
`class NewVBO`  
NewVBO.h line 34 · Not In Project

## NormalMapTest2
`class NormalMapTest2 : GLWindow`  
NormalMapTest2.h line 24 · Not In Project
- Contains [[Canvases/3D#ImmediateModel]], [[Canvases/OpenGL#VBOStaticVNT]]
- Uses `GLImage`

## NormalMapTest3
`class NormalMapTest3 : GLWindow`  
NormalMapTest3.h line 29 · Not In Project
- Contains [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#ImmediateModel]], [[Canvases/3D#LookAtPerspective]], [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- References [[Canvases/2D#QuadGridVBO]]
- Uses `GLImage`

## NormalMapTest4
`class NormalMapTest4 : GLWindow`  
NormalMapTest4.h line 29 · Not In Project
- Contains [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#ImmediateModel]], [[Canvases/3D#LookAtPerspective]], [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- References [[Canvases/2D#QuadGridVBO]]
- Uses `GLImage`

## Notifier
`class Notifier : GLWindow`  
Notifier.h line 58 · Not In Project
- Contains `NotifierMessages`
- Uses `Blends`, `Cartesian`, `Crayon`
- 1 derived class

## NotifierMessage
`class NotifierMessage : ListItem`  
Notifier.h line 22 · Not In Project
- Contains [[Canvases/2D#CompositeImage]]
- Uses `Crayon`, `Vertexd`

## NotifierMessages
`class NotifierMessages : LinkedList`  
Notifier.h line 52 · Not In Project
- Holds a list of `NotifierMessage`

## StackedNotifier
`class StackedNotifier : Notifier`  
Notifier.h line 104 · Not In Project

## Overtalk
`class Overtalk : ListItem`  
Overtalk.h line 77 · Not In Project
- Contains `OvertalkBeats`

## OvertalkBeat
`class OvertalkBeat : ListItem`  
Overtalk.h line 33 · Not In Project
- Contains [[Canvases/Application and Game#SoundEffect]]
- References [[Canvases/2D#Film]]
- Uses `GLImage`

## OvertalkBeatHandle
`class OvertalkBeatHandle : ListItem`  
Overtalk.h line 73 · Not In Project
- References `OvertalkBeat`

## OvertalkBeatHandles
`class OvertalkBeatHandles : LinkedList`  
Overtalk.h line 73 · Not In Project
- Holds a list of `OvertalkBeatHandle`

## OvertalkBeats
`class OvertalkBeats : LinkedList`  
Overtalk.h line 73 · Not In Project
- Holds a list of `OvertalkBeat`

## OvertalkHandle
`class OvertalkHandle : ListItem`  
Overtalk.h line 89 · Not In Project
- References `Overtalk`

## OvertalkHandles
`class OvertalkHandles : LinkedList`  
Overtalk.h line 89 · Not In Project
- Holds a list of `OvertalkHandle`

## Overtalks
`class Overtalks : LinkedList`  
Overtalk.h line 89 · Not In Project
- Holds a list of `Overtalk`

## Overtalker
`class Overtalker : ListItem`  
Overtalker.h line 35 · Not In Project
- Contains [[Canvases/Core and Platform#Delay]], [[Canvases/Application and Game#PlayerPortrait]], [[Canvases/Application and Game#PortraitPaperdoll]]
- References [[Canvases/Core and Platform#GLWindow]], `Overtalk`, `OvertalkBeat`
- Uses `Cartesian`

## OvertalkerHandle
`class OvertalkerHandle : ListItem`  
Overtalker.h line 122 · Not In Project
- References `Overtalker`

## OvertalkerHandles
`class OvertalkerHandles : LinkedList`  
Overtalker.h line 122 · Not In Project
- Holds a list of `OvertalkerHandle`

## Overtalkers
`class Overtalkers : LinkedList`  
Overtalker.h line 122 · Not In Project
- Holds a list of `Overtalker`

## P2PNetwork
`class P2PNetwork`  
P2PNetwork.h line 26 · Not In Project

## PagedLithophaneTool
`class PagedLithophaneTool : GLWindow`  
PagedLithophaneTool.h line 37 · Not In Project
- Contains [[Canvases/3D#Cube3d]], [[Canvases/3D#ImmediateLighting]], [[Canvases/3D#LookAtPerspective]], [[Canvases/3D#PagedLithophane]], [[Canvases/3D#PolygonList]]
- References [[Canvases/Core and Platform#GLWindow]]
- Uses `Cartesiand`, `Crayon`, `GLImage`

## ColorHandle
`class ColorHandle : ListItem`  
Palette.h line 20 · Not In Project
- Uses `Crayon`

## Palette
`class Palette : LinkedList`  
Palette.h line 25 · Not In Project

## CompoundCard
`class CompoundCard : Proce55or`  
PeriodicTableOverlay.h line 127 · Not In Project
- Uses `Crayon`, `GLImage`

## ElementCard
`class ElementCard : Proce55or`  
PeriodicTableOverlay.h line 24 · Not In Project
- Uses `Crayon`, `GLImage`

## PeriodicTableOverlay
`class PeriodicTableOverlay : OrderedProce55Viewer`  
PeriodicTableOverlay.h line 233 · Not In Project

## PhysVector3D
`class PhysVector3D : LinkedList`  
PhysVector3D.h line 22 · Not In Project

## PhysVector3Ds
`class PhysVector3Ds : LinkedList`  
PhysVector3D.h line 78 · Not In Project

## PlanetProfile
`class PlanetProfile : ListItem`  
PlanetProfile.h line 66 · Not In Project
- Contains [[Canvases/Shaders#AccretionProfile]], [[Canvases/Shaders#AtmosphericPlanetProfile]], [[Canvases/Shaders#Earthlike2Profile]], [[Canvases/Shaders#EarthlikeProfile]], [[Canvases/Shaders#ElectroPlanetProfile]], [[Canvases/Shaders#FlaringStarProfile]], [[Canvases/Shaders#LunarPlanetProfile]], [[Canvases/Shaders#RingedJovian2Profile]], [[Canvases/Shaders#RingedJovianProfile]], [[Canvases/Shaders#TexturedPlanetProfile]], [[Canvases/Shaders#ToonTroidProfile]]
- References [[Canvases/OpenGL#FBOColor]]
- Uses `GLImage`

## PlanetProfileHandle
`class PlanetProfileHandle : ListItem`  
PlanetProfile.h line 230 · Not In Project
- References `PlanetProfile`

## PlanetProfileHandles
`class PlanetProfileHandles : LinkedList`  
PlanetProfile.h line 230 · Not In Project
- Holds a list of `PlanetProfileHandle`

## PlanetProfiles
`class PlanetProfiles : LinkedList`  
PlanetProfile.h line 230 · Not In Project
- Holds a list of `PlanetProfile`

## PolyLine
`class PolyLine`  
PolyLine.h line 253 · Not In Project

## QMap
`class QMap : ListItem`  
QMap.h line 106 · Not In Project
- Contains `QMapMarkers`
- Uses `Crayon`, `GLImage`

## QMapHandle
`class QMapHandle : ListItem`  
QMap.h line 136 · Not In Project
- References `QMap`

## QMapHandles
`class QMapHandles : LinkedList`  
QMap.h line 136 · Not In Project
- Holds a list of `QMapHandle`

## QMapMarker
`class QMapMarker : ListItem`  
QMap.h line 38 · Not In Project
- Contains [[Canvases/Application and Game#SoundEffect]]
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`

## QMapMarkerHandle
`class QMapMarkerHandle : ListItem`  
QMap.h line 102 · Not In Project
- References `QMapMarker`

## QMapMarkerHandles
`class QMapMarkerHandles : LinkedList`  
QMap.h line 102 · Not In Project
- Holds a list of `QMapMarkerHandle`

## QMapMarkers
`class QMapMarkers : LinkedList`  
QMap.h line 102 · Not In Project
- Holds a list of `QMapMarker`

## QMaps
`class QMaps : LinkedList`  
QMap.h line 136 · Not In Project
- Holds a list of `QMap`

## QMapViewer
`class QMapViewer : GLWindow`  
QMapViewer.h line 32 · Not In Project
- Contains [[Canvases/Proce55 Processes#Presentation]]
- References [[Canvases/OpenGL#FBOColor]], [[Canvases/Core and Platform#GLWindow]], `QMap`
- Uses `GLImage`

## QuadrantViewer
`class QuadrantViewer : Proce55Viewer2d`  
QuadrantViewer.h line 73 · Not In Project
- Contains `SystemViewers`
- References [[Canvases/Core and Platform#GLWindow]], [[Canvases/Application and Game#SolarSystem]]
- Uses `Crayon`, `GLImage`

## QuadrantViewerScreen
`class QuadrantViewerScreen : Presentation`  
QuadrantViewer.h line 64 · Not In Project

## Quest
`class Quest : ListItem`  
Quest.h line 31 · Not In Project

## QuestHandle
`class QuestHandle : ListItem`  
Quest.h line 54 · Not In Project
- References `Quest`

## QuestHandles
`class QuestHandles : LinkedList`  
Quest.h line 54 · Not In Project
- Holds a list of `QuestHandle`

## Quests
`class Quests : LinkedList`  
Quest.h line 54 · Not In Project
- Holds a list of `Quest`

## RegionMapMaker
`class RegionMapMaker`  
RegionMapMaker.h line 31 · Not In Project
- References `ClassicPlanetSurfaceProfile`, [[Canvases/OpenGL#FBOColor]], `LithoRegions`
- Uses `Crayon`, `Indexed`

## Render2dTest
`class Render2dTest : GLWindow`  
Render2dTest.h line 22 · Not In Project
- Contains [[Canvases/3D#ImmediateModel]]
- References [[Canvases/OpenGL#FBOColorDepthStencil]]
- Uses `GLImage`

## RMDF
`class RMDF`  
RMDF.h line 16 · Not In Project

## SAI2x2Shader
`class SAI2x2Shader : GLSLShader`  
SAI2xShader.h line 80 · Not In Project

## SAI2xShader
`class SAI2xShader : GLSLShader`  
SAI2xShader.h line 21 · Not In Project

## NamedScript
`class NamedScript : ListItem`  
ScriptSection.h line 193 · Not In Project
- Contains `ScriptSections`

## NamedScriptHandle
`class NamedScriptHandle : ListItem`  
ScriptSection.h line 196 · Not In Project
- References `NamedScript`

## NamedScriptHandles
`class NamedScriptHandles : LinkedList`  
ScriptSection.h line 196 · Not In Project
- Holds a list of `NamedScriptHandle`

## NamedScripts
`class NamedScripts : LinkedList`  
ScriptSection.h line 196 · Not In Project
- Holds a list of `NamedScript`

## ScriptBreakdown
`struct ScriptBreakdown`  
ScriptSection.h line 152 · Not In Project
- Contains `ScriptSectionHandles`
- References `ScriptSection`, `ScriptSections`

## ScriptLine
`class ScriptLine : ListItem`  
ScriptSection.h line 19 · Not In Project

## ScriptLineHandle
`class ScriptLineHandle : ListItem`  
ScriptSection.h line 78 · Not In Project
- References `ScriptLine`

## ScriptLineHandles
`class ScriptLineHandles : LinkedList`  
ScriptSection.h line 78 · Not In Project
- Holds a list of `ScriptLineHandle`

## ScriptLines
`class ScriptLines : LinkedList`  
ScriptSection.h line 78 · Not In Project
- Holds a list of `ScriptLine`

## ScriptSection
`class ScriptSection : ListItem`  
ScriptSection.h line 83 · Not In Project
- Contains `ScriptLine`, `ScriptLines`

## ScriptSectionHandle
`class ScriptSectionHandle : ListItem`  
ScriptSection.h line 110 · Not In Project
- References `ScriptSection`

## ScriptSectionHandles
`class ScriptSectionHandles : LinkedList`  
ScriptSection.h line 110 · Not In Project
- Holds a list of `ScriptSectionHandle`

## ScriptSections
`class ScriptSections : LinkedList`  
ScriptSection.h line 110 · Not In Project
- Holds a list of `ScriptSection`

## SharpenShader
`class SharpenShader : GLSLShader`  
SharpenShader.h line 22 · Not In Project

## Sphere2Shader
`class Sphere2Shader : GLSLShader`  
Sphere2Shader.h line 21 · Not In Project

## SphereShader
`class SphereShader : GLSLShader`  
SphereShader.h line 21 · Not In Project

## StarSystemNavigation
`class StarSystemNavigation : GLWindow`  
StarSystemNavigation.h line 29 · Not In Project

## Skill
`class Skill : ListItem`  
Stats.h line 214 · Not In Project

## SkillHandle
`class SkillHandle : ListItem`  
Stats.h line 228 · Not In Project
- References `Skill`

## SkillHandles
`class SkillHandles : LinkedList`  
Stats.h line 228 · Not In Project
- Holds a list of `SkillHandle`

## SkillRequirement
`class SkillRequirement : ListItem`  
Stats.h line 307 · Not In Project

## SkillRequirementHandle
`class SkillRequirementHandle : ListItem`  
Stats.h line 319 · Not In Project
- References `SkillRequirement`

## SkillRequirementHandles
`class SkillRequirementHandles : LinkedList`  
Stats.h line 319 · Not In Project
- Holds a list of `SkillRequirementHandle`

## SkillRequirements
`class SkillRequirements : LinkedList`  
Stats.h line 319 · Not In Project
- Holds a list of `SkillRequirement`

## Skills
`class Skills : LinkedList`  
Stats.h line 228 · Not In Project
- Holds a list of `Skill`

## Stat
`class Stat : ListItem`  
Stats.h line 29 · Not In Project

## StatHandle
`class StatHandle : ListItem`  
Stats.h line 97 · Not In Project
- References `Stat`

## StatHandles
`class StatHandles : LinkedList`  
Stats.h line 97 · Not In Project
- Holds a list of `StatHandle`

## StatRange
`class StatRange : ListItem`  
Stats.h line 170 · Not In Project

## StatRangeHandle
`class StatRangeHandle : ListItem`  
Stats.h line 176 · Not In Project
- References `StatRange`

## StatRangeHandles
`class StatRangeHandles : LinkedList`  
Stats.h line 176 · Not In Project
- Holds a list of `StatRangeHandle`

## StatRanges
`class StatRanges : LinkedList`  
Stats.h line 176 · Not In Project
- Holds a list of `StatRange`

## Stats
`class Stats : LinkedList`  
Stats.h line 97 · Not In Project
- Holds a list of `Stat`

## STLAnimation
`class STLAnimation : ListItem`  
STLAnimation.h line 19 · Not In Project
- References [[Canvases/3D#STLFile]]
- Uses `Indexed`

## STLAnimations
`class STLAnimations : LinkedList`  
STLAnimation.h line 43 · Not In Project
- Holds a list of `STLAnimation`

## Magnetosphere
`class Magnetosphere : ListItem`  
Stratosphere.h line 44 · Not In Project
- Contains [[Canvases/Lighting and Particles#GyratingLightningTree]], [[Canvases/Lighting and Particles#LightningSystem2d]], [[Canvases/Lighting and Particles#MovingLightningSystem2d]], [[Canvases/Lighting and Particles#MovingPoints2d]]
- References [[Canvases/Lighting and Particles#LightningCircuit2d]]
- Uses `Crayon`

## Stratosphere
`class Stratosphere : ListItem`  
Stratosphere.h line 24 · Not In Project
- Contains [[Canvases/OpenGL#ForeverWrappingQuadLayers]]
- References [[Canvases/OpenGL#FBOColor]]
- Uses `Crayon`

## Sunlamps
`class Sunlamps : ListItem`  
Sunlamps.h line 21 · Not In Project
- References [[Canvases/OpenGL#FBOColor]]
- Uses `Crayon`, `GLImage`, `Tween`, `Vertex`

## Sunlampses
`class Sunlampses : LinkedList`  
Sunlamps.h line 163 · Not In Project
- Holds a list of `Sunlamps`

## SunlampsHandle
`class SunlampsHandle : ListItem`  
Sunlamps.h line 163 · Not In Project
- References `Sunlamps`

## SunlampsHandles
`class SunlampsHandles : LinkedList`  
Sunlamps.h line 163 · Not In Project
- Holds a list of `SunlampsHandle`

## SystemViewer
`class SystemViewer : Presentation`  
SystemViewer.h line 80 · Not In Project
- References [[Canvases/Proce55 Processes#fx_TexFont]], [[Canvases/Proce55 Processes#fx_UglyTextBox]], `QuadrantViewer`, [[Canvases/Application and Game#SolarSystem]]

## SystemViewerHandle
`class SystemViewerHandle : ListItem`  
SystemViewer.h line 108 · Not In Project
- References `SystemViewer`

## SystemViewers
`class SystemViewers : LinkedList`  
SystemViewer.h line 113 · Not In Project
- Holds a list of `SystemViewerHandle`

## Thing
`class Thing : ListItem`  
Thing.h line 50 · Not In Project
- Contains [[Canvases/3D#Cartesians]], [[Canvases/Application and Game#SoundEffect]]
- References `AtlasTile`, `AtlasTileset`, [[Canvases/2D#Film]]
- Uses `Crayon`, `GLImage`

## ThingHandle
`class ThingHandle : ListItem`  
Thing.h line 296 · Not In Project
- References `Thing`

## ThingHandles
`class ThingHandles : LinkedList`  
Thing.h line 296 · Not In Project
- Holds a list of `ThingHandle`

## Things
`class Things : LinkedList`  
Thing.h line 296 · Not In Project
- Holds a list of `Thing`

## Trooper
`class Trooper : ListItem`  
Trooper.h line 29 · Not In Project

## TrooperHandle
`class TrooperHandle : ListItem`  
Trooper.h line 30 · Not In Project
- References `Trooper`

## TrooperHandles
`class TrooperHandles : LinkedList`  
Trooper.h line 30 · Not In Project
- Holds a list of `TrooperHandle`

## Troopers
`class Troopers : LinkedList`  
Trooper.h line 30 · Not In Project
- Holds a list of `Trooper`

## Calligrapher
`class Calligrapher`  
TrueType.h line 207 · Not In Project
- Contains `TrueTypeFonts`

## Span
`struct Span`  
TrueType.h line 381 · Not In Project

## TGAHeader
`struct TGAHeader`  
TrueType.h line 331 · Not In Project

## TrueTypeFont
`class TrueTypeFont : ListItem`  
TrueType.h line 30 · Not In Project

## TrueTypeFonts
`class TrueTypeFonts : LinkedList`  
TrueType.h line 73 · Not In Project

## MeshVertex
`struct MeshVertex`  
TTF_old.h line 282 · Not In Project
- Contains [[Canvases/Fonts#vec2f]]

## Ammunition
`struct Ammunition`  
Turret.h line 37 · Not In Project
- References `Ordinance`

## MuzzleFlash
`class MuzzleFlash : ListItem`  
Turret.h line 43 · Not In Project

## MuzzleFlashes
`class MuzzleFlashes : LinkedList`  
Turret.h line 44 · Not In Project
- Holds a list of `MuzzleFlash`

## Ordinance
`class Ordinance : ListItem`  
Turret.h line 31 · Not In Project
- References [[Canvases/Application and Game#Sprite]]

## Ordinances
`class Ordinances : LinkedList`  
Turret.h line 34 · Not In Project
- Holds a list of `Ordinance`

## Turret
`class Turret : ListItem`  
Turret.h line 58 · Not In Project
- Contains `TurretProfile`
- Uses `Cartesian`, `GLImage`

## TurretFiringMode
`class TurretFiringMode : ListItem`  
Turret.h line 47 · Not In Project

## TurretFiringModes
`class TurretFiringModes : LinkedList`  
Turret.h line 48 · Not In Project
- Holds a list of `TurretFiringMode`

## TurretProfile
`struct TurretProfile`  
Turret.h line 52 · Not In Project
- Contains `Ammunition`

## Turrets
`class Turrets : LinkedList`  
Turret.h line 65 · Not In Project
- Holds a list of `Turret`

## USBDevice
`class USBDevice : ListItem`  
USB.h line 29 · Not In Project
- Contains [[Canvases/Data and Color#Integers]]

## USBDevices
`class USBDevices : LinkedList`  
USB.h line 269 · Not In Project
- Holds a list of `USBDevice`

## UtilitySlot
`class UtilitySlot : ListItem`  
UtilitySlot.h line 41 · Not In Project
- Contains [[Canvases/Core and Platform#Delay]]
- Uses `Cartesiand`

## UtilitySlotHandle
`class UtilitySlotHandle : ListItem`  
UtilitySlot.h line 101 · Not In Project
- References `UtilitySlot`

## UtilitySlotHandles
`class UtilitySlotHandles : LinkedList`  
UtilitySlot.h line 101 · Not In Project
- Holds a list of `UtilitySlotHandle`

## UtilitySlots
`class UtilitySlots : LinkedList`  
UtilitySlot.h line 101 · Not In Project
- Holds a list of `UtilitySlot`

## WeaponSlot
`class WeaponSlot : ListItem`  
WeaponSlot.h line 38 · Not In Project
- Contains [[Canvases/Core and Platform#Delay]]
- Uses `Cartesiand`

## WeaponSlotHandle
`class WeaponSlotHandle : ListItem`  
WeaponSlot.h line 109 · Not In Project
- References `WeaponSlot`

## WeaponSlotHandles
`class WeaponSlotHandles : LinkedList`  
WeaponSlot.h line 109 · Not In Project
- Holds a list of `WeaponSlotHandle`

## WeaponSlots
`class WeaponSlots : LinkedList`  
WeaponSlot.h line 109 · Not In Project
- Holds a list of `WeaponSlot`

## AccretionProfile (in Shaders)
Defined in [[Canvases/Shaders#AccretionProfile]] (SpaceShaders.h line 1157).

## Atlas (in 2D)
Defined in [[Canvases/2D#Atlas]] (Atlas.h line 76).

## AtmosphericPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#AtmosphericPlanetProfile]] (SpaceShaders.h line 1609).

## Box (in Physics)
Defined in [[Canvases/Physics#Box]] (Trigger.h line 557).

## Cartesians (in 3D)
Defined in [[Canvases/3D#Cartesians]] (Cartesian.h line 565).

## CAutoRefCounter (in Data and Color)
Defined in [[Canvases/Data and Color#CAutoRefCounter]] (Reference.h line 157).

## CKernelTask (in Data and Color)
Defined in [[Canvases/Data and Color#CKernelTask]] (Kernel.h line 42).

## ClassicPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#ClassicPlanetProfile]] (SpaceShaders.h line 2932).

## CManualRefCounter (in Data and Color)
Defined in [[Canvases/Data and Color#CManualRefCounter]] (Reference.h line 126).

## CollisionProfile (in Application and Game)
Defined in [[Canvases/Application and Game#CollisionProfile]] (CollisionProfile.h line 40).

## ColorGear (in Data and Color)
Defined in [[Canvases/Data and Color#ColorGear]] (ColorNetwork.h line 183).

## CompositeImage (in 2D)
Defined in [[Canvases/2D#CompositeImage]] (CompositeImage.h line 35).

## CPUImage (in 2D)
Defined in [[Canvases/2D#CPUImage]] (ImageLoader.h line 25).

## Cube3d (in 3D)
Defined in [[Canvases/3D#Cube3d]] (Cube.h line 30).

## Delay (in Core and Platform)
Defined in [[Canvases/Core and Platform#Delay]] (Delay.h line 25).

## Display (in Interface and GUI)
Defined in [[Canvases/Interface and GUI#Display]] (Display.h line 24).

## Earthlike2Profile (in Shaders)
Defined in [[Canvases/Shaders#Earthlike2Profile]] (SpaceShaders.h line 1801).

## EarthlikeProfile (in Shaders)
Defined in [[Canvases/Shaders#EarthlikeProfile]] (SpaceShaders.h line 970).

## ElectronCloudsProfile (in Shaders)
Defined in [[Canvases/Shaders#ElectronCloudsProfile]] (SpaceShaders.h line 2708).

## ElectroPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#ElectroPlanetProfile]] (SpaceShaders.h line 1494).

## EmissionCloudsProfile (in Shaders)
Defined in [[Canvases/Shaders#EmissionCloudsProfile]] (SpaceShaders.h line 220).

## FAFProce55or (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#FAFProce55or]] (fx_FireAndForget.h line 32).

## FarWorldStorageHandles (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#FarWorldStorageHandles]] (Proce55or.h line 769).

## FBOColor (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColor]] (FBO.h line 1036).

## FBOColorDepth (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColorDepth]] (FBO.h line 1115).

## FBOColorDepthStencil (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColorDepthStencil]] (FBO.h line 1141).

## Film (in 2D)
Defined in [[Canvases/2D#Film]] (Film.h line 34).

## FireAndForgetLimitedWrappingProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#FireAndForgetLimitedWrappingProce55Viewer2d]] (FireAndForgetLimitedWrappingProce55Viewer2d.h line 20).

## FlaringStarProfile (in Shaders)
Defined in [[Canvases/Shaders#FlaringStarProfile]] (SpaceShaders.h line 2475).

## ForeverWrappingQuadLayers (in OpenGL)
Defined in [[Canvases/OpenGL#ForeverWrappingQuadLayers]] (ForeverWrappingQuadLayers.h line 67).

## ForeverWrappingTiledFilm (in OpenGL)
Defined in [[Canvases/OpenGL#ForeverWrappingTiledFilm]] (ForeverWrappingQuadLayers.h line 171).

## ForeverWrappingTiledFilms (in OpenGL)
Defined in [[Canvases/OpenGL#ForeverWrappingTiledFilms]] (ForeverWrappingQuadLayers.h line 218).

## fx_CoolRGBAPal4f (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolRGBAPal4f]] (fx_RGBAPal.h line 39).

## fx_CoolRGBPal3f (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolRGBPal3f]] (fx_RGBAPal.h line 294).

## fx_CoolToggle (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolToggle]] (fx_Buttons.h line 1184).

## fx_IconSelect (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_IconSelect]] (fx_IconSelect.h line 75).

## fx_List (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_List]] (fx_List.h line 20).

## fx_MoneyCounter (in Application and Game)
Defined in [[Canvases/Application and Game#fx_MoneyCounter]] (MoneyCounter.h line 30).

## fx_Teletype (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Teletype]] (fx_Teletype.h line 24).

## fx_TexFont (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_TexFont]] (fx_TexFont.h line 45).

## fx_UglyButton (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglyButton]] (fx_Buttons.h line 941).

## fx_UglyTextBox (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglyTextBox]] (fx_UglyText.h line 129).

## GameOptionsEditor (in Application and Game)
Defined in [[Canvases/Application and Game#GameOptionsEditor]] (GameOptions.h line 155).

## GLSLShader (in OpenGL)
Defined in [[Canvases/OpenGL#GLSLShader]] (GLSL2Shader.h line 27).

## GLTransform (in OpenGL)
Defined in [[Canvases/OpenGL#GLTransform]] (GLTransform.h line 20).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## GyratingLightningTree (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#GyratingLightningTree]] (LightningSystem2d.h line 825).

## ImmediateLighting (in 3D)
Defined in [[Canvases/3D#ImmediateLighting]] (LookAtPerspective.h line 299).

## ImmediateModel (in 3D)
Defined in [[Canvases/3D#ImmediateModel]] (Model.h line 74).

## Indexed (in Data and Color)
Defined in [[Canvases/Data and Color#Indexed]] (Indexed.h line 22).

## Integers (in Data and Color)
Defined in [[Canvases/Data and Color#Integers]] (Numbers.h line 90).

## Interface (in Interface and GUI)
Defined in [[Canvases/Interface and GUI#Interface]] (Interface.h line 1222).

## LayerCombinerProfile (in Shaders)
Defined in [[Canvases/Shaders#LayerCombinerProfile]] (LayerCombinerProfile.h line 230).

## LightManager2d (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#LightManager2d]] (LightManager2d.h line 25).

## LightningCircuit2d (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#LightningCircuit2d]] (LightningSystem2d.h line 360).

## LightningSystem2d (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#LightningSystem2d]] (LightningSystem2d.h line 525).

## LimitedProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#LimitedProce55Viewer2d]] (LimitedProce55Viewer2d.h line 20).

## LoadingSequence (in Core and Platform)
Defined in [[Canvases/Core and Platform#LoadingSequence]] (LoadingSequence.h line 34).

## LookAtPerspective (in 3D)
Defined in [[Canvases/3D#LookAtPerspective]] (LookAtPerspective.h line 38).

## LunarPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#LunarPlanetProfile]] (SpaceShaders.h line 2287).

## MapPosition (in 2D)
Defined in [[Canvases/2D#MapPosition]] (MapPosition.h line 18).

## MassiveTileMapParallax2d (in 2D)
Defined in [[Canvases/2D#MassiveTileMapParallax2d]] (Parallax2D.h line 217).

## MassiveTileMapParallaxLayer2d (in 2D)
Defined in [[Canvases/2D#MassiveTileMapParallaxLayer2d]] (Parallax2D.h line 155).

## matrix2d (in Core and Platform)
Defined in [[Canvases/Core and Platform#matrix2d]] (macros.h line 105).

## Matter (in 3D)
Defined in [[Canvases/3D#Matter]] (Matter.h line 37).

## Matters (in 3D)
Defined in [[Canvases/3D#Matters]] (Matter.h line 369).

## MoveableWindowManager (in Interface and GUI)
Defined in [[Canvases/Interface and GUI#MoveableWindowManager]] (EditGUI.h line 352).

## MovingLightningSystem2d (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#MovingLightningSystem2d]] (LightningSystem2d.h line 697).

## MovingPoints2d (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#MovingPoints2d]] (LightningSystem2d.h line 193).

## mPolygon (in 3D)
Defined in [[Canvases/3D#mPolygon]] (Polygon.h line 40).

## Mulligan (in Application and Game)
Defined in [[Canvases/Application and Game#Mulligan]] (Mulligan.h line 717).

## OrderedProce55Viewer (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#OrderedProce55Viewer]] (OrderedProce55Viewer.h line 20).

## PagedLithophane (in 3D)
Defined in [[Canvases/3D#PagedLithophane]] (PagedLithophane.h line 487).

## Particle (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#Particle]] (Particle.h line 34).

## ParticleSystem (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#ParticleSystem]] (Particles.h line 41).

## Planet (in Application and Game)
Defined in [[Canvases/Application and Game#Planet]] (Universe.h line 317).

## Player (in Application and Game)
Defined in [[Canvases/Application and Game#Player]] (Player.h line 73).

## PlayerPortrait (in Application and Game)
Defined in [[Canvases/Application and Game#PlayerPortrait]] (PlayerPortrait.h line 32).

## PolygonList (in 3D)
Defined in [[Canvases/3D#PolygonList]] (Polygon.h line 1032).

## PortraitPaperdoll (in Application and Game)
Defined in [[Canvases/Application and Game#PortraitPaperdoll]] (PortraitPaperdoll.h line 254).

## Presentation (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Presentation]] (Presentation.h line 27).

## Proce55or (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55or]] (Proce55or.h line 71).

## Proce55ors (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55ors]] (Proce55or.h line 260).

## Proce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55Viewer2d]] (Proce55Viewer2d.h line 26).

## QuadGridVBO (in 2D)
Defined in [[Canvases/2D#QuadGridVBO]] (QuadGridVBO.h line 48).

## RingedJovian2Profile (in Shaders)
Defined in [[Canvases/Shaders#RingedJovian2Profile]] (SpaceShaders.h line 2070).

## RingedJovianProfile (in Shaders)
Defined in [[Canvases/Shaders#RingedJovianProfile]] (SpaceShaders.h line 1382).

## Rotated2dQuad (in 2D)
Defined in [[Canvases/2D#Rotated2dQuad]] (Art2d.h line 33).

## Rotated2dQuads (in 2D)
Defined in [[Canvases/2D#Rotated2dQuads]] (Art2d.h line 92).

## ScreenPosition (in 2D)
Defined in [[Canvases/2D#ScreenPosition]] (ScreenPosition.h line 21).

## SolarSystem (in Application and Game)
Defined in [[Canvases/Application and Game#SolarSystem]] (Universe.h line 412).

## SoundEffect (in Application and Game)
Defined in [[Canvases/Application and Game#SoundEffect]] (SoundEffect.h line 28).

## Sprite (in Application and Game)
Defined in [[Canvases/Application and Game#Sprite]] (Sprite.h line 34).

## STLFile (in 3D)
Defined in [[Canvases/3D#STLFile]] (STLFile.h line 500).

## Substance (in 3D)
Defined in [[Canvases/3D#Substance]] (Chemistry.h line 35).

## t (in Data and Color)
Defined in [[Canvases/Data and Color#t]] (LinkedList.h line 313).

## TAutoSingleton (in Data and Color)
Defined in [[Canvases/Data and Color#TAutoSingleton]] (Singleton.h line 83).

## TexFont (in Fonts)
Defined in [[Canvases/Fonts#TexFont]] (TexFont.h line 71).

## TexturedPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#TexturedPlanetProfile]] (SpaceShaders.h line 825).

## TileSet2d (in 2D)
Defined in [[Canvases/2D#TileSet2d]] (TileMap2d.h line 253).

## ToonTroidProfile (in Shaders)
Defined in [[Canvases/Shaders#ToonTroidProfile]] (SpaceShaders.h line 598).

## TReference (in Data and Color)
Defined in [[Canvases/Data and Color#TReference]] (Reference.h line 38).

## TSingleton (in Data and Color)
Defined in [[Canvases/Data and Color#TSingleton]] (Singleton.h line 42).

## TweenBeamProfile (in Shaders)
Defined in [[Canvases/Shaders#TweenBeamProfile]] (TweenBeamProfile.h line 263).

## TwoDeeTriangles (in 2D)
Defined in [[Canvases/2D#TwoDeeTriangles]] (Art2d.h line 123).

## Variable (in Data and Color)
Defined in [[Canvases/Data and Color#Variable]] (Variable.h line 26).

## VBOStaticVNT (in OpenGL)
Defined in [[Canvases/OpenGL#VBOStaticVNT]] (VBO_VNT.h line 29).

## VBOStaticVNTTanBi (in OpenGL)
Defined in [[Canvases/OpenGL#VBOStaticVNTTanBi]] (VBO_VNTTanBi.h line 27).

## vec2f (in Fonts)
Defined in [[Canvases/Fonts#vec2f]] (TTFMath.h line 40).

## WaterAndGroundProfile (in Shaders)
Defined in [[Canvases/Shaders#WaterAndGroundProfile]] (SpaceShaders.h line 44).
