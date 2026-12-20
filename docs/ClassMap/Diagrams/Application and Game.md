---
title: Application and Game diagrams
tags: [class-map, mermaid]
---

# Application and Game: class diagrams

Mermaid class diagrams for the Application and Game subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Application and Game|Open the canvas]] · [[Home|Subsystem map]]

## Application
3 classes from Load.h.

```mermaid
classDiagram
  direction LR
  namespace file_Load_h {
    class MainLoadingSequence
    class MainLoadingSequenceUnthreaded
    class MainSequenceLoadingThread
  }
  class Cartesians
  style Cartesians fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LoadingSequence
  style LoadingSequence fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LoadingSequenceThread
  style LoadingSequenceThread fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ThreadedLoadingSequence
  style ThreadedLoadingSequence fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> MainSequenceLoadingThread
  LoadingSequence <|-- MainLoadingSequenceUnthreaded
  LoadingSequenceThread <|-- MainSequenceLoadingThread
  MainLoadingSequence *-- Cartesians
  MainLoadingSequence o-- MainSequenceLoadingThread
  MainSequenceLoadingThread o-- MainLoadingSequence
  ThreadedLoadingSequence <|-- MainLoadingSequence
```

## Deprecated Legacy
13 classes from Universe.h.

```mermaid
classDiagram
  direction LR
  namespace file_Universe_h {
    class Planet
    class PlanetHandle
    class PlanetHandles
    class Planets
    class SolarSystem
    class SolarSystemHandle
    class SolarSystemHandles
    class SolarSystems
    class Star
    class StarHandle
    class StarHandles
    class Stars
    class Universe
  }
  <<ListItem>> Planet
  <<Handle>> PlanetHandle
  <<LinkedList>> PlanetHandles
  <<LinkedList>> Planets
  <<ListItem>> SolarSystem
  <<Handle>> SolarSystemHandle
  <<LinkedList>> SolarSystemHandles
  <<LinkedList>> SolarSystems
  <<ListItem>> Star
  <<Handle>> StarHandle
  <<LinkedList>> StarHandles
  <<LinkedList>> Stars
  Planet *-- Planets
  PlanetHandle o-- Planet
  PlanetHandles "1" *-- "many" PlanetHandle : list
  Planets "1" *-- "many" Planet : list
  SolarSystem *-- Planets
  SolarSystem *-- Stars
  SolarSystemHandle o-- SolarSystem
  SolarSystemHandles "1" *-- "many" SolarSystemHandle : list
  SolarSystems "1" *-- "many" SolarSystem : list
  StarHandle o-- Star
  StarHandles "1" *-- "many" StarHandle : list
  Stars "1" *-- "many" Star : list
  Universe *-- SolarSystems
```

## Game
44 classes from Game.h, GameOptions.h, NewGamePanel.h, Player.h.

```mermaid
classDiagram
  direction LR
  namespace file_Game_h {
    class EnemyBullet
    class EnemyFleet
    class EnemyShip
    class Game
    class GameBackground
    class GameStats
    class Player2
    class PlayerBullet
    class PlayerShip
    class ShipImageList
    class ShipImageListItem
    class ShipImageListItemHandle
    class ShipImageListItemHandles
    class ShipImageSet
    class ShipImageSetNode
    class ShipImageSetNodeHandle
    class ShipImageSetNodeHandles
    class ShipQuadTreeData
    class ShipQuadTreeDataHandle
    class ShipQuadTreeDataHandles
    class ShipQuadTreeDatas
    class ShipQuadTreeNode
    class ShipQuadTreeNodeHandle
    class ShipQuadTreeNodeHandles
    class ShipQuadTreeNodes
    class SpaceBullet
    class SpinParticle
    class Starfield
    class StarfieldHandle
    class StarfieldHandles
    class Starfields
    class Tether
  }
  namespace file_GameOptions_h {
    class GameOptions
    class GameOptionsEditor
    class GameOptionsPanel
  }
  class NewGamePanel
  namespace file_Player_h {
    class BuiltBaseLookup
    class BuiltBaseLookupHandle
    class BuiltBaseLookupHandles
    class BuiltBaseLookups
    class Player
    class PlayerHandle
    class PlayerHandles
    class Players
  }
  class AtmosphericPlanetProfile
  style AtmosphericPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Cartesiands
  style Cartesiands fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ClassicPlanetProfile
  style ClassicPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Delay
  style Delay fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Earthlike2Profile
  style Earthlike2Profile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class EarthlikeProfile
  style EarthlikeProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ElectroPlanetProfile
  style ElectroPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ElectronCloudsProfile
  style ElectronCloudsProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FlaringStarProfile
  style FlaringStarProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GameNotifier
  style GameNotifier fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LunarPlanetProfile
  style LunarPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MoveableEditorWindow
  style MoveableEditorWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MoveableWindowManager
  style MoveableWindowManager fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PlayerPortrait
  style PlayerPortrait fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class RingedJovian2Profile
  style RingedJovian2Profile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class RingedJovianProfile
  style RingedJovianProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexturedPlanetProfile
  style TexturedPlanetProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ToonTroidProfile
  style ToonTroidProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TouchableBox2dWorld
  style TouchableBox2dWorld fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TwoDeeElement
  style TwoDeeElement fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2Body
  style b2Body fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> BuiltBaseLookup
  <<Handle>> BuiltBaseLookupHandle
  <<LinkedList>> BuiltBaseLookupHandles
  <<LinkedList>> BuiltBaseLookups
  <<ListItem>> Player
  <<Handle>> PlayerHandle
  <<LinkedList>> PlayerHandles
  <<LinkedList>> Players
  <<LinkedList>> ShipImageList
  <<ListItem>> ShipImageListItem
  <<Handle>> ShipImageListItemHandle
  <<LinkedList>> ShipImageListItemHandles
  <<LinkedList>> ShipImageSet
  <<ListItem>> ShipImageSetNode
  <<Handle>> ShipImageSetNodeHandle
  <<LinkedList>> ShipImageSetNodeHandles
  <<ListItem>> ShipQuadTreeData
  <<Handle>> ShipQuadTreeDataHandle
  <<LinkedList>> ShipQuadTreeDataHandles
  <<LinkedList>> ShipQuadTreeDatas
  <<ListItem>> ShipQuadTreeNode
  <<Handle>> ShipQuadTreeNodeHandle
  <<LinkedList>> ShipQuadTreeNodeHandles
  <<LinkedList>> ShipQuadTreeNodes
  <<ListItem>> Starfield
  <<Handle>> StarfieldHandle
  <<LinkedList>> StarfieldHandles
  <<LinkedList>> Starfields
  BuiltBaseLookupHandle o-- BuiltBaseLookup
  BuiltBaseLookupHandles "1" *-- "many" BuiltBaseLookupHandle : list
  BuiltBaseLookups "1" *-- "many" BuiltBaseLookup : list
  BuiltBaseLookups *-- BuiltBaseLookupHandles
  EnemyBullet o-- PlayerShip
  EnemyFleet *-- Proce55ors
  EnemyFleet *-- ShipImageSet
  EnemyFleet o-- PlayerShip
  EnemyShip *-- Cartesiands
  EnemyShip *-- Delay
  EnemyShip *-- ShipImageList
  EnemyShip *-- ShipQuadTreeNodeHandles
  EnemyShip o-- PlayerShip
  GLWindow <|-- Game
  GLWindow <|-- NewGamePanel
  Game *-- Delay
  Game *-- EnemyFleet
  Game *-- GameBackground
  Game *-- GameStats
  Game *-- Player2
  Game *-- PlayerShip
  Game *-- Proce55ors
  Game *-- ShipQuadTreeNodes
  GameBackground *-- AtmosphericPlanetProfile
  GameBackground *-- ClassicPlanetProfile
  GameBackground *-- Earthlike2Profile
  GameBackground *-- EarthlikeProfile
  GameBackground *-- ElectroPlanetProfile
  GameBackground *-- ElectronCloudsProfile
  GameBackground *-- FlaringStarProfile
  GameBackground *-- LunarPlanetProfile
  GameBackground *-- RingedJovian2Profile
  GameBackground *-- RingedJovianProfile
  GameBackground *-- ShipImageSet
  GameBackground *-- Starfields
  GameBackground *-- TexturedPlanetProfile
  GameBackground *-- ToonTroidProfile
  GameBackground o-- TwoDeeElement
  GameOptionsPanel *-- Delay
  GameOptionsPanel o-- GLWindow
  GameOptionsPanel o-- GameOptionsEditor
  MoveableEditorWindow <|-- GameOptionsEditor
  MoveableWindowManager <|-- GameOptionsPanel
  Player *-- GameNotifier
  Player *-- PlayerPortrait
  Player2 *-- Tether
  Player2 o-- TouchableBox2dWorld
  Player2 o-- b2Body
  PlayerHandle o-- Player
  PlayerHandles "1" *-- "many" PlayerHandle : list
  PlayerShip *-- Proce55ors
  PlayerShip *-- ShipImageList
  PlayerShip *-- ShipImageSet
  PlayerShip *-- ShipImageSetNodeHandles
  PlayerShip o-- EnemyFleet
  Players "1" *-- "many" Player : list
  Proce55or <|-- EnemyBullet
  Proce55or <|-- EnemyShip
  Proce55or <|-- PlayerBullet
  Proce55or <|-- PlayerShip
  Proce55or <|-- SpaceBullet
  Proce55or <|-- SpinParticle
  ShipImageList "1" *-- "many" ShipImageListItem : list
  ShipImageListItemHandle o-- ShipImageListItem
  ShipImageListItemHandles "1" *-- "many" ShipImageListItemHandle : list
  ShipImageSet "1" *-- "many" ShipImageSetNode : list
  ShipImageSetNodeHandle o-- ShipImageSetNode
  ShipImageSetNodeHandles "1" *-- "many" ShipImageSetNodeHandle : list
  ShipQuadTreeData o-- Proce55or
  ShipQuadTreeDataHandle o-- ShipQuadTreeData
  ShipQuadTreeDataHandles "1" *-- "many" ShipQuadTreeDataHandle : list
  ShipQuadTreeDatas "1" *-- "many" ShipQuadTreeData : list
  ShipQuadTreeNode *-- ShipQuadTreeDatas
  ShipQuadTreeNodeHandle o-- ShipQuadTreeNode
  ShipQuadTreeNodeHandles "1" *-- "many" ShipQuadTreeNodeHandle : list
  ShipQuadTreeNodes "1" *-- "many" ShipQuadTreeNode : list
  StarfieldHandle o-- Starfield
  StarfieldHandles "1" *-- "many" StarfieldHandle : list
  Starfields "1" *-- "many" Starfield : list
  Tether o-- b2Body
  TouchableBox2dWorld <|-- Tether
```

## Game / Data Structures / Game World
1 classes from CollisionProfile.h.

```mermaid
classDiagram
  direction LR
  class CollisionProfile
  class Box
  style Box fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Boxes
  style Boxes fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Circle
  style Circle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Line
  style Line fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> CollisionProfile
  CollisionProfile *-- Box
  CollisionProfile *-- Boxes
  CollisionProfile *-- Circle
  CollisionProfile *-- Line
```

## Game / Data Structures / Utility
14 classes from AssetLoader.h, Mulligan.h, SoundEffect.h, Sprite.h.

```mermaid
classDiagram
  direction LR
  class AssetLoader
  namespace file_Mulligan_h {
    class Mulligan
    class MulliganHandle
    class MulliganHandles
    class Mulligans
    class PFX
    class PFXHandle
    class PFXHandles
    class PFXs
  }
  namespace file_SoundEffect_h {
    class SoundEffect
    class SoundEffectHandle
    class SoundEffectHandles
    class SoundEffects
  }
  class Sprite
  class ColorController
  style ColorController fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Mulligan
  <<Handle>> MulliganHandle
  <<LinkedList>> MulliganHandles
  <<LinkedList>> Mulligans
  <<ListItem>> PFX
  <<Handle>> PFXHandle
  <<LinkedList>> PFXHandles
  <<LinkedList>> PFXs
  <<ListItem>> SoundEffect
  <<Handle>> SoundEffectHandle
  <<LinkedList>> SoundEffectHandles
  <<LinkedList>> SoundEffects
  <<ListItem>> Sprite
  GLWindow <|-- AssetLoader
  Mulligan *-- PFXs
  Mulligan *-- SoundEffect
  MulliganHandle o-- Mulligan
  MulliganHandles "1" *-- "many" MulliganHandle : list
  Mulligans "1" *-- "many" Mulligan : list
  PFX o-- Film
  PFXHandle o-- PFX
  PFXHandles "1" *-- "many" PFXHandle : list
  PFXs "1" *-- "many" PFX : list
  SoundEffectHandle o-- SoundEffect
  SoundEffectHandles "1" *-- "many" SoundEffectHandle : list
  SoundEffects "1" *-- "many" SoundEffect : list
  Sprite *-- ColorController
  Sprite o-- Film
```

## Game / Visuals
25 classes from GameHUD.h, GameMenu.h, MoneyCounter.h, PlayerPortrait.h, PortraitPaperdoll.h, SolarSystemStarfield.h.

```mermaid
classDiagram
  direction LR
  class GameHUD
  class GameMenu
  class fx_MoneyCounter
  namespace file_PlayerPortrait_h {
    class PlayerPortrait
    class PlayerPortraitHandle
    class PlayerPortraitHandles
    class PlayerPortraits
  }
  namespace file_PortraitPaperdoll_h {
    class MouthController
    class PortraitPaperdoll
  }
  namespace file_SolarSystemStarfield_h {
    class BlackholeSimulation
    class SolarSystemStarfield
    class SolarSystemStarfieldLayer0
    class SolarSystemStarfieldLayer1
    class SolarSystemStarfieldLayer2
    class SolarSystemStarfieldLayer3
    class SolarSystemStarfieldLayer4
    class SolarSystemStarfieldLayer5
    class SolarSystemStarfieldLayer6
    class SolarSystemStarfieldLayer7
    class SolarSystemStarfieldLayerHandle
    class SolarSystemStarfieldLayers
    class StarDeformer
    class StarSimulation
    class StarSimulationHandle
    class StarSimulations
  }
  class CubicSkyboxDefinitions
  style CubicSkyboxDefinitions fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Delay
  style Delay fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ElectronCloudsProfile
  style ElectronCloudsProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LimitedProce55Viewer2d
  style LimitedProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LimitedWrappingProce55Viewer2d
  style LimitedWrappingProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SolarSystem
  style SolarSystem fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Star
  style Star fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TwoDeeElement
  style TwoDeeElement fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class WrappingProce55Viewer2d
  style WrappingProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Shader2d
  style fx_Shader2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> PlayerPortrait
  <<Handle>> PlayerPortraitHandle
  <<LinkedList>> PlayerPortraitHandles
  <<LinkedList>> PlayerPortraits
  <<Handle>> SolarSystemStarfieldLayerHandle
  <<LinkedList>> SolarSystemStarfieldLayers
  <<Handle>> StarSimulationHandle
  <<LinkedList>> StarSimulations
  BlackholeSimulation o-- SolarSystem
  BlackholeSimulation o-- fx_Shader2d
  GLWindow <|-- GameHUD
  GLWindow <|-- GameMenu
  GLWindow <|-- SolarSystemStarfield
  GameHUD *-- Proce55ors
  GameMenu *-- ElectronCloudsProfile
  GameMenu *-- Presentation
  GameMenu o-- FBOColor
  GameMenu o-- TwoDeeElement
  LimitedProce55Viewer2d <|-- BlackholeSimulation
  LimitedProce55Viewer2d <|-- StarSimulation
  MouthController o-- Film
  PlayerPortraitHandle o-- PlayerPortrait
  PlayerPortraitHandles "1" *-- "many" PlayerPortraitHandle : list
  PlayerPortraits "1" *-- "many" PlayerPortrait : list
  PortraitPaperdoll *-- Delay
  PortraitPaperdoll *-- MouthController
  PortraitPaperdoll *-- PlayerPortrait
  Proce55or <|-- fx_MoneyCounter
  SolarSystemStarfield *-- CubicSkyboxDefinitions
  SolarSystemStarfield *-- SolarSystemStarfieldLayers
  SolarSystemStarfield *-- StarSimulations
  SolarSystemStarfield o-- BlackholeSimulation
  SolarSystemStarfield o-- LimitedWrappingProce55Viewer2d
  SolarSystemStarfield o-- SolarSystem
  SolarSystemStarfieldLayerHandle o-- WrappingProce55Viewer2d
  SolarSystemStarfieldLayers "1" *-- "many" SolarSystemStarfieldLayerHandle : list
  StarSimulation o-- SolarSystem
  StarSimulation o-- Star
  StarSimulation o-- StarSimulations
  StarSimulation o-- fx_Shader2d
  StarSimulationHandle o-- StarSimulation
  StarSimulations "1" *-- "many" StarSimulationHandle : list
  WrappingProce55Viewer2d <|-- SolarSystemStarfieldLayer0
  WrappingProce55Viewer2d <|-- SolarSystemStarfieldLayer1
  WrappingProce55Viewer2d <|-- SolarSystemStarfieldLayer2
  WrappingProce55Viewer2d <|-- SolarSystemStarfieldLayer3
  WrappingProce55Viewer2d <|-- SolarSystemStarfieldLayer4
  WrappingProce55Viewer2d <|-- SolarSystemStarfieldLayer5
  WrappingProce55Viewer2d <|-- SolarSystemStarfieldLayer6
  WrappingProce55Viewer2d <|-- SolarSystemStarfieldLayer7
  fx_Shader2d <|-- StarDeformer
```
