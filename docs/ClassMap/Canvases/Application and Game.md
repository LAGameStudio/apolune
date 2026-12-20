---
title: Application and Game
color: '#ffa657'
tags: [class-map, canvas]
---

**Application and Game**: 100 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Application and Game|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## MainLoadingSequence
`class MainLoadingSequence : ThreadedLoadingSequence`  
Load.h line 80 · Application
- Contains [[Canvases/3D#Cartesians]]
- References `MainSequenceLoadingThread`
- Uses `Cartesian`, `Crayon`, `GLImage`, `Tween`

## MainLoadingSequenceUnthreaded
`class MainLoadingSequenceUnthreaded : LoadingSequence`  
Load.h line 58 · Application
- Uses `GLImage`

## MainSequenceLoadingThread
`class MainSequenceLoadingThread : LoadingSequenceThread`  
Load.h line 72 · Application
- References `MainLoadingSequence`

## Planet
`class Planet : ListItem`  
Universe.h line 317 · Application / Deprecated Legacy
- Contains `Planets`
- Uses `Cartesiand`

## PlanetHandle
`class PlanetHandle : ListItem`  
Universe.h line 402 · Application / Deprecated Legacy
- References `Planet`

## PlanetHandles
`class PlanetHandles : LinkedList`  
Universe.h line 402 · Application / Deprecated Legacy
- Holds a list of `PlanetHandle`

## Planets
`class Planets : LinkedList`  
Universe.h line 402 · Application / Deprecated Legacy
- Holds a list of `Planet`

## SolarSystem
`class SolarSystem : ListItem`  
Universe.h line 412 · Application / Deprecated Legacy
- Contains `Planets`, `Stars`
- Uses `Cartesiand`, `Crayon`, `GLImage`

## SolarSystemHandle
`class SolarSystemHandle : ListItem`  
Universe.h line 545 · Application / Deprecated Legacy
- References `SolarSystem`

## SolarSystemHandles
`class SolarSystemHandles : LinkedList`  
Universe.h line 545 · Application / Deprecated Legacy
- Holds a list of `SolarSystemHandle`

## SolarSystems
`class SolarSystems : LinkedList`  
Universe.h line 545 · Application / Deprecated Legacy
- Holds a list of `SolarSystem`

## Star
`class Star : ListItem`  
Universe.h line 251 · Application / Deprecated Legacy
- Uses `Cartesiand`, `Crayon`

## StarHandle
`class StarHandle : ListItem`  
Universe.h line 311 · Application / Deprecated Legacy
- References `Star`

## StarHandles
`class StarHandles : LinkedList`  
Universe.h line 311 · Application / Deprecated Legacy
- Holds a list of `StarHandle`

## Stars
`class Stars : LinkedList`  
Universe.h line 311 · Application / Deprecated Legacy
- Holds a list of `Star`

## Universe
`class Universe`  
Universe.h line 560 · Application / Deprecated Legacy
- Contains `SolarSystems`

## EnemyBullet
`class EnemyBullet : Proce55or`  
Game.h line 603 · Application / Game
- References `PlayerShip`
- Uses `Cartesiand`, `Crayon`, `GLImage`

## EnemyFleet
`class EnemyFleet`  
Game.h line 502 · Application / Game
- Contains [[Canvases/Proce55 Processes#Proce55ors]], `ShipImageSet`
- References `PlayerShip`

## EnemyShip
`class EnemyShip : Proce55or`  
Game.h line 554 · Application / Game
- Contains [[Canvases/3D#Cartesiands]], [[Canvases/Core and Platform#Delay]], `ShipImageList`, `ShipQuadTreeNodeHandles`
- References `PlayerShip`
- Uses `Cartesiand`, `GLImage`

## Game
`class Game : GLWindow`  
Game.h line 977 · Application / Game
- Contains [[Canvases/Core and Platform#Delay]], `EnemyFleet`, `GameBackground`, `GameStats`, `Player2`, `PlayerShip`, [[Canvases/Proce55 Processes#Proce55ors]], `ShipQuadTreeNodes`
- Uses `GLImage`

## GameBackground
`class GameBackground`  
Game.h line 272 · Application / Game
- Contains [[Canvases/Shaders#AtmosphericPlanetProfile]], [[Canvases/Shaders#ClassicPlanetProfile]], [[Canvases/Shaders#Earthlike2Profile]], [[Canvases/Shaders#EarthlikeProfile]], [[Canvases/Shaders#ElectronCloudsProfile]], [[Canvases/Shaders#ElectroPlanetProfile]], [[Canvases/Shaders#FlaringStarProfile]], [[Canvases/Shaders#LunarPlanetProfile]], [[Canvases/Shaders#RingedJovian2Profile]], [[Canvases/Shaders#RingedJovianProfile]], `ShipImageSet`, `Starfields`, [[Canvases/Shaders#TexturedPlanetProfile]], [[Canvases/Shaders#ToonTroidProfile]]
- References [[Canvases/2D#TwoDeeElement]]
- Uses `Cartesiand`

## GameStats
`class GameStats`  
Game.h line 951 · Application / Game

## Player2
`class Player2`  
Game.h line 857 · Application / Game
- Contains `Tether`
- References [[Canvases/Physics#b2Body]], [[Canvases/Physics#TouchableBox2dWorld]]
- Uses `Cartesiand`, `GLImage`

## PlayerBullet
`class PlayerBullet : Proce55or`  
Game.h line 636 · Application / Game
- Uses `Cartesiand`, `Crayon`, `GLImage`

## PlayerShip
`class PlayerShip : Proce55or`  
Game.h line 674 · Application / Game
- Contains [[Canvases/Proce55 Processes#Proce55ors]], `ShipImageList`, `ShipImageSet`, `ShipImageSetNodeHandles`
- References `EnemyFleet`
- Uses `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## ShipImageList
`class ShipImageList : LinkedList`  
Game.h line 183 · Application / Game
- Holds a list of `ShipImageListItem`

## ShipImageListItem
`class ShipImageListItem : ListItem`  
Game.h line 180 · Application / Game
- Uses `Crayon`, `GLImage`

## ShipImageListItemHandle
`class ShipImageListItemHandle : ListItem`  
Game.h line 183 · Application / Game
- References `ShipImageListItem`

## ShipImageListItemHandles
`class ShipImageListItemHandles : LinkedList`  
Game.h line 183 · Application / Game
- Holds a list of `ShipImageListItemHandle`

## ShipImageSet
`class ShipImageSet : LinkedList`  
Game.h line 129 · Application / Game
- Holds a list of `ShipImageSetNode`

## ShipImageSetNode
`class ShipImageSetNode : ListItem`  
Game.h line 127 · Application / Game
- Uses `GLImage`

## ShipImageSetNodeHandle
`class ShipImageSetNodeHandle : ListItem`  
Game.h line 129 · Application / Game
- References `ShipImageSetNode`

## ShipImageSetNodeHandles
`class ShipImageSetNodeHandles : LinkedList`  
Game.h line 129 · Application / Game
- Holds a list of `ShipImageSetNodeHandle`

## ShipQuadTreeData
`class ShipQuadTreeData : ListItem`  
Game.h line 30 · Application / Game
- References [[Canvases/Proce55 Processes#Proce55or]]
- Uses `Cartesiand`

## ShipQuadTreeDataHandle
`class ShipQuadTreeDataHandle : ListItem`  
Game.h line 38 · Application / Game
- References `ShipQuadTreeData`

## ShipQuadTreeDataHandles
`class ShipQuadTreeDataHandles : LinkedList`  
Game.h line 38 · Application / Game
- Holds a list of `ShipQuadTreeDataHandle`

## ShipQuadTreeDatas
`class ShipQuadTreeDatas : LinkedList`  
Game.h line 38 · Application / Game
- Holds a list of `ShipQuadTreeData`

## ShipQuadTreeNode
`class ShipQuadTreeNode : ListItem`  
Game.h line 57 · Application / Game
- Contains `ShipQuadTreeDatas`
- Uses `Cartesian`, `Cartesiand`

## ShipQuadTreeNodeHandle
`class ShipQuadTreeNodeHandle : ListItem`  
Game.h line 61 · Application / Game
- References `ShipQuadTreeNode`

## ShipQuadTreeNodeHandles
`class ShipQuadTreeNodeHandles : LinkedList`  
Game.h line 61 · Application / Game
- Holds a list of `ShipQuadTreeNodeHandle`

## ShipQuadTreeNodes
`class ShipQuadTreeNodes : LinkedList`  
Game.h line 61 · Application / Game
- Holds a list of `ShipQuadTreeNode`
- Uses `Cartesiand`

## SpaceBullet
`class SpaceBullet : Proce55or`  
Game.h line 486 · Application / Game
- Uses `Cartesiand`

## SpinParticle
`class SpinParticle : Proce55or`  
Game.h line 527 · Application / Game
- Uses `Cartesiand`, `Crayon`, `GLImage`

## Starfield
`class Starfield : ListItem`  
Game.h line 216 · Application / Game
- Uses `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## StarfieldHandle
`class StarfieldHandle : ListItem`  
Game.h line 265 · Application / Game
- References `Starfield`

## StarfieldHandles
`class StarfieldHandles : LinkedList`  
Game.h line 265 · Application / Game
- Holds a list of `StarfieldHandle`

## Starfields
`class Starfields : LinkedList`  
Game.h line 265 · Application / Game
- Holds a list of `Starfield`

## Tether
`class Tether : TouchableBox2dWorld`  
Game.h line 787 · Application / Game
- References [[Canvases/Physics#b2Body]]

## GameOptions
`class GameOptions`  
GameOptions.h line 37 · Application / Game

## GameOptionsEditor
`class GameOptionsEditor : MoveableEditorWindow`  
GameOptions.h line 155 · Application / Game

## GameOptionsPanel
`class GameOptionsPanel : MoveableWindowManager`  
GameOptions.h line 242 · Application / Game
- Contains [[Canvases/Core and Platform#Delay]]
- References `GameOptionsEditor`, [[Canvases/Core and Platform#GLWindow]]

## NewGamePanel
`class NewGamePanel : GLWindow`  
NewGamePanel.h line 31 · Application / Game

## BuiltBaseLookup
`class BuiltBaseLookup : ListItem`  
Player.h line 31 · Application / Game

## BuiltBaseLookupHandle
`class BuiltBaseLookupHandle : ListItem`  
Player.h line 44 · Application / Game
- References `BuiltBaseLookup`

## BuiltBaseLookupHandles
`class BuiltBaseLookupHandles : LinkedList`  
Player.h line 44 · Application / Game
- Holds a list of `BuiltBaseLookupHandle`

## BuiltBaseLookups
`class BuiltBaseLookups : LinkedList`  
Player.h line 44 · Application / Game
- Holds a list of `BuiltBaseLookup`
- Contains `BuiltBaseLookupHandles`

## Player
`class Player : ListItem`  
Player.h line 73 · Application / Game
- Contains [[Canvases/Not In Project#GameNotifier]], `PlayerPortrait`
- Uses `Cartesian`, `Cartesiand`, `Crayon`

## PlayerHandle
`class PlayerHandle : ListItem`  
Player.h line 110 · Application / Game
- References `Player`

## PlayerHandles
`class PlayerHandles : LinkedList`  
Player.h line 110 · Application / Game
- Holds a list of `PlayerHandle`

## Players
`class Players : LinkedList`  
Player.h line 110 · Application / Game
- Holds a list of `Player`

## CollisionProfile
`class CollisionProfile : ListItem`  
CollisionProfile.h line 40 · Application / Game / Data Structures / Game World
- Contains [[Canvases/Physics#Box]], [[Canvases/Physics#Boxes]], [[Canvases/Physics#Circle]], [[Canvases/Physics#Line]]

## AssetLoader
`class AssetLoader : GLWindow`  
AssetLoader.h line 22 · Application / Game / Data Structures / Utility
- Uses `GLImage`

## Mulligan
`class Mulligan : ListItem`  
Mulligan.h line 717 · Application / Game / Data Structures / Utility
- Contains `PFXs`, `SoundEffect`

## MulliganHandle
`class MulliganHandle : ListItem`  
Mulligan.h line 744 · Application / Game / Data Structures / Utility
- References `Mulligan`

## MulliganHandles
`class MulliganHandles : LinkedList`  
Mulligan.h line 744 · Application / Game / Data Structures / Utility
- Holds a list of `MulliganHandle`

## Mulligans
`class Mulligans : LinkedList`  
Mulligan.h line 744 · Application / Game / Data Structures / Utility
- Holds a list of `Mulligan`

## PFX
`class PFX : ListItem`  
Mulligan.h line 43 · Application / Game / Data Structures / Utility
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## PFXHandle
`class PFXHandle : ListItem`  
Mulligan.h line 708 · Application / Game / Data Structures / Utility
- References `PFX`

## PFXHandles
`class PFXHandles : LinkedList`  
Mulligan.h line 708 · Application / Game / Data Structures / Utility
- Holds a list of `PFXHandle`

## PFXs
`class PFXs : LinkedList`  
Mulligan.h line 708 · Application / Game / Data Structures / Utility
- Holds a list of `PFX`

## SoundEffect
`class SoundEffect : ListItem`  
SoundEffect.h line 28 · Application / Game / Data Structures / Utility

## SoundEffectHandle
`class SoundEffectHandle : ListItem`  
SoundEffect.h line 92 · Application / Game / Data Structures / Utility
- References `SoundEffect`

## SoundEffectHandles
`class SoundEffectHandles : LinkedList`  
SoundEffect.h line 92 · Application / Game / Data Structures / Utility
- Holds a list of `SoundEffectHandle`

## SoundEffects
`class SoundEffects : LinkedList`  
SoundEffect.h line 92 · Application / Game / Data Structures / Utility
- Holds a list of `SoundEffect`

## Sprite
`class Sprite : ListItem`  
Sprite.h line 34 · Application / Game / Data Structures / Utility
- Contains [[Canvases/Data and Color#ColorController]]
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`

## GameHUD
`class GameHUD : GLWindow`  
GameHUD.h line 29 · Application / Game / Visuals
- Contains [[Canvases/Proce55 Processes#Proce55ors]]

## GameMenu
`class GameMenu : GLWindow`  
GameMenu.h line 38 · Application / Game / Visuals
- Contains [[Canvases/Shaders#ElectronCloudsProfile]], [[Canvases/Proce55 Processes#Presentation]]
- References [[Canvases/OpenGL#FBOColor]], [[Canvases/2D#TwoDeeElement]]
- Uses `GLImage`

## fx_MoneyCounter
`class fx_MoneyCounter : Proce55or`  
MoneyCounter.h line 30 · Application / Game / Visuals
- Uses `Crayon`, `GLImage`

## PlayerPortrait
`class PlayerPortrait : ListItem`  
PlayerPortrait.h line 32 · Application / Game / Visuals
- Uses `Crayon`, `GLImage`

## PlayerPortraitHandle
`class PlayerPortraitHandle : ListItem`  
PlayerPortrait.h line 270 · Application / Game / Visuals
- References `PlayerPortrait`

## PlayerPortraitHandles
`class PlayerPortraitHandles : LinkedList`  
PlayerPortrait.h line 270 · Application / Game / Visuals
- Holds a list of `PlayerPortraitHandle`

## PlayerPortraits
`class PlayerPortraits : LinkedList`  
PlayerPortrait.h line 270 · Application / Game / Visuals
- Holds a list of `PlayerPortrait`

## MouthController
`class MouthController`  
PortraitPaperdoll.h line 51 · Application / Game / Visuals
- References [[Canvases/2D#Film]]
- Uses `GLImage`

## PortraitPaperdoll
`class PortraitPaperdoll`  
PortraitPaperdoll.h line 254 · Application / Game / Visuals
- Contains [[Canvases/Core and Platform#Delay]], `MouthController`, `PlayerPortrait`
- Uses `GLImage`

## BlackholeSimulation
`class BlackholeSimulation : LimitedProce55Viewer2d`  
SolarSystemStarfield.h line 539 · Application / Game / Visuals
- References [[Canvases/Proce55 Processes#fx_Shader2d]], `SolarSystem`

## SolarSystemStarfield
`class SolarSystemStarfield : GLWindow`  
SolarSystemStarfield.h line 601 · Application / Game / Visuals
- Contains [[Canvases/3D#CubicSkyboxDefinitions]], `SolarSystemStarfieldLayers`, `StarSimulations`
- References `BlackholeSimulation`, [[Canvases/Proce55 Processes#LimitedWrappingProce55Viewer2d]], `SolarSystem`
- Uses `Blends`, `Crayon`, `GLImage`, `Vertexd`

## SolarSystemStarfieldLayer0
`class SolarSystemStarfieldLayer0 : WrappingProce55Viewer2d`  
SolarSystemStarfield.h line 82 · Application / Game / Visuals

## SolarSystemStarfieldLayer1
`class SolarSystemStarfieldLayer1 : WrappingProce55Viewer2d`  
SolarSystemStarfield.h line 140 · Application / Game / Visuals

## SolarSystemStarfieldLayer2
`class SolarSystemStarfieldLayer2 : WrappingProce55Viewer2d`  
SolarSystemStarfield.h line 198 · Application / Game / Visuals

## SolarSystemStarfieldLayer3
`class SolarSystemStarfieldLayer3 : WrappingProce55Viewer2d`  
SolarSystemStarfield.h line 245 · Application / Game / Visuals

## SolarSystemStarfieldLayer4
`class SolarSystemStarfieldLayer4 : WrappingProce55Viewer2d`  
SolarSystemStarfield.h line 292 · Application / Game / Visuals

## SolarSystemStarfieldLayer5
`class SolarSystemStarfieldLayer5 : WrappingProce55Viewer2d`  
SolarSystemStarfield.h line 339 · Application / Game / Visuals

## SolarSystemStarfieldLayer6
`class SolarSystemStarfieldLayer6 : WrappingProce55Viewer2d`  
SolarSystemStarfield.h line 386 · Application / Game / Visuals

## SolarSystemStarfieldLayer7
`class SolarSystemStarfieldLayer7 : WrappingProce55Viewer2d`  
SolarSystemStarfield.h line 432 · Application / Game / Visuals

## SolarSystemStarfieldLayerHandle
`class SolarSystemStarfieldLayerHandle : ListItem`  
SolarSystemStarfield.h line 584 · Application / Game / Visuals
- References [[Canvases/Proce55 Processes#WrappingProce55Viewer2d]]

## SolarSystemStarfieldLayers
`class SolarSystemStarfieldLayers : LinkedList`  
SolarSystemStarfield.h line 590 · Application / Game / Visuals
- Holds a list of `SolarSystemStarfieldLayerHandle`

## StarDeformer
`class StarDeformer : fx_Shader2d`  
SolarSystemStarfield.h line 69 · Application / Game / Visuals
- Uses `Cartesian`

## StarSimulation
`class StarSimulation : LimitedProce55Viewer2d`  
SolarSystemStarfield.h line 480 · Application / Game / Visuals
- References [[Canvases/Proce55 Processes#fx_Shader2d]], `SolarSystem`, `Star`, `StarSimulations`
- Uses `Cartesian`

## StarSimulationHandle
`class StarSimulationHandle : ListItem`  
SolarSystemStarfield.h line 528 · Application / Game / Visuals
- References `StarSimulation`

## StarSimulations
`class StarSimulations : LinkedList`  
SolarSystemStarfield.h line 533 · Application / Game / Visuals
- Holds a list of `StarSimulationHandle`

## AtmosphericPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#AtmosphericPlanetProfile]] (SpaceShaders.h line 1609).

## b2Body (in Physics)
Defined in [[Canvases/Physics#b2Body]] (b2Body.h line 123).

## Box (in Physics)
Defined in [[Canvases/Physics#Box]] (Trigger.h line 557).

## Boxes (in Physics)
Defined in [[Canvases/Physics#Boxes]] (Trigger.h line 793).

## Cartesiands (in 3D)
Defined in [[Canvases/3D#Cartesiands]] (Cartesian.h line 979).

## Cartesians (in 3D)
Defined in [[Canvases/3D#Cartesians]] (Cartesian.h line 565).

## Circle (in Physics)
Defined in [[Canvases/Physics#Circle]] (Trigger.h line 28).

## ClassicPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#ClassicPlanetProfile]] (SpaceShaders.h line 2932).

## ColorController (in Data and Color)
Defined in [[Canvases/Data and Color#ColorController]] (ColorController.h line 21).

## CubicSkyboxDefinitions (in 3D)
Defined in [[Canvases/3D#CubicSkyboxDefinitions]] (Skybox.h line 617).

## Delay (in Core and Platform)
Defined in [[Canvases/Core and Platform#Delay]] (Delay.h line 25).

## Earthlike2Profile (in Shaders)
Defined in [[Canvases/Shaders#Earthlike2Profile]] (SpaceShaders.h line 1801).

## EarthlikeProfile (in Shaders)
Defined in [[Canvases/Shaders#EarthlikeProfile]] (SpaceShaders.h line 970).

## ElectronCloudsProfile (in Shaders)
Defined in [[Canvases/Shaders#ElectronCloudsProfile]] (SpaceShaders.h line 2708).

## ElectroPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#ElectroPlanetProfile]] (SpaceShaders.h line 1494).

## FBOColor (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColor]] (FBO.h line 1036).

## Film (in 2D)
Defined in [[Canvases/2D#Film]] (Film.h line 34).

## FlaringStarProfile (in Shaders)
Defined in [[Canvases/Shaders#FlaringStarProfile]] (SpaceShaders.h line 2475).

## fx_Shader2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Shader2d]] (fx_Shader2d.h line 77).

## GameNotifier (in Not In Project)
Defined in [[Canvases/Not In Project#GameNotifier]] (GameNotifier.h line 109).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## LimitedProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#LimitedProce55Viewer2d]] (LimitedProce55Viewer2d.h line 20).

## LimitedWrappingProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#LimitedWrappingProce55Viewer2d]] (LimitedWrappingProce55Viewer2d.h line 20).

## Line (in Physics)
Defined in [[Canvases/Physics#Line]] (Trigger.h line 224).

## LoadingSequence (in Core and Platform)
Defined in [[Canvases/Core and Platform#LoadingSequence]] (LoadingSequence.h line 34).

## LoadingSequenceThread (in Core and Platform)
Defined in [[Canvases/Core and Platform#LoadingSequenceThread]] (LoadingSequence.h line 73).

## LunarPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#LunarPlanetProfile]] (SpaceShaders.h line 2287).

## MoveableEditorWindow (in Interface and GUI)
Defined in [[Canvases/Interface and GUI#MoveableEditorWindow]] (EditGUI.h line 112).

## MoveableWindowManager (in Interface and GUI)
Defined in [[Canvases/Interface and GUI#MoveableWindowManager]] (EditGUI.h line 352).

## Presentation (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Presentation]] (Presentation.h line 27).

## Proce55or (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55or]] (Proce55or.h line 71).

## Proce55ors (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55ors]] (Proce55or.h line 260).

## RingedJovian2Profile (in Shaders)
Defined in [[Canvases/Shaders#RingedJovian2Profile]] (SpaceShaders.h line 2070).

## RingedJovianProfile (in Shaders)
Defined in [[Canvases/Shaders#RingedJovianProfile]] (SpaceShaders.h line 1382).

## TexturedPlanetProfile (in Shaders)
Defined in [[Canvases/Shaders#TexturedPlanetProfile]] (SpaceShaders.h line 825).

## ThreadedLoadingSequence (in Core and Platform)
Defined in [[Canvases/Core and Platform#ThreadedLoadingSequence]] (LoadingSequence.h line 83).

## ToonTroidProfile (in Shaders)
Defined in [[Canvases/Shaders#ToonTroidProfile]] (SpaceShaders.h line 598).

## TouchableBox2dWorld (in Physics)
Defined in [[Canvases/Physics#TouchableBox2dWorld]] (Box2D.h line 356).

## TwoDeeElement (in 2D)
Defined in [[Canvases/2D#TwoDeeElement]] (Art2d.h line 590).

## WrappingProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#WrappingProce55Viewer2d]] (WrappingProce55Viewer2d.h line 20).
