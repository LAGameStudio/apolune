---
title: Proce55 Processes
color: '#45c4b0'
tags: [class-map, canvas]
---

**Proce55 Processes**: 194 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Proce55 Processes|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## FireAndForgetLimitedWrappingProce55Viewer2d
`class FireAndForgetLimitedWrappingProce55Viewer2d : LimitedWrappingProce55Viewer2d`  
FireAndForgetLimitedWrappingProce55Viewer2d.h line 20 · Framework / Proce55 / Controllers and Viewers
- 7 derived classes

## FireAndForgetWrappingProce55Viewer2d
`class FireAndForgetWrappingProce55Viewer2d : WrappingProce55Viewer2d`  
FireAndForgetLimitedWrappingProce55Viewer2d.h line 43 · Framework / Proce55 / Controllers and Viewers

## LimitedProce55Viewer2d
`class LimitedProce55Viewer2d : GLWindow`  
LimitedProce55Viewer2d.h line 20 · Framework / Proce55 / Controllers and Viewers
- Contains `Proce55ors`
- 7 derived classes

## LimitedWrappingProce55Viewer2d
`class LimitedWrappingProce55Viewer2d : GLWindow`  
LimitedWrappingProce55Viewer2d.h line 20 · Framework / Proce55 / Controllers and Viewers
- Contains `Proce55ors`
- Uses `Cartesian`, `Vertexd`
- 2 derived classes

## OrderedProce55Viewer
`class OrderedProce55Viewer : GLWindow`  
OrderedProce55Viewer.h line 20 · Framework / Proce55 / Controllers and Viewers
- Contains `Proce55ors`
- References `Proce55or`
- 1 derived class

## Proce55Viewer2d
`class Proce55Viewer2d : GLWindow`  
Proce55Viewer2d.h line 26 · Framework / Proce55 / Controllers and Viewers
- Contains `Proce55ors`
- 7 derived classes

## Proce55orsGrid
`class Proce55orsGrid : ListItem`  
SimpleZonedProcessors.h line 30 · Framework / Proce55 / Controllers and Viewers
- Contains `Proce55ors`, [[Canvases/Data and Color#ZIndexed]]
- Uses `Cartesian`

## Proce55orsGridHandle
`class Proce55orsGridHandle : ListItem`  
SimpleZonedProcessors.h line 140 · Framework / Proce55 / Controllers and Viewers
- References `Proce55orsGrid`

## Proce55orsGridHandles
`class Proce55orsGridHandles : LinkedList`  
SimpleZonedProcessors.h line 140 · Framework / Proce55 / Controllers and Viewers
- Holds a list of `Proce55orsGridHandle`

## Proce55orsGrids
`class Proce55orsGrids : LinkedList`  
SimpleZonedProcessors.h line 140 · Framework / Proce55 / Controllers and Viewers
- Holds a list of `Proce55orsGrid`

## WrappingProce55Viewer2d
`class WrappingProce55Viewer2d : GLWindow`  
WrappingProce55Viewer2d.h line 20 · Framework / Proce55 / Controllers and Viewers
- Contains `Proce55ors`
- Uses `Cartesian`
- 9 derived classes

## ZonedMovingProce55orDebugger
`class ZonedMovingProce55orDebugger : Proce55or`  
ZonedMovingProce55orDebugger.h line 20 · Framework / Proce55 / Controllers and Viewers

## ZonedProce55ors
`class ZonedProce55ors : ListItem`  
ZonedProce55ors.h line 18 · Framework / Proce55 / Controllers and Viewers
- Contains `Proce55ors`, `ZoneData`

## ZonedProce55orsGrid
`class ZonedProce55orsGrid : ListItem`  
ZonedProce55ors.h line 45 · Framework / Proce55 / Controllers and Viewers
- Contains [[Canvases/Core and Platform#matrix2d]], [[Canvases/2D#ScreenPosition]], `ZoneData`
- References [[Canvases/Core and Platform#GLWindow]]
- Uses `Cartesiand`

## ZonedProce55orsHandle
`class ZonedProce55orsHandle : Handle`  
ZonedProce55ors.h line 25 · Framework / Proce55 / Controllers and Viewers

## ZonedProce55orsList
`class ZonedProce55orsList : Handles`  
ZonedProce55ors.h line 29 · Framework / Proce55 / Controllers and Viewers
- Holds a list of `ZonedProce55orsHandle`

## FAFZonedProce55Viewer2d
`class FAFZonedProce55Viewer2d : ZSortedFAFZonedProce55Viewer2d`  
ZSortedFAFZonedProce55Viewer2d.h line 222 · Framework / Proce55 / Controllers and Viewers

## ZSortableFAFZonedProce55Viewer2d
`class ZSortableFAFZonedProce55Viewer2d : ZSortedFAFZonedProce55Viewer2d`  
ZSortedFAFZonedProce55Viewer2d.h line 221 · Framework / Proce55 / Controllers and Viewers

## ZSortedFAFZonedProce55Viewer2d
`class ZSortedFAFZonedProce55Viewer2d : GLWindow`  
ZSortedFAFZonedProce55Viewer2d.h line 21 · Framework / Proce55 / Controllers and Viewers
- Contains [[Canvases/2D#ScreenPosition]], `ZoneData`, `ZonedProce55orsGrid`
- References `ZonedProce55orsList`
- Uses `Cartesian`, `Crayon`
- 3 derived classes

## ZSortedFireAndForgetLimitedWrappingProce55Viewer2d
`class ZSortedFireAndForgetLimitedWrappingProce55Viewer2d : FireAndForgetLimitedWrappingProce55Viewer2d`  
ZSortedFireAndForgetLimitedWrappingProce55Viewer2d.h line 19 · Framework / Proce55 / Controllers and Viewers

## fx_CoolButton
`class fx_CoolButton : Proce55or`  
fx_Buttons.h line 44 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`
- 5 derived classes

## fx_CoolButtonToggle
`class fx_CoolButtonToggle : Proce55or`  
fx_Buttons.h line 751 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`
- 2 derived classes

## fx_CoolToggle
`class fx_CoolToggle : Proce55or`  
fx_Buttons.h line 1184 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`
- 5 derived classes

## fx_DirectButton
`class fx_DirectButton : Proce55or`  
fx_Buttons.h line 219 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## fx_TexFontCoolButton
`class fx_TexFontCoolButton : Proce55or`  
fx_Buttons.h line 554 · Framework / Proce55 / FX
- References [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## fx_UglyButton
`class fx_UglyButton : Proce55or`  
fx_Buttons.h line 941 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`, `Vertexd`
- 7 derived classes

## fx_UglyCoolButton
`class fx_UglyCoolButton : Proce55or`  
fx_Buttons.h line 385 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## fx_CircleMenu
`class fx_CircleMenu : FAFProce55or`  
fx_CircleMenu.h line 194 · Framework / Proce55 / FX
- Contains [[Canvases/Physics#FDP2d]], `MenuItems`

## fx_CircleMenuTest
`class fx_CircleMenuTest : FireAndForgetLimitedWrappingProce55Viewer2d`  
fx_CircleMenu.h line 255 · Framework / Proce55 / FX
- References `fx_CircleMenu`

## MenuItem
`class MenuItem : ListItem`  
fx_CircleMenu.h line 21 · Framework / Proce55 / FX
- References [[Canvases/Physics#FDPNode]]
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`

## MenuItems
`class MenuItems : LinkedList`  
fx_CircleMenu.h line 181 · Framework / Proce55 / FX
- Holds a list of `MenuItem`

## fx_Film
`class fx_Film : Proce55or`  
fx_Film.h line 24 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- 1 derived class

## fx_FilmIsotrapf
`class fx_FilmIsotrapf : Proce55or`  
fx_Film.h line 108 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- 1 derived class

## fx_FilmLineFader
`class fx_FilmLineFader : Proce55or`  
fx_Film.h line 39 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`, `Tween`
- 1 derived class

## fx_FilmLoop
`class fx_FilmLoop : Proce55or`  
fx_Film.h line 29 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- 1 derived class

## fx_FilmLoopFader
`class fx_FilmLoopFader : Proce55or`  
fx_Film.h line 34 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- 1 derived class

## fx_MultiFilm
`class fx_MultiFilm : Proce55or`  
fx_Film.h line 104 · Framework / Proce55 / FX

## FAFProce55or
`class FAFProce55or : Proce55or`  
fx_FireAndForget.h line 32 · Framework / Proce55 / FX
- Uses `Cartesiand`
- 31 derived classes

## fx_ExpandContract2Images
`class fx_ExpandContract2Images : FAFProce55or`  
fx_FireAndForget.h line 441 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## fx_ExpandContractBurnFader
`class fx_ExpandContractBurnFader : FAFProce55or`  
fx_FireAndForget.h line 348 · Framework / Proce55 / FX
- Contains [[Canvases/2D#ScreenPosition]]
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## fx_ExpandContractFader
`class fx_ExpandContractFader : FAFProce55or`  
fx_FireAndForget.h line 272 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## fx_ExpandContractFaderFilm
`class fx_ExpandContractFaderFilm : FAFProce55or`  
fx_FireAndForget.h line 394 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Cartesiand`, `Crayon`, `Tween`

## fx_ExpandFader
`class fx_ExpandFader : FAFProce55or`  
fx_FireAndForget.h line 190 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`, `Tween`

## fx_FilmPivoted
`class fx_FilmPivoted : FAFProce55or`  
fx_FireAndForget.h line 706 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Crayon`, `Vertexd`

## fx_FilmRotated
`class fx_FilmRotated : FAFProce55or`  
fx_FireAndForget.h line 678 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Crayon`, `Vertexd`

## fx_FilmRotatedRect
`class fx_FilmRotatedRect : FAFProce55or`  
fx_FireAndForget.h line 816 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Cartesian`, `Crayon`, `Vertexd`

## fx_FilmTrap
`class fx_FilmTrap : FAFProce55or`  
fx_FireAndForget.h line 738 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Crayon`, `Vertexd`

## fx_FilmTrapLoop
`class fx_FilmTrapLoop : FAFProce55or`  
fx_FireAndForget.h line 848 · Framework / Proce55 / FX
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Crayon`, `Vertexd`

## fx_Fizzle
`class fx_Fizzle : FAFProce55or`  
fx_FireAndForget.h line 624 · Framework / Proce55 / FX
- Contains `Proce55or`

## fx_Flicker
`class fx_Flicker : FAFProce55or`  
fx_FireAndForget.h line 535 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## fx_Flicker2Images
`class fx_Flicker2Images : FAFProce55or`  
fx_FireAndForget.h line 578 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## fx_IsoTrap
`class fx_IsoTrap : FAFProce55or`  
fx_FireAndForget.h line 765 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`, `Vertexd`

## fx_LegacyExpandContractFader
`class fx_LegacyExpandContractFader : FAFProce55or`  
fx_FireAndForget.h line 302 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## fx_Shoot
`class fx_Shoot : FAFProce55or`  
fx_FireAndForget.h line 651 · Framework / Proce55 / FX
- Contains `Proce55or`
- Uses `Vertexd`

## fx_SpinningExpandContractFader
`class fx_SpinningExpandContractFader : FAFProce55or`  
fx_FireAndForget.h line 491 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## fx_SpinningExpandingFader
`class fx_SpinningExpandingFader : FAFProce55or`  
fx_FireAndForget.h line 76 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`, `Tween`

## fx_WanderingExpandFader
`class fx_WanderingExpandFader : FAFProce55or`  
fx_FireAndForget.h line 229 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Tween`

## ZInlineRenderFAF
`class ZInlineRenderFAF : FAFProce55or`  
fx_FireAndForget.h line 909 · Framework / Proce55 / FX
- References [[Canvases/2D#ScreenPosition]]

## ZonedFAFProce55or
`class ZonedFAFProce55or : FAFProce55or`  
fx_FireAndForget.h line 122 · Framework / Proce55 / FX
- Contains [[Canvases/2D#MapPosition]], [[Canvases/2D#ScreenPosition]]
- Uses `Cartesiand`
- 1 derived class

## ZonedZInlineRenderFAF
`class ZonedZInlineRenderFAF : ZonedFAFProce55or`  
fx_FireAndForget.h line 922 · Framework / Proce55 / FX
- References [[Canvases/2D#ScreenPosition]]

## fx_Glow
`class fx_Glow : Proce55or`  
fx_Glow.h line 38 · Framework / Proce55 / FX
- References `Presentation`, [[Canvases/Data and Color#Variable]]
- Uses `Crayon`, `GLImage`
- 1 derived class

## fx_Glow2
`class fx_Glow2 : Proce55or`  
fx_Glow.h line 122 · Framework / Proce55 / FX
- References [[Canvases/Data and Color#Variable]]
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## fx_Glow3
`class fx_Glow3 : Proce55or`  
fx_Glow.h line 213 · Framework / Proce55 / FX
- References [[Canvases/Data and Color#Variable]]
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## fx_Image
`class fx_Image : Proce55or`  
fx_Glow.h line 269 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## fx_IconSelect
`class fx_IconSelect : Proce55or`  
fx_IconSelect.h line 75 · Framework / Proce55 / FX
- Contains `fx_IconSelectItems`
- References `fx_IconSelectItem`
- Uses `Blends`, `Crayon`, `GLImage`
- 5 derived classes

## fx_IconSelectItem
`class fx_IconSelectItem : ListItem`  
fx_IconSelect.h line 44 · Framework / Proce55 / FX
- Uses `GLImage`

## fx_IconSelectItems
`class fx_IconSelectItems : LinkedList`  
fx_IconSelect.h line 52 · Framework / Proce55 / FX
- Holds a list of `fx_IconSelectItem`

## fx_Lightning2d
`class fx_Lightning2d : Proce55or`  
fx_Lightning.h line 121 · Framework / Proce55 / FX
- Contains `LightningBolts2d`
- References [[Canvases/2D#Film]]
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`, `Tween`
- 1 derived class

## fx_LightningField
`class fx_LightningField : Proce55or`  
fx_Lightning.h line 234 · Framework / Proce55 / FX
- Uses `GLImage`

## LightningBolt2d
`class LightningBolt2d : ListItem`  
fx_Lightning.h line 27 · Framework / Proce55 / FX
- Contains [[Canvases/3D#Cartesians]], [[Canvases/OpenGL#GLQuads]]
- References `LightningBolts2d`
- Uses `Cartesian`

## LightningBolts2d
`class LightningBolts2d : LinkedList`  
fx_Lightning.h line 100 · Framework / Proce55 / FX
- Holds a list of `LightningBolt2d`
- Uses `Vertexd`

## fx_LineGraph
`class fx_LineGraph : Proce55or`  
fx_LineGraph.h line 29 · Framework / Proce55 / FX
- Contains [[Canvases/2D#ScreenPosition]], [[Canvases/3D#Vertices]]
- Uses `Vertex`, `Vertexd`
- 1 derived class

## fx_List
`class fx_List : FAFProce55or`  
fx_List.h line 20 · Framework / Proce55 / FX · template
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 2 derived classes

## fx_Box
`class fx_Box : Proce55or`  
fx_MixedBag.h line 97 · Framework / Proce55 / FX
- Contains [[Canvases/3D#Cartesians]]
- References `Presentation`
- Uses `Crayon`
- 1 derived class

## fx_Circle2d
`class fx_Circle2d : Proce55or`  
fx_MixedBag.h line 271 · Framework / Proce55 / FX
- Contains [[Canvases/3D#mPolygon]]
- Uses `Blends`, `Crayon`
- 1 derived class

## fx_FadeIn
`class fx_FadeIn : Proce55or`  
fx_MixedBag.h line 39 · Framework / Proce55 / FX
- References `Presentation`
- Uses `Crayon`
- 1 derived class

## fx_FadeOut
`class fx_FadeOut : Proce55or`  
fx_MixedBag.h line 53 · Framework / Proce55 / FX
- References `Presentation`
- Uses `Crayon`
- 1 derived class

## fx_MatrixText
`class fx_MatrixText : Proce55or`  
fx_MixedBag.h line 160 · Framework / Proce55 / FX

## fx_MovingLine
`class fx_MovingLine : Proce55or`  
fx_MixedBag.h line 67 · Framework / Proce55 / FX
- References `Presentation`
- Uses `Crayon`
- 1 derived class

## fx_tText
`class fx_tText : Proce55or`  
fx_MixedBag.h line 232 · Framework / Proce55 / FX

## fx_WriteText
`class fx_WriteText : Proce55or`  
fx_MixedBag.h line 218 · Framework / Proce55 / FX

## fx_EasyModel
`class fx_EasyModel : Proce55or`  
fx_Model.h line 137 · Framework / Proce55 / FX
- References [[Canvases/3D#ImmediateModel]], [[Canvases/3D#Substance]], [[Canvases/OpenGL#VBO]]
- Uses `Vertex`

## fx_Model
`class fx_Model : Proce55or`  
fx_Model.h line 42 · Framework / Proce55 / FX
- References [[Canvases/3D#ImmediateModel]], [[Canvases/3D#Substance]], [[Canvases/OpenGL#VBO]]
- Uses `Vertex`

## fx_ModelInspector
`class fx_ModelInspector : Proce55or`  
fx_Model.h line 232 · Framework / Proce55 / FX
- References [[Canvases/3D#ImmediateModel]], [[Canvases/3D#Substance]], [[Canvases/OpenGL#VBO]]
- Uses `Vertex`

## fx_MultiPointSprite
`class fx_MultiPointSprite : FAFProce55or`  
fx_MultiPointSprite.h line 20 · Framework / Proce55 / FX
- Contains [[Canvases/3D#LookAtPerspective]], [[Canvases/Lighting and Particles#MultiColorMultiPointSprites]], [[Canvases/OpenGL#PanningWrappingMultiVBODetailSets]]
- Uses `Vertexd`

## fx_FloatSelect
`class fx_FloatSelect : Proce55or`  
fx_Numbers.h line 118 · Framework / Proce55 / FX
- References `fx_TexFont`, [[Canvases/Fonts#TexFont]]
- Uses `Crayon`, `GLImage`
- 1 derived class

## fx_IntegerSelect
`class fx_IntegerSelect : Proce55or`  
fx_Numbers.h line 46 · Framework / Proce55 / FX
- References `fx_TexFont`, [[Canvases/Fonts#TexFont]]
- Uses `Crayon`, `GLImage`
- 1 derived class

## fx_CoolRGBAPal4f
`class fx_CoolRGBAPal4f : Proce55or`  
fx_RGBAPal.h line 39 · Framework / Proce55 / FX
- References [[Canvases/Fonts#TexFont]]
- Uses `Crayon`, `GLImage`
- 2 derived classes

## fx_CoolRGBPal3f
`class fx_CoolRGBPal3f : Proce55or`  
fx_RGBAPal.h line 294 · Framework / Proce55 / FX
- References [[Canvases/Fonts#TexFont]]
- Uses `Crayon`, `GLImage`
- 2 derived classes

## fx_SimpleRGBPal3f
`class fx_SimpleRGBPal3f : Proce55or`  
fx_RGBAPal.h line 528 · Framework / Proce55 / FX
- References [[Canvases/Fonts#TexFont]]
- Uses `Crayon`, `GLImage`
- 1 derived class

## fx_UglyRGBPal
`class fx_UglyRGBPal : Proce55or`  
fx_RGBAPal.h line 797 · Framework / Proce55 / FX
- Uses `Cartesian`, `Crayon`
- 1 derived class

## fx_RotaryMenu
`class fx_RotaryMenu : FAFProce55or`  
fx_RotaryMenu.h line 217 · Framework / Proce55 / FX
- Contains `RotaryMenuItems`

## fx_RotaryMenuTest
`class fx_RotaryMenuTest : FireAndForgetLimitedWrappingProce55Viewer2d`  
fx_RotaryMenu.h line 295 · Framework / Proce55 / FX
- References `fx_RotaryMenu`

## RotaryMenuItem
`class RotaryMenuItem : ListItem`  
fx_RotaryMenu.h line 19 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesian`, `Cartesiand`, `Crayon`, `GLImage`

## RotaryMenuItems
`class RotaryMenuItems : LinkedList`  
fx_RotaryMenu.h line 167 · Framework / Proce55 / FX
- Holds a list of `RotaryMenuItem`

## fx_SectionalPercentages
`class fx_SectionalPercentages : Proce55or`  
fx_SectionalPercentages.h line 22 · Framework / Proce55 / FX
- Contains [[Canvases/Data and Color#Doubles]]
- 1 derived class

## fx_Shader2d
`class fx_Shader2d : Proce55or`  
fx_Shader2d.h line 77 · Framework / Proce55 / FX
- References [[Canvases/OpenGL#GLSLShader]], [[Canvases/Data and Color#Variable]]
- Uses `Blends`, `Cartesian`, `Crayon`
- 2 derived classes

## fx_Shockwave
`class fx_Shockwave : FAFProce55or`  
fx_Shockwave.h line 78 · Framework / Proce55 / FX
- References [[Canvases/OpenGL#FBOColorDepth]]

## Shockwaver
`class Shockwaver : Proce55or`  
fx_Shockwave.h line 21 · Framework / Proce55 / FX
- References [[Canvases/OpenGL#FBOColorDepth]]

## ShockwaveTest
`class ShockwaveTest : FireAndForgetLimitedWrappingProce55Viewer2d`  
fx_Shockwave.h line 130 · Framework / Proce55 / FX
- Uses `GLImage`

## fx_CoordPlane
`class fx_CoordPlane : Proce55or`  
fx_Sliders.h line 468 · Framework / Proce55 / FX
- Uses `Cartesian`, `Cartesiand`, `Crayon`
- 1 derived class

## fx_LabeledSlider
`class fx_LabeledSlider : Proce55or`  
fx_Sliders.h line 32 · Framework / Proce55 / FX
- References [[Canvases/Fonts#TexFont]]
- Uses `Crayon`, `GLImage`
- 1 derived class

## fx_RangeSelector
`class fx_RangeSelector : Proce55or`  
fx_Sliders.h line 283 · Framework / Proce55 / FX
- Uses `Crayon`, `GLImage`
- 1 derived class

## fx_ReadOnlySlider
`class fx_ReadOnlySlider : Proce55or`  
fx_Sliders.h line 599 · Framework / Proce55 / FX
- Uses `Cartesian`, `Crayon`
- 1 derived class

## fx_UglySlider
`class fx_UglySlider : Proce55or`  
fx_Sliders.h line 671 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## fx_VerticalSlider
`class fx_VerticalSlider : Proce55or`  
fx_Sliders.h line 163 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## fx_FBOSwitcher
`class fx_FBOSwitcher : Proce55or`  
fx_Switchers.h line 51 · Framework / Proce55 / FX
- References [[Canvases/OpenGL#FBOColor]]

## fx_pBufferSwitcher
`class fx_pBufferSwitcher : Proce55or`  
fx_Switchers.h line 25 · Framework / Proce55 / FX
- References [[Canvases/OpenGL#pBuffer]]

## fx_Teletype
`class fx_Teletype : Proce55or`  
fx_Teletype.h line 24 · Framework / Proce55 / FX
- Contains [[Canvases/Core and Platform#Delay]]
- References [[Canvases/Fonts#TexFont]]
- Uses `Cartesian`, `Crayon`

## fx_TexFont
`class fx_TexFont : Proce55or`  
fx_TexFont.h line 45 · Framework / Proce55 / FX
- Contains [[Canvases/2D#CompositeImages]]
- References [[Canvases/Core and Platform#GLWindow]], [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Crayon`
- 4 derived classes

## fx_TexFontBox
`class fx_TexFontBox : fx_TexFont`  
fx_TexFont.h line 266 · Framework / Proce55 / FX
- Uses `Crayon`, `GLImage`
- 1 derived class

## fx_TexFontBoxString
`class fx_TexFontBoxString : fx_TexFont`  
fx_TexFont.h line 364 · Framework / Proce55 / FX
- Uses `Crayon`, `GLImage`
- 1 derived class

## fx_TexFontFader
`class fx_TexFontFader : Proce55or`  
fx_TexFont.h line 146 · Framework / Proce55 / FX
- Contains [[Canvases/2D#CompositeImages]]
- References [[Canvases/Core and Platform#GLWindow]], [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Crayon`
- 1 derived class

## fx_TexNumberToggle
`class fx_TexNumberToggle : fx_TexFont`  
fx_TexFont.h line 460 · Framework / Proce55 / FX
- Uses `Indexed`
- 1 derived class

## fx_ToggleBox
`class fx_ToggleBox : Proce55or`  
fx_Toggles.h line 28 · Framework / Proce55 / FX
- References [[Canvases/Fonts#TexFont]]
- Uses `Crayon`
- 1 derived class

## fx_ToggleIcon
`class fx_ToggleIcon : Proce55or`  
fx_Toggles.h line 114 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`, `Tween`
- 1 derived class

## fx_UglyToggleBox
`class fx_UglyToggleBox : Proce55or`  
fx_Toggles.h line 268 · Framework / Proce55 / FX
- Uses `Crayon`
- 1 derived class

## fx_Knob
`class fx_Knob : Proce55or`  
fx_Tweakables.h line 51 · Framework / Proce55 / FX
- 1 derived class

## fx_Presentation
`class fx_Presentation : Proce55or`  
fx_Tweakables.h line 466 · Framework / Proce55 / FX
- Contains `fx_Slide`, `fx_Slides`

## fx_Scroller
`class fx_Scroller : Proce55or`  
fx_Tweakables.h line 189 · Framework / Proce55 / FX
- References `Presentation`
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## fx_Slide
`class fx_Slide : Proce55or`  
fx_Tweakables.h line 391 · Framework / Proce55 / FX
- Contains `Proce55ors`, [[Canvases/Audio#SoundSequencer]]

## fx_Slides
`class fx_Slides : LinkList`  
fx_Tweakables.h line 455 · Framework / Proce55 / FX

## fx_TabView
`class fx_TabView : Proce55or`  
fx_Tweakables.h line 55 · Framework / Proce55 / FX
- Contains [[Canvases/3D#Cartesians]]
- References [[Canvases/Core and Platform#GLWindowManager]], `Presentation`
- Uses `Crayon`
- 1 derived class

## fx_VScroller
`class fx_VScroller : Proce55or`  
fx_Tweakables.h line 293 · Framework / Proce55 / FX
- References `Presentation`
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## fx_XFade
`class fx_XFade : Proce55or`  
fx_Tweakables.h line 43 · Framework / Proce55 / FX
- 1 derived class

## fx_XYPad
`class fx_XYPad : Proce55or`  
fx_Tweakables.h line 47 · Framework / Proce55 / FX
- 1 derived class

## fx_TweenSelect
`class fx_TweenSelect : Proce55or`  
fx_Tween.h line 44 · Framework / Proce55 / FX
- References [[Canvases/Data and Color#Zpointer]]
- 1 derived class

## fx_UglyText
`class fx_UglyText : Proce55or`  
fx_UglyText.h line 34 · Framework / Proce55 / FX
- Uses `Blends`, `Crayon`, `Vertexd`
- 1 derived class

## fx_UglyTextBox
`class fx_UglyTextBox : Proce55or`  
fx_UglyText.h line 129 · Framework / Proce55 / FX
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`, `Vertexd`
- 5 derived classes

## fx_VBOView
`class fx_VBOView : Proce55or`  
fx_VBOView.h line 31 · Framework / Proce55 / FX
- Contains [[Canvases/3D#LookAtPerspective]]
- References [[Canvases/OpenGL#FBOColor]], [[Canvases/OpenGL#VBONormalsPolysGroup]]
- Uses `Cartesian`, `Vertexd`

## Presentation
`class Presentation : GLWindow`  
Presentation.h line 27 · Framework / Proce55 / Linear
- Contains `Slides`
- References [[Canvases/Audio#Audio]], [[Canvases/OpenGL#FBOColor]], `Slide`
- 11 derived classes

## PresentationHandle
`class PresentationHandle : ListItem`  
Presentation.h line 121 · Framework / Proce55 / Linear
- References `Presentation`

## PresentationHandles
`class PresentationHandles : LinkedList`  
Presentation.h line 121 · Framework / Proce55 / Linear
- Holds a list of `PresentationHandle`
- 1 derived class

## PresentationList
`class PresentationList : PresentationHandles`  
Presentation.h line 124 · Framework / Proce55 / Linear

## Presentations
`class Presentations : LinkedList`  
Presentation.h line 121 · Framework / Proce55 / Linear
- Holds a list of `Presentation`

## Slide
`class Slide : ListItem`  
Slide.h line 26 · Framework / Proce55 / Linear
- Contains `Proce55ors`, [[Canvases/Audio#SoundSequencer]]
- References `Presentation`
- 1 derived class

## Slides
`class Slides : LinkedList`  
Slide.h line 74 · Framework / Proce55 / Linear
- References `Presentation`

## fx_Sprite2d
`class fx_Sprite2d : Proce55or`  
Sprite2d.h line 130 · Framework / Proce55 / Linear
- Contains [[Canvases/3D#Cartesians]], `Inventory2d`
- Uses `GLImage`, `Vertex`

## Inventory2d
`class Inventory2d : LinkedList`  
Sprite2d.h line 51 · Framework / Proce55 / Linear
- Holds a list of `InventorySlot2d`

## InventorySlot2d
`class InventorySlot2d : Handle`  
Sprite2d.h line 46 · Framework / Proce55 / Linear

## Item2d
`class Item2d : NamedHandle`  
Sprite2d.h line 26 · Framework / Proce55 / Linear

## Items2d
`class Items2d : LinkedList`  
Sprite2d.h line 36 · Framework / Proce55 / Linear

## Sprite2d
`class Sprite2d : Handle`  
Sprite2d.h line 281 · Framework / Proce55 / Linear

## Sprites2d
`class Sprites2d : Handles`  
Sprite2d.h line 285 · Framework / Proce55 / Linear
- Holds a list of `Sprite2d`

## Aid
`class Aid : Proce55or`  
VisualAid.h line 455 · Framework / Proce55 / Linear
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## AngleController
`class AngleController : ListItem`  
VisualAid.h line 38 · Framework / Proce55 / Linear
- Uses `Tween`

## CrayonController
`class CrayonController : ListItem`  
VisualAid.h line 349 · Framework / Proce55 / Linear
- Contains [[Canvases/Data and Color#Crayons]]

## DriftingRotatingVisualAid2
`class DriftingRotatingVisualAid2 : Proce55or`  
VisualAid.h line 1394 · Framework / Proce55 / Linear
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## DriftingStretchingRotatingVisualAid2
`class DriftingStretchingRotatingVisualAid2 : Proce55or`  
VisualAid.h line 1504 · Framework / Proce55 / Linear
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## DriftingStretchingVisualAid2
`class DriftingStretchingVisualAid2 : Proce55or`  
VisualAid.h line 1290 · Framework / Proce55 / Linear
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## DriftingVisualAid2
`class DriftingVisualAid2 : Proce55or`  
VisualAid.h line 1189 · Framework / Proce55 / Linear
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## MultiVisualAid
`class MultiVisualAid : Proce55or`  
VisualAid.h line 1617 · Framework / Proce55 / Linear
- Contains [[Canvases/3D#Cartesians]], [[Canvases/OpenGL#DisplayLists]]
- Uses `Blends`, `Crayon`, `GLImage`

## MultiVisualAidDL
`class MultiVisualAidDL : DisplayList`  
VisualAid.h line 1604 · Framework / Proce55 / Linear
- Uses `Cartesian`

## PointController2d
`class PointController2d : ListItem`  
VisualAid.h line 158 · Framework / Proce55 / Linear
- Contains `AngleController`, [[Canvases/3D#Vertices]]
- Uses `Cartesian`, `Tween`, `Vertex`

## SizeController2d
`class SizeController2d : ListItem`  
VisualAid.h line 290 · Framework / Proce55 / Linear
- Contains [[Canvases/3D#Vertices]]

## Visual
`class Visual : Proce55or`  
VisualAid.h line 383 · Framework / Proce55 / Linear
- Contains `AngleController`, `CrayonController`, `PointController2d`, `SizeController2d`
- References `Presentation`
- Uses `Blends`, `Cartesian`, `GLImage`
- 1 derived class

## VisualAid
`class VisualAid : Proce55or`  
VisualAid.h line 485 · Framework / Proce55 / Linear
- References `Presentation`
- Uses `Blends`, `Crayon`, `GLImage`
- 2 derived classes

## VisualAid2
`class VisualAid2 : Proce55or`  
VisualAid.h line 608 · Framework / Proce55 / Linear
- Uses `Blends`, `Crayon`, `GLImage`
- 1 derived class

## VisualAidAdditive
`class VisualAidAdditive : VisualAid`  
VisualAid.h line 598 · Framework / Proce55 / Linear
- 1 derived class

## VisualAids
`class VisualAids : LinkedList`  
VisualAid.h line 592 · Framework / Proce55 / Linear
- Holds a list of `VisualAid`

## VisualRotated
`class VisualRotated : Proce55or`  
VisualAid.h line 721 · Framework / Proce55 / Linear
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## VisualSkewed
`class VisualSkewed : Proce55or`  
VisualAid.h line 843 · Framework / Proce55 / Linear
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## WanderingVisualAid2
`class WanderingVisualAid2 : Proce55or`  
VisualAid.h line 1094 · Framework / Proce55 / Linear
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## WobblingVisualAid2
`class WobblingVisualAid2 : Proce55or`  
VisualAid.h line 998 · Framework / Proce55 / Linear
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`
- 1 derived class

## Floating1GlobalProce55Calculator
`struct Floating1GlobalProce55Calculator : GlobalProce55Calculator`  
Proce55Controller.h line 98 · Framework / Proce55 / Proce55ors

## FloatingGlobalProce55Calculator
`struct FloatingGlobalProce55Calculator : GlobalProce55Calculator`  
Proce55Controller.h line 107 · Framework / Proce55 / Proce55ors
- 1 derived class

## GlobalProce55Calculator
`struct GlobalProce55Calculator : ListItem`  
Proce55Controller.h line 93 · Framework / Proce55 / Proce55ors
- 3 derived classes

## GlobalProce55Calculators
`struct GlobalProce55Calculators : LinkedList`  
Proce55Controller.h line 138 · Framework / Proce55 / Proce55ors
- Holds a list of `GlobalProce55Calculator`

## GlobalProce55Controller
`struct GlobalProce55Controller : SimpleGlobalProce55Controller`  
Proce55Controller.h line 197 · Framework / Proce55 / Proce55ors
- Contains `GlobalProce55Calculators`

## GlobalProce55ControllerQueue
`class GlobalProce55ControllerQueue : LinkedList`  
Proce55Controller.h line 220 · Framework / Proce55 / Proce55ors
- Holds a list of `SimpleGlobalProce55Controller`

## IntegerGlobalProce55Calculator
`struct IntegerGlobalProce55Calculator : GlobalProce55Calculator`  
Proce55Controller.h line 120 · Framework / Proce55 / Proce55ors
- 1 derived class

## OneWayLoopingGlobalProce55Controller
`struct OneWayLoopingGlobalProce55Controller : SimpleGlobalProce55Controller`  
Proce55Controller.h line 153 · Framework / Proce55 / Proce55ors

## OscillatingGlobalProce55Controller
`struct OscillatingGlobalProce55Controller : SimpleGlobalProce55Controller`  
Proce55Controller.h line 164 · Framework / Proce55 / Proce55ors

## Proce55Controller
`struct Proce55Controller`  
Proce55Controller.h line 21 · Framework / Proce55 / Proce55ors
- Contains [[Canvases/Data and Color#Variables]]

## SimpleGlobalProce55Controller
`struct SimpleGlobalProce55Controller : ListItem`  
Proce55Controller.h line 147 · Framework / Proce55 / Proce55ors
- Contains `GlobalProce55Calculators`
- 3 derived classes

## TweenfGlobalProce55Calculator
`struct TweenfGlobalProce55Calculator : FloatingGlobalProce55Calculator`  
Proce55Controller.h line 130 · Framework / Proce55 / Proce55ors

## TweenifGlobalProce55Calculator
`struct TweenifGlobalProce55Calculator : IntegerGlobalProce55Calculator`  
Proce55Controller.h line 134 · Framework / Proce55 / Proce55ors

## FarWorldArea
`class FarWorldArea : ListItem`  
Proce55or.h line 719 · Framework / Proce55 / Proce55ors
- Contains `Proce55ors`
- Uses `Cartesian`

## FarWorldAreaHandle
`class FarWorldAreaHandle : ListItem`  
Proce55or.h line 723 · Framework / Proce55 / Proce55ors
- References `FarWorldArea`

## FarWorldAreaHandles
`class FarWorldAreaHandles : LinkedList`  
Proce55or.h line 723 · Framework / Proce55 / Proce55ors
- Holds a list of `FarWorldAreaHandle`

## FarWorldAreas
`class FarWorldAreas : LinkedList`  
Proce55or.h line 723 · Framework / Proce55 / Proce55ors
- Holds a list of `FarWorldArea`

## FarWorldStorage
`class FarWorldStorage : ListItem`  
Proce55or.h line 726 · Framework / Proce55 / Proce55ors
- Contains [[Canvases/Data and Color#ZIndexed]]
- Uses `Cartesian`

## FarWorldStorageHandle
`class FarWorldStorageHandle : ListItem`  
Proce55or.h line 769 · Framework / Proce55 / Proce55ors
- References `FarWorldStorage`

## FarWorldStorageHandles
`class FarWorldStorageHandles : LinkedList`  
Proce55or.h line 769 · Framework / Proce55 / Proce55ors
- Holds a list of `FarWorldStorageHandle`

## FarWorldStorages
`class FarWorldStorages : LinkedList`  
Proce55or.h line 769 · Framework / Proce55 / Proce55ors
- Holds a list of `FarWorldStorage`

## MovingProce55orDebugger
`class MovingProce55orDebugger : Proce55or`  
Proce55or.h line 600 · Framework / Proce55 / Proce55ors

## Proce55or
`class Proce55or : ListItem`  
Proce55or.h line 71 · Framework / Proce55 / Proce55ors
- Contains `Proce55Controller`, [[Canvases/2D#ScreenPosition]], `ZoneData`
- References [[Canvases/Core and Platform#GLWindow]], `Presentation`, `Proce55ors`
- Uses `Cartesian`, `Cartesiand`
- 110 derived classes

## Proce55orDebugger
`class Proce55orDebugger : Proce55or`  
Proce55or.h line 577 · Framework / Proce55 / Proce55ors

## Proce55orHandle
`class Proce55orHandle : ListItem`  
Proce55or.h line 260 · Framework / Proce55 / Proce55ors
- References `Proce55or`

## Proce55orHandles
`class Proce55orHandles : LinkedList`  
Proce55or.h line 260 · Framework / Proce55 / Proce55ors
- Holds a list of `Proce55orHandle`

## Proce55ors
`class Proce55ors : LinkedList`  
Proce55or.h line 260 · Framework / Proce55 / Proce55ors
- Holds a list of `Proce55or`
- References [[Canvases/Core and Platform#GLWindow]]
- Uses `Cartesian`, `Cartesiand`

## ZoneData
`struct ZoneData`  
Proce55or.h line 42 · Framework / Proce55 / Proce55ors

## Proce55orGroup
`class Proce55orGroup : ListItem`  
Proce55orGroup.h line 19 · Framework / Proce55 / Proce55ors
- Contains `Proce55ors`

## Proce55orGroups
`class Proce55orGroups : LinkedList`  
Proce55orGroup.h line 30 · Framework / Proce55 / Proce55ors
- Holds a list of `Proce55orGroup`

## Audio (in Audio)
Defined in [[Canvases/Audio#Audio]] (Audio.h line 2037).

## Cartesians (in 3D)
Defined in [[Canvases/3D#Cartesians]] (Cartesian.h line 565).

## CompositeImages (in 2D)
Defined in [[Canvases/2D#CompositeImages]] (CompositeImage.h line 335).

## Crayons (in Data and Color)
Defined in [[Canvases/Data and Color#Crayons]] (Crayon.h line 839).

## Delay (in Core and Platform)
Defined in [[Canvases/Core and Platform#Delay]] (Delay.h line 25).

## DisplayList (in OpenGL)
Defined in [[Canvases/OpenGL#DisplayList]] (DisplayList.h line 63).

## DisplayLists (in OpenGL)
Defined in [[Canvases/OpenGL#DisplayLists]] (DisplayList.h line 136).

## Doubles (in Data and Color)
Defined in [[Canvases/Data and Color#Doubles]] (Numbers.h line 288).

## FBOColor (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColor]] (FBO.h line 1036).

## FBOColorDepth (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColorDepth]] (FBO.h line 1115).

## FDP2d (in Physics)
Defined in [[Canvases/Physics#FDP2d]] (FDP2d.h line 155).

## FDPNode (in Physics)
Defined in [[Canvases/Physics#FDPNode]] (FDP2d.h line 106).

## Film (in 2D)
Defined in [[Canvases/2D#Film]] (Film.h line 34).

## GLQuads (in OpenGL)
Defined in [[Canvases/OpenGL#GLQuads]] (GLPrimitives.h line 87).

## GLSLShader (in OpenGL)
Defined in [[Canvases/OpenGL#GLSLShader]] (GLSL2Shader.h line 27).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## GLWindowManager (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindowManager]] (GLWindow.h line 229).

## Handle (in Data and Color)
Defined in [[Canvases/Data and Color#Handle]] (ListItem.h line 83).

## Handles (in Data and Color)
Defined in [[Canvases/Data and Color#Handles]] (LinkedList.h line 453).

## ImmediateModel (in 3D)
Defined in [[Canvases/3D#ImmediateModel]] (Model.h line 74).

## LookAtPerspective (in 3D)
Defined in [[Canvases/3D#LookAtPerspective]] (LookAtPerspective.h line 38).

## MapPosition (in 2D)
Defined in [[Canvases/2D#MapPosition]] (MapPosition.h line 18).

## matrix2d (in Core and Platform)
Defined in [[Canvases/Core and Platform#matrix2d]] (macros.h line 105).

## mPolygon (in 3D)
Defined in [[Canvases/3D#mPolygon]] (Polygon.h line 40).

## MultiColorMultiPointSprites (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#MultiColorMultiPointSprites]] (MultiPointSprite.h line 255).

## NamedHandle (in Data and Color)
Defined in [[Canvases/Data and Color#NamedHandle]] (ListItem.h line 105).

## PanningWrappingMultiVBODetailSets (in OpenGL)
Defined in [[Canvases/OpenGL#PanningWrappingMultiVBODetailSets]] (PanningWrappingMultiVBODetail.h line 70).

## pBuffer (in OpenGL)
Defined in [[Canvases/OpenGL#pBuffer]] (pBuffer.h line 23).

## ScreenPosition (in 2D)
Defined in [[Canvases/2D#ScreenPosition]] (ScreenPosition.h line 21).

## SoundSequencer (in Audio)
Defined in [[Canvases/Audio#SoundSequencer]] (Audio.h line 2110).

## Substance (in 3D)
Defined in [[Canvases/3D#Substance]] (Chemistry.h line 35).

## TexFont (in Fonts)
Defined in [[Canvases/Fonts#TexFont]] (TexFont.h line 71).

## Variable (in Data and Color)
Defined in [[Canvases/Data and Color#Variable]] (Variable.h line 26).

## Variables (in Data and Color)
Defined in [[Canvases/Data and Color#Variables]] (Variable.h line 145).

## VBO (in OpenGL)
Defined in [[Canvases/OpenGL#VBO]] (OldVBO.h line 86).

## VBONormalsPolysGroup (in OpenGL)
Defined in [[Canvases/OpenGL#VBONormalsPolysGroup]] (VBOGroup.h line 207).

## Vertices (in 3D)
Defined in [[Canvases/3D#Vertices]] (Vertex.h line 943).

## ZIndexed (in Data and Color)
Defined in [[Canvases/Data and Color#ZIndexed]] (ZIndexed.h line 22).

## Zpointer (in Data and Color)
Defined in [[Canvases/Data and Color#Zpointer]] (ZeroTypes.h line 1564).
