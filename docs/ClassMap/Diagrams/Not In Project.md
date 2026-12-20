---
title: Not In Project diagrams
tags: [class-map, mermaid]
---

# Not In Project: class diagrams

Mermaid class diagrams for the Not In Project subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Not In Project|Open the canvas]] · [[Home|Subsystem map]]

## Not in project (part 1 of 6)
70 classes from ACTC.h, AtlasTileEditor.h, AtlasTileset.h, AttachmentPoint.h, BlendExplorer.h, Boids2d.h, BrickShader.h, BuildBases.h, CLog.h, CMatrix.h, CMixedHeightMapFactory.h, Catalog.h, CelestialInstance.h, ClassicPlanetSurface.h, ClassicPlanetSurfacer.h.

```mermaid
classDiagram
  direction LR
  namespace file_ACTC_h {
    class ACTC
    class ACTCEdge
    class ACTCTableIterator
    class ACTCTableLevel2
    class ACTCTableLevel3
    class ACTCTableRoot
    class ACTCTriangle
    class ACTCVertex
  }
  class AtlasTileEditor
  namespace file_AtlasTileset_h {
    class AtlasLookupGrid
    class AtlasTile
    class AtlasTileHandle
    class AtlasTileHandles
    class AtlasTiles
    class AtlasTileset
    class AtlasTilesetHandle
    class AtlasTilesetHandles
    class AtlasTilesets
  }
  namespace file_AttachmentPoint_h {
    class AttachmentPoint
    class AttachmentPointHHandles
    class AttachmentPointHandle
    class AttachmentPoints
  }
  class BlendExplorer
  namespace file_Boids2d_h {
    class Boid2d
    class BoidForces
    class Boids2d
  }
  class BrickShader
  namespace file_BuildBases_h {
    class BasesOverlay
    class BuiltBase
    class BuiltBaseHandle
    class BuiltBaseHandles
    class BuiltBases
    class BuiltBasesLightManager2d
    class BuiltBasesTest
    class EnterBaseButton
    class SpaceBuildMenu
    class SpaceBuiltBasesOverlay
    class StrutRGBPal
    class StrutSelector
  }
  class CLog
  namespace file_CMatrix_h {
    class CColor
    class CMatrix3
    class CMatrix4
    class CQuaternion
    class CSRTTransform
    class TVector
  }
  class CMixedHeightMapFactory
  namespace file_Catalog_h {
    class CatalogCategories
    class CatalogCategory
    class CatalogCategoryHandle
    class CatalogCategoryHandles
    class CatalogCategoryTitles
    class CatalogGridSettings
    class CatalogIcon
    class CatalogView
    class NavArrows
    class NavButton
    class PersonalizeButton
  }
  namespace file_CelestialInstance_h {
    class CelestialFragment
    class CelestialFragmentHandle
    class CelestialFragmentHandles
    class CelestialFragments
    class CelestialInstanceHandle
    class CelestialInstanceHandles
    class CelestialInstances
  }
  class ClassicPlanetSurface
  namespace file_ClassicPlanetSurfacer_h {
    class ClassicPlanetSurfaceProfile
    class ClassicPlanetSurfaceProfileHandle
    class ClassicPlanetSurfaceProfileHandles
    class ClassicPlanetSurfaceProfiles
  }
  class Atlas
  style Atlas fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColorDepth
  style FBOColorDepth fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FireAndForgetLimitedWrappingProce55Viewer2d
  style FireAndForgetLimitedWrappingProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LandfallEnvironment
  style LandfallEnvironment fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LightManager2d
  style LightManager2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LimitedProce55Viewer2d
  style LimitedProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LithoRegions
  style LithoRegions fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MapPosition
  style MapPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MapTile
  style MapTile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MassiveTileMapParallax2d
  style MassiveTileMapParallax2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MassiveTileMapParallaxLayer2d
  style MassiveTileMapParallaxLayer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Planet
  style Planet fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PlanetProfile
  style PlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class RegionMapMaker
  style RegionMapMaker fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Rotated2dQuad
  style Rotated2dQuad fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Rotated2dQuads
  style Rotated2dQuads fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScreenPosition
  style ScreenPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SolarSystem
  style SolarSystem fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Sunlamps
  style Sunlamps fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TReference
  style TReference fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexFont
  style TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Thing
  style Thing fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TileSet2d
  style TileSet2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TwoDeeTriangles
  style TwoDeeTriangles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolRGBPal3f
  style fx_CoolRGBPal3f fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_IconSelect
  style fx_IconSelect fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyButton
  style fx_UglyButton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class t
  style t fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> AtlasTile
  <<Handle>> AtlasTileHandle
  <<LinkedList>> AtlasTileHandles
  <<LinkedList>> AtlasTiles
  <<ListItem>> AtlasTileset
  <<Handle>> AtlasTilesetHandle
  <<LinkedList>> AtlasTilesetHandles
  <<LinkedList>> AtlasTilesets
  <<ListItem>> AttachmentPoint
  <<LinkedList>> AttachmentPointHHandles
  <<Handle>> AttachmentPointHandle
  <<LinkedList>> AttachmentPoints
  <<ListItem>> Boid2d
  <<LinkedList>> Boids2d
  <<ListItem>> BuiltBase
  <<Handle>> BuiltBaseHandle
  <<LinkedList>> BuiltBaseHandles
  <<LinkedList>> BuiltBases
  <<ListItem>> BuiltBasesLightManager2d
  <<LinkedList>> CatalogCategories
  <<ListItem>> CatalogCategory
  <<Handle>> CatalogCategoryHandle
  <<LinkedList>> CatalogCategoryHandles
  <<LinkedList>> CatalogCategoryTitles
  <<ListItem>> CelestialFragment
  <<Handle>> CelestialFragmentHandle
  <<LinkedList>> CelestialFragmentHandles
  <<LinkedList>> CelestialFragments
  <<Handle>> CelestialInstanceHandle
  <<LinkedList>> CelestialInstanceHandles
  <<LinkedList>> CelestialInstances
  <<ListItem>> ClassicPlanetSurface
  <<ListItem>> ClassicPlanetSurfaceProfile
  <<Handle>> ClassicPlanetSurfaceProfileHandle
  <<LinkedList>> ClassicPlanetSurfaceProfileHandles
  <<LinkedList>> ClassicPlanetSurfaceProfiles
  ACTC o-- ACTCTableIterator
  ACTC o-- ACTCTableRoot
  ACTC o-- ACTCVertex
  ACTCEdge o-- ACTCTriangle
  ACTCEdge o-- ACTCVertex
  ACTCTableIterator o-- ACTCTableLevel3
  ACTCTableLevel2 o-- ACTCTableLevel3
  ACTCTableRoot o-- ACTCTableLevel2
  ACTCTriangle o-- ACTCVertex
  ACTCVertex o-- ACTCEdge
  AtlasTile *-- AtlasLookupGrid
  AtlasTile *-- Rotated2dQuads
  AtlasTile *-- TwoDeeTriangles
  AtlasTile o-- AtlasTileset
  AtlasTileEditor o-- Atlas
  AtlasTileEditor o-- AtlasTile
  AtlasTileEditor o-- AtlasTileset
  AtlasTileEditor o-- GLWindow
  AtlasTileEditor o-- MapTile
  AtlasTileEditor o-- Rotated2dQuad
  AtlasTileEditor o-- Thing
  AtlasTileHandle o-- AtlasTile
  AtlasTileHandles "1" *-- "many" AtlasTileHandle : list
  AtlasTiles "1" *-- "many" AtlasTile : list
  AtlasTileset *-- AtlasTiles
  AtlasTileset o-- Atlas
  AtlasTilesetHandle o-- AtlasTileset
  AtlasTilesetHandles "1" *-- "many" AtlasTilesetHandle : list
  AtlasTilesets "1" *-- "many" AtlasTileset : list
  AttachmentPointHHandles "1" *-- "many" AttachmentPointHandle : list
  AttachmentPointHandle o-- AttachmentPoint
  AttachmentPoints "1" *-- "many" AttachmentPoint : list
  BasesOverlay o-- BuiltBases
  BlendExplorer o-- FBOColorDepth
  Boid2d *-- BoidForces
  Boid2d o-- MapPosition
  BuiltBase *-- MassiveTileMapParallax2d
  BuiltBase o-- MassiveTileMapParallaxLayer2d
  BuiltBase o-- TileSet2d
  BuiltBaseHandle o-- BuiltBase
  BuiltBaseHandles "1" *-- "many" BuiltBaseHandle : list
  BuiltBases "1" *-- "many" BuiltBase : list
  BuiltBases *-- BuiltBasesLightManager2d
  BuiltBases *-- TileSet2d
  BuiltBasesTest *-- BuiltBases
  BuiltBasesTest *-- MapPosition
  CMixedHeightMapFactory *-- TReference
  CSRTTransform *-- CQuaternion
  CatalogCategories "1" *-- "many" CatalogCategory : list
  CatalogCategories o-- GLWindow
  CatalogCategory *-- Proce55ors
  CatalogCategory *-- ScreenPosition
  CatalogCategory o-- CatalogIcon
  CatalogCategory o-- GLWindow
  CatalogCategory o-- Proce55or
  CatalogCategoryHandle o-- CatalogCategory
  CatalogCategoryHandles "1" *-- "many" CatalogCategoryHandle : list
  CatalogCategoryTitles o-- GLWindow
  CatalogGridSettings o-- TexFont
  CatalogIcon o-- PersonalizeButton
  CatalogView *-- CatalogCategoryHandles
  CatalogView o-- CatalogCategories
  CatalogView o-- NavArrows
  CelestialFragment o-- PlanetProfile
  CelestialFragmentHandle o-- CelestialFragment
  CelestialFragmentHandles "1" *-- "many" CelestialFragmentHandle : list
  CelestialFragments "1" *-- "many" CelestialFragment : list
  CelestialInstanceHandles "1" *-- "many" CelestialInstanceHandle : list
  ClassicPlanetSurface *-- FireAndForgetLimitedWrappingProce55Viewer2d
  ClassicPlanetSurface *-- LandfallEnvironment
  ClassicPlanetSurface *-- LithoRegions
  ClassicPlanetSurface *-- RegionMapMaker
  ClassicPlanetSurface *-- Sunlamps
  ClassicPlanetSurface o-- ClassicPlanetSurfaceProfile
  ClassicPlanetSurface o-- FBOColor
  ClassicPlanetSurfaceProfile *-- Sunlamps
  ClassicPlanetSurfaceProfileHandle o-- ClassicPlanetSurfaceProfile
  ClassicPlanetSurfaceProfileHandles "1" *-- "many" ClassicPlanetSurfaceProfileHandle : list
  ClassicPlanetSurfaceProfiles "1" *-- "many" ClassicPlanetSurfaceProfile : list
  EnterBaseButton o-- Planet
  EnterBaseButton o-- SolarSystem
  GLSLShader <|-- BrickShader
  GLWindow <|-- AtlasTileEditor
  GLWindow <|-- BlendExplorer
  GLWindow <|-- CatalogView
  LightManager2d <|-- BuiltBasesLightManager2d
  LimitedProce55Viewer2d <|-- BasesOverlay
  LimitedProce55Viewer2d <|-- SpaceBuildMenu
  LimitedProce55Viewer2d <|-- SpaceBuiltBasesOverlay
  NavArrows *-- Proce55ors
  NavArrows o-- GLWindow
  NavArrows o-- NavButton
  NavButton *-- t
  Proce55or <|-- CatalogIcon
  Proce55or <|-- NavButton
  Proce55or <|-- PersonalizeButton
  SpaceBuildMenu o-- StrutRGBPal
  SpaceBuildMenu o-- StrutSelector
  SpaceBuiltBasesOverlay o-- BuiltBases
  StrutRGBPal o-- StrutSelector
  fx_CoolRGBPal3f <|-- StrutRGBPal
  fx_IconSelect <|-- StrutSelector
  fx_UglyButton <|-- EnterBaseButton
```

## Not in project (part 2 of 6)
63 classes from CNoise.h, CObject.h, CTexture.h, CTimerTask.h, Commodity.h, DI_Interface.h, DTLine.h, DTPoint.h, DeathPanel.h, Driftwood.h, EmissionPoint.h, GLWindowTemplate.h, GameDereference.h, GameNotifier.h, GameObject.h, GameWorldQuery.h, HQ2xShader.h, corona.h, coronaDebug.h, fx_Jet.h, fx_Model2d.h, fx_Snake.h, gif_lib.h, gif_lib_private.h.

```mermaid
classDiagram
  direction LR
  namespace file_CNoise_h {
    class CFractal
    class CNoise
    class CRandom
    class CRandomLCG
    class CRandomR250
    class CSeededNoise
  }
  namespace file_CObject_h {
    class CObjectBase
    class CObjectType
    class TObjectType
  }
  namespace file_CTexture_h {
    class CTexture
    class CTextureArray
  }
  class CTimerTask
  namespace file_Commodity_h {
    class Commodities
    class Commodity
    class CommodityHandle
    class CommodityHandles
    class CommodityRatio
    class CommodityRatioHandle
    class CommodityRatioHandles
    class CommodityRatios
  }
  namespace file_DI_Interface_h {
    class DI_Interface
    class KEY
    class KeyList
  }
  class CDTLine
  class CDTPoint
  class DeathPanel
  namespace file_Driftwood_h {
    class Driftwood
    class DriftwoodTest
  }
  namespace file_EmissionPoint_h {
    class EmissionPoint
    class EmissionPointHandle
    class EmissionPointHandles
    class EmissionPoints
  }
  class GLWindowTemplate
  class GameDereference
  namespace file_GameNotifier_h {
    class GameNotification
    class GameNotificationHandle
    class GameNotificationHandles
    class GameNotifications
    class GameNotifier
  }
  namespace file_GameObject_h {
    class GameObject
    class GameObjectHandle
    class GameObjectHandles
    class GameObjects
    class SpritePivot
  }
  namespace file_GameWorldQuery_h {
    class GameWorldDatabase
    class GameWorldQuery
  }
  class HQ2xShader
  namespace file_corona_h {
    class DLLImplementation
    class DLLInterface
    class File
    class FileFormatDesc
    class Image
  }
  namespace file_coronaDebug_h {
    class Guard
    class Log
  }
  class fx_Jet
  class fx_Model2d
  class fx_Snake
  namespace file_gif_lib_h {
    class ColorMapObject
    class GifColorType
    class GifFileType
    class GifImageDesc
    class SavedImage
  }
  class GifFilePrivateType
  class Box
  style Box fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class CAutoRefCounter
  style CAutoRefCounter fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class CKernelTask
  style CKernelTask fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class CManualRefCounter
  style CManualRefCounter fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class CollisionProfile
  style CollisionProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Display
  style Display fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FAFProce55or
  style FAFProce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FarWorldStorageHandles
  style FarWorldStorageHandles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FireAndForgetLimitedWrappingProce55Viewer2d
  style FireAndForgetLimitedWrappingProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLTransform
  style GLTransform fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateLighting
  style ImmediateLighting fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Interface
  style Interface fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ItemContentTree
  style ItemContentTree fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Matters
  style Matters fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Mulligan
  style Mulligan fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Munition
  style Munition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MunitionHandles
  style MunitionHandles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PlanetProfile
  style PlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PlanetProfileHandles
  style PlanetProfileHandles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScriptSections
  style ScriptSections fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Skills
  style Skills fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Stats
  style Stats fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TAutoSingleton
  style TAutoSingleton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TReference
  style TReference fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TSingleton
  style TSingleton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Thing
  style Thing fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ThingHandles
  style ThingHandles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Variable
  style Variable fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_MoneyCounter
  style fx_MoneyCounter fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Teletype
  style fx_Teletype fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<LinkedList>> Commodities
  <<ListItem>> Commodity
  <<Handle>> CommodityHandle
  <<LinkedList>> CommodityHandles
  <<ListItem>> CommodityRatio
  <<Handle>> CommodityRatioHandle
  <<LinkedList>> CommodityRatioHandles
  <<LinkedList>> CommodityRatios
  <<ListItem>> EmissionPoint
  <<Handle>> EmissionPointHandle
  <<LinkedList>> EmissionPointHandles
  <<LinkedList>> EmissionPoints
  <<ListItem>> GameNotification
  <<Handle>> GameNotificationHandle
  <<LinkedList>> GameNotificationHandles
  <<LinkedList>> GameNotifications
  <<Handle>> GameObjectHandle
  <<LinkedList>> GameObjectHandles
  <<LinkedList>> GameObjects
  <<ListItem>> KEY
  <<LinkedList>> KeyList
  CAutoRefCounter <|-- CObjectBase
  CDTLine *-- CDTPoint
  CKernelTask <|-- CTimerTask
  CManualRefCounter <|-- CObjectType
  CNoise <|-- CFractal
  CObjectBase *-- CObjectType
  CObjectBase *-- TReference
  CObjectType *-- TReference
  CObjectType <|-- TObjectType
  CTexture <|-- CTextureArray
  ColorMapObject o-- GifColorType
  Commodities "1" *-- "many" Commodity : list
  CommodityHandle o-- Commodity
  CommodityHandles "1" *-- "many" CommodityHandle : list
  CommodityRatio o-- Commodity
  CommodityRatioHandle o-- CommodityRatio
  CommodityRatioHandles "1" *-- "many" CommodityRatioHandle : list
  CommodityRatios "1" *-- "many" CommodityRatio : list
  DI_Interface o-- Display
  DLLInterface <|-- File
  DLLInterface <|-- Image
  DeathPanel *-- Presentation
  DeathPanel *-- fx_Teletype
  DeathPanel o-- FBOColor
  Driftwood *-- ImmediateLighting
  Driftwood *-- LookAtPerspective
  Driftwood *-- Matters
  Driftwood o-- Variable
  EmissionPoint *-- Mulligan
  EmissionPoint o-- Film
  EmissionPointHandle o-- EmissionPoint
  EmissionPointHandles "1" *-- "many" EmissionPointHandle : list
  EmissionPoints "1" *-- "many" EmissionPoint : list
  FAFProce55or <|-- Driftwood
  FireAndForgetLimitedWrappingProce55Viewer2d <|-- DriftwoodTest
  GLSLShader <|-- HQ2xShader
  GLWindow <|-- DeathPanel
  GLWindow <|-- GLWindowTemplate
  GameDereference *-- CommodityHandles
  GameDereference *-- MunitionHandles
  GameDereference *-- PlanetProfileHandles
  GameDereference *-- ThingHandles
  GameDereference o-- Commodity
  GameDereference o-- Munition
  GameDereference o-- PlanetProfile
  GameDereference o-- Thing
  GameNotification *-- fx_MoneyCounter
  GameNotificationHandle o-- GameNotification
  GameNotificationHandles "1" *-- "many" GameNotificationHandle : list
  GameNotifications "1" *-- "many" GameNotification : list
  GameNotifier *-- GameNotification
  GameNotifier *-- GameNotifications
  GameObject *-- Box
  GameObject *-- CollisionProfile
  GameObject *-- GLTransform
  GameObject *-- ItemContentTree
  GameObject *-- ScriptSections
  GameObject *-- Skills
  GameObject *-- Stats
  GameObjectHandle o-- GameObject
  GameObjectHandles "1" *-- "many" GameObjectHandle : list
  GameObjects "1" *-- "many" GameObject : list
  GameWorldDatabase *-- FarWorldStorageHandles
  GameWorldDatabase *-- Proce55ors
  GifFileType *-- GifImageDesc
  GifFileType o-- ColorMapObject
  GifFileType o-- SavedImage
  GifImageDesc o-- ColorMapObject
  Interface <|-- DLLImplementation
  Proce55or <|-- GameObject
  Proce55or <|-- fx_Model2d
  Proce55or <|-- fx_Snake
  SavedImage *-- GifImageDesc
  TAutoSingleton <|-- TObjectType
  TSingleton <|-- CTimerTask
```

## Not in project (part 3 of 6)
68 classes from ImageCollage.h, ImageProcessingStack.h, ImageSlideShow.h, Integrator.h, ItemContentTree.h, LandfallEnvironment.h, Lithosphere.h, LoadGamePanel.h, LocationEnviron.h, Login.h, Map.h, MapTile.h, MaterialBrowser.h, Model2d.h, MultiVehicleRenderTest.h.

```mermaid
classDiagram
  direction LR
  namespace file_ImageCollage_h {
    class CollageCanvas
    class CollageCanvasImagePlacement
    class CollageCanvasImagePlacements
    class CollageCanvasTextGlyph
    class CollageCanvasTextGlyphs
    class CollagePalette
    class CollagePaletteItem
    class CollagePaletteItems
    class ImageCollageTest
  }
  namespace file_ImageProcessingStack_h {
    class ImageProcessLayer
    class ImageProcessingStack
  }
  namespace file_ImageSlideShow_h {
    class ImageSlide
    class ImageSlideShow
    class ImageSlides
  }
  class Integrator
  namespace file_ItemContentTree_h {
    class ItemContentNode
    class ItemContentNodeHandle
    class ItemContentNodeHandles
    class ItemContentTree
    class ItemContentTreeHandle
    class ItemContentTreeHandles
  }
  class LandfallEnvironment
  namespace file_Lithosphere_h {
    class LithoRegion
    class LithoRegions
  }
  class LoadGamePanel
  namespace file_LocationEnviron_h {
    class LocationEnviron
    class LocationEnvironHandle
    class LocationEnvironHandles
    class LocationEnvirons
  }
  namespace file_Login_h {
    class CharacterList
    class CharacterSelect
    class DeferredHUDLoader
    class HomeworldSelect
    class NewCharacter
    class NewCharacterButton
    class NewCharacterNameBox
    class NewCharacterSubmitButton
    class NewPlayerProfile
    class NewPlayerProfileButton
    class NewPlayerProfileDoneButton
    class NewPlayerProfilePassword
    class NewPlayerProfileUsername
    class OldPlayerProfile
    class OldPlayerProfileDoneButton
    class OldPlayerProfilePassword
    class PlayerProfileList
    class PlayerProfileSelect
    class RadioTypeSelect
  }
  namespace file_Map_h {
    class Map
    class MapHandles
    class ZonedMaps
  }
  namespace file_MapTile_h {
    class MapTile
    class MapTileHandle
    class MapTileHandles
    class MapTiles
    class MapTileset
    class MapTilesetHandle
    class MapTilesetHandles
    class MapTilesets
  }
  class MaterialBrowser
  namespace file_Model2d_h {
    class ArticulatingJointToggle
    class HorizJointToggle
    class LightTypeSelect
    class Model2d
    class TechColorChanger
    class TechTypeSelect
    class VerticalJointToggle
  }
  class MultiVehicleRenderTest
  class AtlasTile
  style AtlasTile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class AtlasTileset
  style AtlasTileset fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class CPUImage
  style CPUImage fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Cartesians
  style Cartesians fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ClassicPlanetProfile
  style ClassicPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ClassicPlanetSurfaceProfile
  style ClassicPlanetSurfaceProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ColorGear
  style ColorGear fill:#e6e6e6,stroke:#9a9a9a,color:#555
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
  class ForeverWrappingQuadLayers
  style ForeverWrappingQuadLayers fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ForeverWrappingTiledFilm
  style ForeverWrappingTiledFilm fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ForeverWrappingTiledFilms
  style ForeverWrappingTiledFilms fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLTransform
  style GLTransform fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GameOptionsEditor
  style GameOptionsEditor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateModel
  style ImmediateModel fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LimitedProce55Viewer2d
  style LimitedProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LoadingSequence
  style LoadingSequence fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Magnetosphere
  style Magnetosphere fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Matter
  style Matter fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Matters
  style Matters fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MoveableWindowManager
  style MoveableWindowManager fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Player
  style Player fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55Viewer2d
  style Proce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScreenPosition
  style ScreenPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SolarSystem
  style SolarSystem fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Substance
  style Substance fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVNT
  style VBOStaticVNT fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class WaterAndGroundProfile
  style WaterAndGroundProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolRGBAPal4f
  style fx_CoolRGBAPal4f fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolToggle
  style fx_CoolToggle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_IconSelect
  style fx_IconSelect fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_List
  style fx_List fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Teletype
  style fx_Teletype fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyButton
  style fx_UglyButton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyTextBox
  style fx_UglyTextBox fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class mPolygon
  style mPolygon fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class matrix2d
  style matrix2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> CollageCanvasImagePlacement
  <<LinkedList>> CollageCanvasImagePlacements
  <<ListItem>> CollageCanvasTextGlyph
  <<LinkedList>> CollageCanvasTextGlyphs
  <<ListItem>> CollagePaletteItem
  <<LinkedList>> CollagePaletteItems
  <<ListItem>> ImageProcessLayer
  <<LinkedList>> ImageProcessingStack
  <<ListItem>> ImageSlide
  <<LinkedList>> ImageSlides
  <<ListItem>> ItemContentNode
  <<Handle>> ItemContentNodeHandle
  <<LinkedList>> ItemContentNodeHandles
  <<LinkedList>> ItemContentTree
  <<Handle>> ItemContentTreeHandle
  <<LinkedList>> ItemContentTreeHandles
  <<ListItem>> LithoRegion
  <<LinkedList>> LithoRegions
  <<ListItem>> LocationEnviron
  <<Handle>> LocationEnvironHandle
  <<LinkedList>> LocationEnvironHandles
  <<LinkedList>> LocationEnvirons
  <<ListItem>> Map
  <<LinkedList>> MapHandles
  <<ListItem>> MapTile
  <<Handle>> MapTileHandle
  <<LinkedList>> MapTileHandles
  <<LinkedList>> MapTiles
  <<ListItem>> MapTileset
  <<Handle>> MapTilesetHandle
  <<LinkedList>> MapTilesetHandles
  <<LinkedList>> MapTilesets
  <<ListItem>> ZonedMaps
  CharacterSelect o-- CharacterList
  CharacterSelect o-- NewCharacter
  CharacterSelect o-- NewCharacterButton
  CollageCanvas *-- CollageCanvasImagePlacements
  CollageCanvas *-- CollageCanvasTextGlyphs
  CollageCanvas *-- ImageProcessingStack
  CollageCanvas o-- CollageCanvasImagePlacement
  CollageCanvas o-- CollagePalette
  CollageCanvas o-- FBOColorDepth
  CollageCanvasImagePlacement *-- ImmediateModel
  CollageCanvasImagePlacement o-- CollagePaletteItem
  CollageCanvasImagePlacement o-- mPolygon
  CollageCanvasImagePlacements "1" *-- "many" CollageCanvasImagePlacement : list
  CollageCanvasTextGlyph *-- GLTransform
  CollageCanvasTextGlyph *-- ImmediateModel
  CollageCanvasTextGlyph *-- VBOStaticVNT
  CollageCanvasTextGlyphs *-- ImmediateModel
  CollageCanvasTextGlyphs o-- mPolygon
  CollagePalette *-- CollagePaletteItems
  CollagePalette o-- CollageCanvas
  CollagePalette o-- CollagePaletteItem
  CollagePaletteItem *-- ScreenPosition
  CollagePaletteItems "1" *-- "many" CollagePaletteItem : list
  DeferredHUDLoader o-- SolarSystem
  GLWindow <|-- ImageCollageTest
  GLWindow <|-- MaterialBrowser
  GLWindow <|-- Model2d
  ImageCollageTest *-- CollageCanvas
  ImageCollageTest *-- CollagePalette
  ImageCollageTest *-- VBOStaticVNT
  ImageProcessLayer *-- GLTransform
  ImageProcessingStack "1" *-- "many" ImageProcessLayer : list
  ImageProcessingStack o-- CPUImage
  ImageSlide *-- Delay
  ImageSlideShow *-- Delay
  ImageSlideShow *-- ImageSlides
  ImageSlideShow o-- ImageSlide
  ImageSlides "1" *-- "many" ImageSlide : list
  ItemContentNodeHandle o-- ItemContentNode
  ItemContentNodeHandles "1" *-- "many" ItemContentNodeHandle : list
  ItemContentTree "1" *-- "many" ItemContentNode : list
  ItemContentTreeHandle o-- ItemContentTree
  ItemContentTreeHandles "1" *-- "many" ItemContentTreeHandle : list
  LandfallEnvironment *-- ColorGear
  LandfallEnvironment *-- ForeverWrappingTiledFilms
  LandfallEnvironment *-- Magnetosphere
  LandfallEnvironment o-- ClassicPlanetSurfaceProfile
  LandfallEnvironment o-- ForeverWrappingTiledFilm
  LimitedProce55Viewer2d <|-- MultiVehicleRenderTest
  LithoRegion *-- ForeverWrappingQuadLayers
  LithoRegion o-- ClassicPlanetSurfaceProfile
  LithoRegion o-- FBOColor
  LithoRegions "1" *-- "many" LithoRegion : list
  LithoRegions o-- ClassicPlanetSurfaceProfile
  LoadGamePanel *-- Delay
  LoadGamePanel *-- fx_Teletype
  LoadGamePanel o-- GLWindow
  LoadGamePanel o-- GameOptionsEditor
  LoadGamePanel o-- Player
  LoadingSequence <|-- DeferredHUDLoader
  LocationEnviron *-- ClassicPlanetProfile
  LocationEnviron *-- ElectronCloudsProfile
  LocationEnviron *-- EmissionCloudsProfile
  LocationEnviron *-- WaterAndGroundProfile
  LocationEnvironHandle o-- LocationEnviron
  LocationEnvironHandles "1" *-- "many" LocationEnvironHandle : list
  LocationEnvirons "1" *-- "many" LocationEnviron : list
  MapTile *-- Cartesians
  MapTile o-- AtlasTile
  MapTile o-- AtlasTileset
  MapTileHandle o-- MapTile
  MapTileHandles "1" *-- "many" MapTileHandle : list
  MapTiles "1" *-- "many" MapTile : list
  MapTileset *-- MapTiles
  MapTilesetHandle o-- MapTileset
  MapTilesetHandles "1" *-- "many" MapTilesetHandle : list
  MapTilesets "1" *-- "many" MapTileset : list
  MaterialBrowser o-- Substance
  Model2d *-- LookAtPerspective
  Model2d o-- Matter
  Model2d o-- Matters
  Model2d o-- TechTypeSelect
  MoveableWindowManager <|-- LoadGamePanel
  NewCharacter o-- HomeworldSelect
  NewCharacter o-- NewCharacterNameBox
  NewCharacter o-- NewCharacterSubmitButton
  NewCharacter o-- RadioTypeSelect
  NewPlayerProfile o-- NewPlayerProfileDoneButton
  NewPlayerProfile o-- NewPlayerProfilePassword
  NewPlayerProfile o-- NewPlayerProfileUsername
  NewPlayerProfileButton o-- NewPlayerProfile
  NewPlayerProfileDoneButton o-- NewPlayerProfile
  NewPlayerProfileDoneButton o-- NewPlayerProfilePassword
  NewPlayerProfileDoneButton o-- NewPlayerProfileUsername
  NewPlayerProfilePassword o-- fx_UglyButton
  NewPlayerProfileUsername o-- fx_UglyTextBox
  OldPlayerProfile o-- OldPlayerProfilePassword
  OldPlayerProfileDoneButton o-- OldPlayerProfile
  OldPlayerProfileDoneButton o-- OldPlayerProfilePassword
  OldPlayerProfilePassword o-- fx_UglyButton
  PlayerProfileSelect o-- NewPlayerProfile
  Proce55Viewer2d <|-- CharacterSelect
  Proce55Viewer2d <|-- NewCharacter
  Proce55Viewer2d <|-- NewPlayerProfile
  Proce55Viewer2d <|-- OldPlayerProfile
  Proce55Viewer2d <|-- PlayerProfileSelect
  Proce55or <|-- CollageCanvas
  Proce55or <|-- CollagePalette
  Proce55or <|-- ImageSlideShow
  ZonedMaps *-- matrix2d
  fx_CoolRGBAPal4f <|-- TechColorChanger
  fx_CoolToggle <|-- ArticulatingJointToggle
  fx_CoolToggle <|-- HorizJointToggle
  fx_CoolToggle <|-- LightTypeSelect
  fx_CoolToggle <|-- VerticalJointToggle
  fx_IconSelect <|-- HomeworldSelect
  fx_IconSelect <|-- RadioTypeSelect
  fx_IconSelect <|-- TechTypeSelect
  fx_List <|-- CharacterList
  fx_List <|-- PlayerProfileList
  fx_UglyButton <|-- NewCharacterButton
  fx_UglyButton <|-- NewCharacterSubmitButton
  fx_UglyButton <|-- NewPlayerProfileButton
  fx_UglyButton <|-- NewPlayerProfileDoneButton
  fx_UglyButton <|-- OldPlayerProfileDoneButton
  fx_UglyTextBox <|-- NewCharacterNameBox
  fx_UglyTextBox <|-- NewPlayerProfilePassword
  fx_UglyTextBox <|-- NewPlayerProfileUsername
  fx_UglyTextBox <|-- OldPlayerProfilePassword
```

## Not in project (part 4 of 6)
68 classes from Munition.h, Nature.h, NewVBO.h, NormalMapTest2.h, NormalMapTest3.h, NormalMapTest4.h, Notifier.h, Overtalk.h, Overtalker.h, P2PNetwork.h, PagedLithophaneTool.h, Palette.h, PeriodicTableOverlay.h, PhysVector3D.h, PlanetProfile.h, PolyLine.h, QMap.h, QMapViewer.h, QuadrantViewer.h, Quest.h, RMDF.h, RegionMapMaker.h, Render2dTest.h, SAI2xShader.h.

```mermaid
classDiagram
  direction LR
  namespace file_Munition_h {
    class Munition
    class MunitionHandle
    class MunitionHandles
    class Munitions
    class Projectile
    class ProjectileHandle
    class ProjectileHandles
    class Projectiles
  }
  namespace file_Nature_h {
    class NE_Outerspace
    class NE_Planet
    class NaturalEvent
    class Nature
    class ParticleBinding
    class ParticleBindings
  }
  class NewVBO
  class NormalMapTest2
  class NormalMapTest3
  class NormalMapTest4
  namespace file_Notifier_h {
    class Notifier
    class NotifierMessage
    class NotifierMessages
    class StackedNotifier
  }
  namespace file_Overtalk_h {
    class Overtalk
    class OvertalkBeat
    class OvertalkBeatHandle
    class OvertalkBeatHandles
    class OvertalkBeats
    class OvertalkHandle
    class OvertalkHandles
    class Overtalks
  }
  namespace file_Overtalker_h {
    class Overtalker
    class OvertalkerHandle
    class OvertalkerHandles
    class Overtalkers
  }
  class P2PNetwork
  class PagedLithophaneTool
  namespace file_Palette_h {
    class ColorHandle
    class Palette
  }
  namespace file_PeriodicTableOverlay_h {
    class CompoundCard
    class ElementCard
    class PeriodicTableOverlay
  }
  namespace file_PhysVector3D_h {
    class PhysVector3D
    class PhysVector3Ds
  }
  namespace file_PlanetProfile_h {
    class PlanetProfile
    class PlanetProfileHandle
    class PlanetProfileHandles
    class PlanetProfiles
  }
  class PolyLine
  namespace file_QMap_h {
    class QMap
    class QMapHandle
    class QMapHandles
    class QMapMarker
    class QMapMarkerHandle
    class QMapMarkerHandles
    class QMapMarkers
    class QMaps
  }
  class QMapViewer
  namespace file_QuadrantViewer_h {
    class QuadrantViewer
    class QuadrantViewerScreen
  }
  namespace file_Quest_h {
    class Quest
    class QuestHandle
    class QuestHandles
    class Quests
  }
  class RMDF
  class RegionMapMaker
  class Render2dTest
  namespace file_SAI2xShader_h {
    class SAI2x2Shader
    class SAI2xShader
  }
  class AccretionProfile
  style AccretionProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class AtmosphericPlanetProfile
  style AtmosphericPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ClassicPlanetSurfaceProfile
  style ClassicPlanetSurfaceProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class CompositeImage
  style CompositeImage fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Cube3d
  style Cube3d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Delay
  style Delay fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Earthlike2Profile
  style Earthlike2Profile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class EarthlikeProfile
  style EarthlikeProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ElectroPlanetProfile
  style ElectroPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColorDepthStencil
  style FBOColorDepthStencil fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FlaringStarProfile
  style FlaringStarProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GameObject
  style GameObject fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateLighting
  style ImmediateLighting fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateModel
  style ImmediateModel fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LayerCombinerProfile
  style LayerCombinerProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LithoRegions
  style LithoRegions fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LunarPlanetProfile
  style LunarPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Mulligan
  style Mulligan fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class OrderedProce55Viewer
  style OrderedProce55Viewer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PagedLithophane
  style PagedLithophane fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Particle
  style Particle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ParticleSystem
  style ParticleSystem fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PlayerPortrait
  style PlayerPortrait fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PolygonList
  style PolygonList fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PortraitPaperdoll
  style PortraitPaperdoll fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55Viewer2d
  style Proce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class QuadGridVBO
  style QuadGridVBO fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class RingedJovian2Profile
  style RingedJovian2Profile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class RingedJovianProfile
  style RingedJovianProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SolarSystem
  style SolarSystem fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SoundEffect
  style SoundEffect fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SystemViewers
  style SystemViewers fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexturedPlanetProfile
  style TexturedPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ToonTroidProfile
  style ToonTroidProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TweenBeamProfile
  style TweenBeamProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVNT
  style VBOStaticVNT fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVNTTanBi
  style VBOStaticVNTTanBi fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<Handle>> ColorHandle
  <<ListItem>> Munition
  <<Handle>> MunitionHandle
  <<LinkedList>> MunitionHandles
  <<LinkedList>> Munitions
  <<ListItem>> NE_Outerspace
  <<ListItem>> NE_Planet
  <<ListItem>> NaturalEvent
  <<LinkedList>> Nature
  <<ListItem>> NotifierMessage
  <<LinkedList>> NotifierMessages
  <<ListItem>> Overtalk
  <<ListItem>> OvertalkBeat
  <<Handle>> OvertalkBeatHandle
  <<LinkedList>> OvertalkBeatHandles
  <<LinkedList>> OvertalkBeats
  <<Handle>> OvertalkHandle
  <<LinkedList>> OvertalkHandles
  <<ListItem>> Overtalker
  <<Handle>> OvertalkerHandle
  <<LinkedList>> OvertalkerHandles
  <<LinkedList>> Overtalkers
  <<LinkedList>> Overtalks
  <<LinkedList>> Palette
  <<ListItem>> ParticleBinding
  <<LinkedList>> ParticleBindings
  <<LinkedList>> PhysVector3D
  <<LinkedList>> PhysVector3Ds
  <<ListItem>> PlanetProfile
  <<Handle>> PlanetProfileHandle
  <<LinkedList>> PlanetProfileHandles
  <<LinkedList>> PlanetProfiles
  <<Handle>> ProjectileHandle
  <<LinkedList>> ProjectileHandles
  <<LinkedList>> Projectiles
  <<ListItem>> QMap
  <<Handle>> QMapHandle
  <<LinkedList>> QMapHandles
  <<ListItem>> QMapMarker
  <<Handle>> QMapMarkerHandle
  <<LinkedList>> QMapMarkerHandles
  <<LinkedList>> QMapMarkers
  <<LinkedList>> QMaps
  <<ListItem>> Quest
  <<Handle>> QuestHandle
  <<LinkedList>> QuestHandles
  <<LinkedList>> Quests
  GLSLShader <|-- SAI2x2Shader
  GLSLShader <|-- SAI2xShader
  GLWindow <|-- NormalMapTest2
  GLWindow <|-- NormalMapTest3
  GLWindow <|-- NormalMapTest4
  GLWindow <|-- Notifier
  GLWindow <|-- PagedLithophaneTool
  GLWindow <|-- QMapViewer
  GLWindow <|-- Render2dTest
  GameObject <|-- Projectile
  Munition *-- LayerCombinerProfile
  Munition *-- Mulligan
  Munition *-- SoundEffect
  Munition *-- TweenBeamProfile
  MunitionHandle o-- Munition
  MunitionHandles "1" *-- "many" MunitionHandle : list
  Munitions "1" *-- "many" Munition : list
  NaturalEvent *-- ParticleBindings
  NaturalEvent *-- ParticleSystem
  NaturalEvent <|-- NE_Outerspace
  NaturalEvent <|-- NE_Planet
  NormalMapTest2 *-- ImmediateModel
  NormalMapTest2 *-- VBOStaticVNT
  NormalMapTest3 *-- ImmediateLighting
  NormalMapTest3 *-- ImmediateModel
  NormalMapTest3 *-- LookAtPerspective
  NormalMapTest3 *-- VBOStaticVNTTanBi
  NormalMapTest3 o-- QuadGridVBO
  NormalMapTest4 *-- ImmediateLighting
  NormalMapTest4 *-- ImmediateModel
  NormalMapTest4 *-- LookAtPerspective
  NormalMapTest4 *-- VBOStaticVNTTanBi
  NormalMapTest4 o-- QuadGridVBO
  Notifier *-- NotifierMessages
  Notifier <|-- StackedNotifier
  NotifierMessage *-- CompositeImage
  NotifierMessages "1" *-- "many" NotifierMessage : list
  OrderedProce55Viewer <|-- PeriodicTableOverlay
  Overtalk *-- OvertalkBeats
  OvertalkBeat *-- SoundEffect
  OvertalkBeat o-- Film
  OvertalkBeatHandle o-- OvertalkBeat
  OvertalkBeatHandles "1" *-- "many" OvertalkBeatHandle : list
  OvertalkBeats "1" *-- "many" OvertalkBeat : list
  OvertalkHandle o-- Overtalk
  OvertalkHandles "1" *-- "many" OvertalkHandle : list
  Overtalker *-- Delay
  Overtalker *-- PlayerPortrait
  Overtalker *-- PortraitPaperdoll
  Overtalker o-- GLWindow
  Overtalker o-- Overtalk
  Overtalker o-- OvertalkBeat
  OvertalkerHandle o-- Overtalker
  OvertalkerHandles "1" *-- "many" OvertalkerHandle : list
  Overtalkers "1" *-- "many" Overtalker : list
  Overtalks "1" *-- "many" Overtalk : list
  PagedLithophaneTool *-- Cube3d
  PagedLithophaneTool *-- ImmediateLighting
  PagedLithophaneTool *-- LookAtPerspective
  PagedLithophaneTool *-- PagedLithophane
  PagedLithophaneTool *-- PolygonList
  PagedLithophaneTool o-- GLWindow
  ParticleBinding o-- Particle
  PlanetProfile *-- AccretionProfile
  PlanetProfile *-- AtmosphericPlanetProfile
  PlanetProfile *-- Earthlike2Profile
  PlanetProfile *-- EarthlikeProfile
  PlanetProfile *-- ElectroPlanetProfile
  PlanetProfile *-- FlaringStarProfile
  PlanetProfile *-- LunarPlanetProfile
  PlanetProfile *-- RingedJovian2Profile
  PlanetProfile *-- RingedJovianProfile
  PlanetProfile *-- TexturedPlanetProfile
  PlanetProfile *-- ToonTroidProfile
  PlanetProfile o-- FBOColor
  PlanetProfileHandle o-- PlanetProfile
  PlanetProfileHandles "1" *-- "many" PlanetProfileHandle : list
  PlanetProfiles "1" *-- "many" PlanetProfile : list
  Presentation <|-- QuadrantViewerScreen
  Proce55Viewer2d <|-- QuadrantViewer
  Proce55or <|-- CompoundCard
  Proce55or <|-- ElementCard
  Projectile o-- GameObject
  Projectile o-- Munition
  ProjectileHandle o-- Projectile
  ProjectileHandles "1" *-- "many" ProjectileHandle : list
  Projectiles "1" *-- "many" Projectile : list
  QMap *-- QMapMarkers
  QMapHandle o-- QMap
  QMapHandles "1" *-- "many" QMapHandle : list
  QMapMarker *-- SoundEffect
  QMapMarker o-- Film
  QMapMarkerHandle o-- QMapMarker
  QMapMarkerHandles "1" *-- "many" QMapMarkerHandle : list
  QMapMarkers "1" *-- "many" QMapMarker : list
  QMapViewer *-- Presentation
  QMapViewer o-- FBOColor
  QMapViewer o-- GLWindow
  QMapViewer o-- QMap
  QMaps "1" *-- "many" QMap : list
  QuadrantViewer *-- SystemViewers
  QuadrantViewer o-- GLWindow
  QuadrantViewer o-- SolarSystem
  QuestHandle o-- Quest
  QuestHandles "1" *-- "many" QuestHandle : list
  Quests "1" *-- "many" Quest : list
  RegionMapMaker o-- ClassicPlanetSurfaceProfile
  RegionMapMaker o-- FBOColor
  RegionMapMaker o-- LithoRegions
  Render2dTest *-- ImmediateModel
  Render2dTest o-- FBOColorDepthStencil
```

## Not in project (part 5 of 6)
70 classes from STLAnimation.h, ScriptSection.h, SharpenShader.h, Sphere2Shader.h, SphereShader.h, StarSystemNavigation.h, Stats.h, Stratosphere.h, Sunlamps.h, SystemViewer.h, TTF_old.h, Thing.h, Trooper.h, TrueType.h, Turret.h, USB.h.

```mermaid
classDiagram
  direction LR
  namespace file_STLAnimation_h {
    class STLAnimation
    class STLAnimations
  }
  namespace file_ScriptSection_h {
    class NamedScript
    class NamedScriptHandle
    class NamedScriptHandles
    class NamedScripts
    class ScriptBreakdown
    class ScriptLine
    class ScriptLineHandle
    class ScriptLineHandles
    class ScriptLines
    class ScriptSection
    class ScriptSectionHandle
    class ScriptSectionHandles
    class ScriptSections
  }
  class SharpenShader
  class Sphere2Shader
  class SphereShader
  class StarSystemNavigation
  namespace file_Stats_h {
    class Skill
    class SkillHandle
    class SkillHandles
    class SkillRequirement
    class SkillRequirementHandle
    class SkillRequirementHandles
    class SkillRequirements
    class Skills
    class Stat
    class StatHandle
    class StatHandles
    class StatRange
    class StatRangeHandle
    class StatRangeHandles
    class StatRanges
    class Stats
  }
  namespace file_Stratosphere_h {
    class Magnetosphere
    class Stratosphere
  }
  namespace file_Sunlamps_h {
    class Sunlamps
    class SunlampsHandle
    class SunlampsHandles
    class Sunlampses
  }
  namespace file_SystemViewer_h {
    class SystemViewer
    class SystemViewerHandle
    class SystemViewers
  }
  class MeshVertex
  namespace file_Thing_h {
    class Thing
    class ThingHandle
    class ThingHandles
    class Things
  }
  namespace file_Trooper_h {
    class Trooper
    class TrooperHandle
    class TrooperHandles
    class Troopers
  }
  namespace file_TrueType_h {
    class Calligrapher
    class Span
    class TGAHeader
    class TrueTypeFont
    class TrueTypeFonts
  }
  namespace file_Turret_h {
    class Ammunition
    class MuzzleFlash
    class MuzzleFlashes
    class Ordinance
    class Ordinances
    class Turret
    class TurretFiringMode
    class TurretFiringModes
    class TurretProfile
    class Turrets
  }
  namespace file_USB_h {
    class USBDevice
    class USBDevices
  }
  class AtlasTile
  style AtlasTile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class AtlasTileset
  style AtlasTileset fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Cartesians
  style Cartesians fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ForeverWrappingQuadLayers
  style ForeverWrappingQuadLayers fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GyratingLightningTree
  style GyratingLightningTree fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Integers
  style Integers fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LightningCircuit2d
  style LightningCircuit2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LightningSystem2d
  style LightningSystem2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MovingLightningSystem2d
  style MovingLightningSystem2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MovingPoints2d
  style MovingPoints2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class QuadrantViewer
  style QuadrantViewer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class STLFile
  style STLFile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SolarSystem
  style SolarSystem fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SoundEffect
  style SoundEffect fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Sprite
  style Sprite fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TexFont
  style fx_TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyTextBox
  style fx_UglyTextBox fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class vec2f
  style vec2f fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Magnetosphere
  <<ListItem>> MuzzleFlash
  <<LinkedList>> MuzzleFlashes
  <<ListItem>> NamedScript
  <<Handle>> NamedScriptHandle
  <<LinkedList>> NamedScriptHandles
  <<LinkedList>> NamedScripts
  <<ListItem>> Ordinance
  <<LinkedList>> Ordinances
  <<ListItem>> STLAnimation
  <<LinkedList>> STLAnimations
  <<ListItem>> ScriptLine
  <<Handle>> ScriptLineHandle
  <<LinkedList>> ScriptLineHandles
  <<LinkedList>> ScriptLines
  <<ListItem>> ScriptSection
  <<Handle>> ScriptSectionHandle
  <<LinkedList>> ScriptSectionHandles
  <<LinkedList>> ScriptSections
  <<ListItem>> Skill
  <<Handle>> SkillHandle
  <<LinkedList>> SkillHandles
  <<ListItem>> SkillRequirement
  <<Handle>> SkillRequirementHandle
  <<LinkedList>> SkillRequirementHandles
  <<LinkedList>> SkillRequirements
  <<LinkedList>> Skills
  <<ListItem>> Stat
  <<Handle>> StatHandle
  <<LinkedList>> StatHandles
  <<ListItem>> StatRange
  <<Handle>> StatRangeHandle
  <<LinkedList>> StatRangeHandles
  <<LinkedList>> StatRanges
  <<LinkedList>> Stats
  <<ListItem>> Stratosphere
  <<ListItem>> Sunlamps
  <<Handle>> SunlampsHandle
  <<LinkedList>> SunlampsHandles
  <<LinkedList>> Sunlampses
  <<Handle>> SystemViewerHandle
  <<LinkedList>> SystemViewers
  <<ListItem>> Thing
  <<Handle>> ThingHandle
  <<LinkedList>> ThingHandles
  <<LinkedList>> Things
  <<ListItem>> Trooper
  <<Handle>> TrooperHandle
  <<LinkedList>> TrooperHandles
  <<LinkedList>> Troopers
  <<ListItem>> TrueTypeFont
  <<LinkedList>> TrueTypeFonts
  <<ListItem>> Turret
  <<ListItem>> TurretFiringMode
  <<LinkedList>> TurretFiringModes
  <<LinkedList>> Turrets
  <<ListItem>> USBDevice
  <<LinkedList>> USBDevices
  Ammunition o-- Ordinance
  Calligrapher *-- TrueTypeFonts
  GLSLShader <|-- SharpenShader
  GLSLShader <|-- Sphere2Shader
  GLSLShader <|-- SphereShader
  GLWindow <|-- StarSystemNavigation
  Magnetosphere *-- GyratingLightningTree
  Magnetosphere *-- LightningSystem2d
  Magnetosphere *-- MovingLightningSystem2d
  Magnetosphere *-- MovingPoints2d
  Magnetosphere o-- LightningCircuit2d
  MeshVertex *-- vec2f
  MuzzleFlashes "1" *-- "many" MuzzleFlash : list
  NamedScript *-- ScriptSections
  NamedScriptHandle o-- NamedScript
  NamedScriptHandles "1" *-- "many" NamedScriptHandle : list
  NamedScripts "1" *-- "many" NamedScript : list
  Ordinance o-- Sprite
  Ordinances "1" *-- "many" Ordinance : list
  Presentation <|-- SystemViewer
  STLAnimation o-- STLFile
  STLAnimations "1" *-- "many" STLAnimation : list
  ScriptBreakdown *-- ScriptSectionHandles
  ScriptBreakdown o-- ScriptSection
  ScriptBreakdown o-- ScriptSections
  ScriptLineHandle o-- ScriptLine
  ScriptLineHandles "1" *-- "many" ScriptLineHandle : list
  ScriptLines "1" *-- "many" ScriptLine : list
  ScriptSection *-- ScriptLine
  ScriptSection *-- ScriptLines
  ScriptSectionHandle o-- ScriptSection
  ScriptSectionHandles "1" *-- "many" ScriptSectionHandle : list
  ScriptSections "1" *-- "many" ScriptSection : list
  SkillHandle o-- Skill
  SkillHandles "1" *-- "many" SkillHandle : list
  SkillRequirementHandle o-- SkillRequirement
  SkillRequirementHandles "1" *-- "many" SkillRequirementHandle : list
  SkillRequirements "1" *-- "many" SkillRequirement : list
  Skills "1" *-- "many" Skill : list
  StatHandle o-- Stat
  StatHandles "1" *-- "many" StatHandle : list
  StatRangeHandle o-- StatRange
  StatRangeHandles "1" *-- "many" StatRangeHandle : list
  StatRanges "1" *-- "many" StatRange : list
  Stats "1" *-- "many" Stat : list
  Stratosphere *-- ForeverWrappingQuadLayers
  Stratosphere o-- FBOColor
  Sunlamps o-- FBOColor
  SunlampsHandle o-- Sunlamps
  SunlampsHandles "1" *-- "many" SunlampsHandle : list
  Sunlampses "1" *-- "many" Sunlamps : list
  SystemViewer o-- QuadrantViewer
  SystemViewer o-- SolarSystem
  SystemViewer o-- fx_TexFont
  SystemViewer o-- fx_UglyTextBox
  SystemViewerHandle o-- SystemViewer
  SystemViewers "1" *-- "many" SystemViewerHandle : list
  Thing *-- Cartesians
  Thing *-- SoundEffect
  Thing o-- AtlasTile
  Thing o-- AtlasTileset
  Thing o-- Film
  ThingHandle o-- Thing
  ThingHandles "1" *-- "many" ThingHandle : list
  Things "1" *-- "many" Thing : list
  TrooperHandle o-- Trooper
  TrooperHandles "1" *-- "many" TrooperHandle : list
  Troopers "1" *-- "many" Trooper : list
  Turret *-- TurretProfile
  TurretFiringModes "1" *-- "many" TurretFiringMode : list
  TurretProfile *-- Ammunition
  Turrets "1" *-- "many" Turret : list
  USBDevice *-- Integers
  USBDevices "1" *-- "many" USBDevice : list
```

## Not in project (part 6 of 6)
8 classes from UtilitySlot.h, WeaponSlot.h.

```mermaid
classDiagram
  direction LR
  namespace file_UtilitySlot_h {
    class UtilitySlot
    class UtilitySlotHandle
    class UtilitySlotHandles
    class UtilitySlots
  }
  namespace file_WeaponSlot_h {
    class WeaponSlot
    class WeaponSlotHandle
    class WeaponSlotHandles
    class WeaponSlots
  }
  class Delay
  style Delay fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> UtilitySlot
  <<Handle>> UtilitySlotHandle
  <<LinkedList>> UtilitySlotHandles
  <<LinkedList>> UtilitySlots
  <<ListItem>> WeaponSlot
  <<Handle>> WeaponSlotHandle
  <<LinkedList>> WeaponSlotHandles
  <<LinkedList>> WeaponSlots
  UtilitySlot *-- Delay
  UtilitySlotHandle o-- UtilitySlot
  UtilitySlotHandles "1" *-- "many" UtilitySlotHandle : list
  UtilitySlots "1" *-- "many" UtilitySlot : list
  WeaponSlot *-- Delay
  WeaponSlotHandle o-- WeaponSlot
  WeaponSlotHandles "1" *-- "many" WeaponSlotHandle : list
  WeaponSlots "1" *-- "many" WeaponSlot : list
```
