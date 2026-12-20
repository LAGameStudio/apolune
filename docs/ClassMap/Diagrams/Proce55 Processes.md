---
title: Proce55 Processes diagrams
tags: [class-map, mermaid]
---

# Proce55 Processes: class diagrams

Mermaid class diagrams for the Proce55 Processes subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Proce55 Processes|Open the canvas]] · [[Home|Subsystem map]]

## Proce55 / Controllers and Viewers
20 classes from FireAndForgetLimitedWrappingProce55Viewer2d.h, LimitedProce55Viewer2d.h, LimitedWrappingProce55Viewer2d.h, OrderedProce55Viewer.h, Proce55Viewer2d.h, SimpleZonedProcessors.h, WrappingProce55Viewer2d.h, ZSortedFAFZonedProce55Viewer2d.h, ZSortedFireAndForgetLimitedWrappingProce55Viewer2d.h, ZonedMovingProce55orDebugger.h, ZonedProce55ors.h.

```mermaid
classDiagram
  direction LR
  namespace file_FireAndForgetLimitedWrappingProce55Viewer2d_h {
    class FireAndForgetLimitedWrappingProce55Viewer2d
    class FireAndForgetWrappingProce55Viewer2d
  }
  class LimitedProce55Viewer2d
  class LimitedWrappingProce55Viewer2d
  class OrderedProce55Viewer
  class Proce55Viewer2d
  namespace file_SimpleZonedProcessors_h {
    class Proce55orsGrid
    class Proce55orsGridHandle
    class Proce55orsGridHandles
    class Proce55orsGrids
  }
  class WrappingProce55Viewer2d
  namespace file_ZSortedFAFZonedProce55Viewer2d_h {
    class FAFZonedProce55Viewer2d
    class ZSortableFAFZonedProce55Viewer2d
    class ZSortedFAFZonedProce55Viewer2d
  }
  class ZSortedFireAndForgetLimitedWrappingProce55Viewer2d
  class ZonedMovingProce55orDebugger
  namespace file_ZonedProce55ors_h {
    class ZonedProce55ors
    class ZonedProce55orsGrid
    class ZonedProce55orsHandle
    class ZonedProce55orsList
  }
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Handle
  style Handle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Handles
  style Handles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScreenPosition
  style ScreenPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ZIndexed
  style ZIndexed fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ZoneData
  style ZoneData fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class matrix2d
  style matrix2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Proce55orsGrid
  <<Handle>> Proce55orsGridHandle
  <<LinkedList>> Proce55orsGridHandles
  <<LinkedList>> Proce55orsGrids
  <<ListItem>> ZonedProce55ors
  <<ListItem>> ZonedProce55orsGrid
  <<Handle>> ZonedProce55orsHandle
  <<LinkedList>> ZonedProce55orsList
  FireAndForgetLimitedWrappingProce55Viewer2d <|-- ZSortedFireAndForgetLimitedWrappingProce55Viewer2d
  GLWindow <|-- LimitedProce55Viewer2d
  GLWindow <|-- LimitedWrappingProce55Viewer2d
  GLWindow <|-- OrderedProce55Viewer
  GLWindow <|-- Proce55Viewer2d
  GLWindow <|-- WrappingProce55Viewer2d
  GLWindow <|-- ZSortedFAFZonedProce55Viewer2d
  Handle <|-- ZonedProce55orsHandle
  Handles <|-- ZonedProce55orsList
  LimitedProce55Viewer2d *-- Proce55ors
  LimitedWrappingProce55Viewer2d *-- Proce55ors
  LimitedWrappingProce55Viewer2d <|-- FireAndForgetLimitedWrappingProce55Viewer2d
  OrderedProce55Viewer *-- Proce55ors
  OrderedProce55Viewer o-- Proce55or
  Proce55Viewer2d *-- Proce55ors
  Proce55or <|-- ZonedMovingProce55orDebugger
  Proce55orsGrid *-- Proce55ors
  Proce55orsGrid *-- ZIndexed
  Proce55orsGridHandle o-- Proce55orsGrid
  Proce55orsGridHandles "1" *-- "many" Proce55orsGridHandle : list
  Proce55orsGrids "1" *-- "many" Proce55orsGrid : list
  WrappingProce55Viewer2d *-- Proce55ors
  WrappingProce55Viewer2d <|-- FireAndForgetWrappingProce55Viewer2d
  ZSortedFAFZonedProce55Viewer2d *-- ScreenPosition
  ZSortedFAFZonedProce55Viewer2d *-- ZoneData
  ZSortedFAFZonedProce55Viewer2d *-- ZonedProce55orsGrid
  ZSortedFAFZonedProce55Viewer2d <|-- FAFZonedProce55Viewer2d
  ZSortedFAFZonedProce55Viewer2d <|-- ZSortableFAFZonedProce55Viewer2d
  ZSortedFAFZonedProce55Viewer2d o-- ZonedProce55orsList
  ZonedProce55ors *-- Proce55ors
  ZonedProce55ors *-- ZoneData
  ZonedProce55orsGrid *-- ScreenPosition
  ZonedProce55orsGrid *-- ZoneData
  ZonedProce55orsGrid *-- matrix2d
  ZonedProce55orsGrid o-- GLWindow
  ZonedProce55orsList "1" *-- "many" ZonedProce55orsHandle : list
```

## Proce55 / FX (part 1 of 2)
67 classes from fx_Buttons.h, fx_CircleMenu.h, fx_Film.h, fx_FireAndForget.h, fx_Glow.h, fx_IconSelect.h, fx_Lightning.h, fx_LineGraph.h, fx_List.h, fx_MixedBag.h, fx_Model.h, fx_MultiPointSprite.h, fx_Numbers.h.

```mermaid
classDiagram
  direction LR
  namespace file_fx_Buttons_h {
    class fx_CoolButton
    class fx_CoolButtonToggle
    class fx_CoolToggle
    class fx_DirectButton
    class fx_TexFontCoolButton
    class fx_UglyButton
    class fx_UglyCoolButton
  }
  namespace file_fx_CircleMenu_h {
    class MenuItem
    class MenuItems
    class fx_CircleMenu
    class fx_CircleMenuTest
  }
  namespace file_fx_Film_h {
    class fx_Film
    class fx_FilmIsotrapf
    class fx_FilmLineFader
    class fx_FilmLoop
    class fx_FilmLoopFader
    class fx_MultiFilm
  }
  namespace file_fx_FireAndForget_h {
    class FAFProce55or
    class ZInlineRenderFAF
    class ZonedFAFProce55or
    class ZonedZInlineRenderFAF
    class fx_ExpandContract2Images
    class fx_ExpandContractBurnFader
    class fx_ExpandContractFader
    class fx_ExpandContractFaderFilm
    class fx_ExpandFader
    class fx_FilmPivoted
    class fx_FilmRotated
    class fx_FilmRotatedRect
    class fx_FilmTrap
    class fx_FilmTrapLoop
    class fx_Fizzle
    class fx_Flicker
    class fx_Flicker2Images
    class fx_IsoTrap
    class fx_LegacyExpandContractFader
    class fx_Shoot
    class fx_SpinningExpandContractFader
    class fx_SpinningExpandingFader
    class fx_WanderingExpandFader
  }
  namespace file_fx_Glow_h {
    class fx_Glow
    class fx_Glow2
    class fx_Glow3
    class fx_Image
  }
  namespace file_fx_IconSelect_h {
    class fx_IconSelect
    class fx_IconSelectItem
    class fx_IconSelectItems
  }
  namespace file_fx_Lightning_h {
    class LightningBolt2d
    class LightningBolts2d
    class fx_Lightning2d
    class fx_LightningField
  }
  class fx_LineGraph
  class fx_List
  namespace file_fx_MixedBag_h {
    class fx_Box
    class fx_Circle2d
    class fx_FadeIn
    class fx_FadeOut
    class fx_MatrixText
    class fx_MovingLine
    class fx_WriteText
    class fx_tText
  }
  namespace file_fx_Model_h {
    class fx_EasyModel
    class fx_Model
    class fx_ModelInspector
  }
  class fx_MultiPointSprite
  namespace file_fx_Numbers_h {
    class fx_FloatSelect
    class fx_IntegerSelect
  }
  class Cartesians
  style Cartesians fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FDP2d
  style FDP2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FDPNode
  style FDPNode fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FireAndForgetLimitedWrappingProce55Viewer2d
  style FireAndForgetLimitedWrappingProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLQuads
  style GLQuads fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateModel
  style ImmediateModel fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MapPosition
  style MapPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MultiColorMultiPointSprites
  style MultiColorMultiPointSprites fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PanningWrappingMultiVBODetailSets
  style PanningWrappingMultiVBODetailSets fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScreenPosition
  style ScreenPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Substance
  style Substance fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexFont
  style TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBO
  style VBO fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Variable
  style Variable fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Vertices
  style Vertices fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TexFont
  style fx_TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class mPolygon
  style mPolygon fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> LightningBolt2d
  <<LinkedList>> LightningBolts2d
  <<ListItem>> MenuItem
  <<LinkedList>> MenuItems
  <<ListItem>> fx_IconSelectItem
  <<LinkedList>> fx_IconSelectItems
  FAFProce55or <|-- ZInlineRenderFAF
  FAFProce55or <|-- ZonedFAFProce55or
  FAFProce55or <|-- fx_CircleMenu
  FAFProce55or <|-- fx_ExpandContract2Images
  FAFProce55or <|-- fx_ExpandContractBurnFader
  FAFProce55or <|-- fx_ExpandContractFader
  FAFProce55or <|-- fx_ExpandContractFaderFilm
  FAFProce55or <|-- fx_ExpandFader
  FAFProce55or <|-- fx_FilmPivoted
  FAFProce55or <|-- fx_FilmRotated
  FAFProce55or <|-- fx_FilmRotatedRect
  FAFProce55or <|-- fx_FilmTrap
  FAFProce55or <|-- fx_FilmTrapLoop
  FAFProce55or <|-- fx_Fizzle
  FAFProce55or <|-- fx_Flicker
  FAFProce55or <|-- fx_Flicker2Images
  FAFProce55or <|-- fx_IsoTrap
  FAFProce55or <|-- fx_LegacyExpandContractFader
  FAFProce55or <|-- fx_List
  FAFProce55or <|-- fx_MultiPointSprite
  FAFProce55or <|-- fx_Shoot
  FAFProce55or <|-- fx_SpinningExpandContractFader
  FAFProce55or <|-- fx_SpinningExpandingFader
  FAFProce55or <|-- fx_WanderingExpandFader
  FireAndForgetLimitedWrappingProce55Viewer2d <|-- fx_CircleMenuTest
  LightningBolt2d *-- Cartesians
  LightningBolt2d *-- GLQuads
  LightningBolt2d o-- LightningBolts2d
  LightningBolts2d "1" *-- "many" LightningBolt2d : list
  MenuItem o-- FDPNode
  MenuItems "1" *-- "many" MenuItem : list
  Proce55or <|-- FAFProce55or
  Proce55or <|-- fx_Box
  Proce55or <|-- fx_Circle2d
  Proce55or <|-- fx_CoolButton
  Proce55or <|-- fx_CoolButtonToggle
  Proce55or <|-- fx_CoolToggle
  Proce55or <|-- fx_DirectButton
  Proce55or <|-- fx_EasyModel
  Proce55or <|-- fx_FadeIn
  Proce55or <|-- fx_FadeOut
  Proce55or <|-- fx_Film
  Proce55or <|-- fx_FilmIsotrapf
  Proce55or <|-- fx_FilmLineFader
  Proce55or <|-- fx_FilmLoop
  Proce55or <|-- fx_FilmLoopFader
  Proce55or <|-- fx_FloatSelect
  Proce55or <|-- fx_Glow
  Proce55or <|-- fx_Glow2
  Proce55or <|-- fx_Glow3
  Proce55or <|-- fx_IconSelect
  Proce55or <|-- fx_Image
  Proce55or <|-- fx_IntegerSelect
  Proce55or <|-- fx_Lightning2d
  Proce55or <|-- fx_LightningField
  Proce55or <|-- fx_LineGraph
  Proce55or <|-- fx_MatrixText
  Proce55or <|-- fx_Model
  Proce55or <|-- fx_ModelInspector
  Proce55or <|-- fx_MovingLine
  Proce55or <|-- fx_MultiFilm
  Proce55or <|-- fx_TexFontCoolButton
  Proce55or <|-- fx_UglyButton
  Proce55or <|-- fx_UglyCoolButton
  Proce55or <|-- fx_WriteText
  Proce55or <|-- fx_tText
  ZInlineRenderFAF o-- ScreenPosition
  ZonedFAFProce55or *-- MapPosition
  ZonedFAFProce55or *-- ScreenPosition
  ZonedFAFProce55or <|-- ZonedZInlineRenderFAF
  ZonedZInlineRenderFAF o-- ScreenPosition
  fx_Box *-- Cartesians
  fx_Box o-- Presentation
  fx_Circle2d *-- mPolygon
  fx_CircleMenu *-- FDP2d
  fx_CircleMenu *-- MenuItems
  fx_CircleMenuTest o-- fx_CircleMenu
  fx_EasyModel o-- ImmediateModel
  fx_EasyModel o-- Substance
  fx_EasyModel o-- VBO
  fx_ExpandContractBurnFader *-- ScreenPosition
  fx_ExpandContractFaderFilm o-- Film
  fx_FadeIn o-- Presentation
  fx_FadeOut o-- Presentation
  fx_Film o-- Film
  fx_FilmIsotrapf o-- Film
  fx_FilmLineFader o-- Film
  fx_FilmLoop o-- Film
  fx_FilmLoopFader o-- Film
  fx_FilmPivoted o-- Film
  fx_FilmRotated o-- Film
  fx_FilmRotatedRect o-- Film
  fx_FilmTrap o-- Film
  fx_FilmTrapLoop o-- Film
  fx_Fizzle *-- Proce55or
  fx_FloatSelect o-- TexFont
  fx_FloatSelect o-- fx_TexFont
  fx_Glow o-- Presentation
  fx_Glow o-- Variable
  fx_Glow2 o-- Variable
  fx_Glow3 o-- Variable
  fx_IconSelect *-- fx_IconSelectItems
  fx_IconSelect o-- fx_IconSelectItem
  fx_IconSelectItems "1" *-- "many" fx_IconSelectItem : list
  fx_IntegerSelect o-- TexFont
  fx_IntegerSelect o-- fx_TexFont
  fx_Lightning2d *-- LightningBolts2d
  fx_Lightning2d o-- Film
  fx_LineGraph *-- ScreenPosition
  fx_LineGraph *-- Vertices
  fx_Model o-- ImmediateModel
  fx_Model o-- Substance
  fx_Model o-- VBO
  fx_ModelInspector o-- ImmediateModel
  fx_ModelInspector o-- Substance
  fx_ModelInspector o-- VBO
  fx_MovingLine o-- Presentation
  fx_MultiPointSprite *-- LookAtPerspective
  fx_MultiPointSprite *-- MultiColorMultiPointSprites
  fx_MultiPointSprite *-- PanningWrappingMultiVBODetailSets
  fx_Shoot *-- Proce55or
  fx_TexFontCoolButton o-- TexFont
```

## Proce55 / FX (part 2 of 2)
43 classes from fx_RGBAPal.h, fx_RotaryMenu.h, fx_SectionalPercentages.h, fx_Shader2d.h, fx_Shockwave.h, fx_Sliders.h, fx_Switchers.h, fx_Teletype.h, fx_TexFont.h, fx_Toggles.h, fx_Tweakables.h, fx_Tween.h, fx_UglyText.h, fx_VBOView.h.

```mermaid
classDiagram
  direction LR
  namespace file_fx_RGBAPal_h {
    class fx_CoolRGBAPal4f
    class fx_CoolRGBPal3f
    class fx_SimpleRGBPal3f
    class fx_UglyRGBPal
  }
  namespace file_fx_RotaryMenu_h {
    class RotaryMenuItem
    class RotaryMenuItems
    class fx_RotaryMenu
    class fx_RotaryMenuTest
  }
  class fx_SectionalPercentages
  class fx_Shader2d
  namespace file_fx_Shockwave_h {
    class ShockwaveTest
    class Shockwaver
    class fx_Shockwave
  }
  namespace file_fx_Sliders_h {
    class fx_CoordPlane
    class fx_LabeledSlider
    class fx_RangeSelector
    class fx_ReadOnlySlider
    class fx_UglySlider
    class fx_VerticalSlider
  }
  namespace file_fx_Switchers_h {
    class fx_FBOSwitcher
    class fx_pBufferSwitcher
  }
  class fx_Teletype
  namespace file_fx_TexFont_h {
    class fx_TexFont
    class fx_TexFontBox
    class fx_TexFontBoxString
    class fx_TexFontFader
    class fx_TexNumberToggle
  }
  namespace file_fx_Toggles_h {
    class fx_ToggleBox
    class fx_ToggleIcon
    class fx_UglyToggleBox
  }
  namespace file_fx_Tweakables_h {
    class fx_Knob
    class fx_Presentation
    class fx_Scroller
    class fx_Slide
    class fx_Slides
    class fx_TabView
    class fx_VScroller
    class fx_XFade
    class fx_XYPad
  }
  class fx_TweenSelect
  namespace file_fx_UglyText_h {
    class fx_UglyText
    class fx_UglyTextBox
  }
  class fx_VBOView
  class Cartesians
  style Cartesians fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class CompositeImages
  style CompositeImages fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Delay
  style Delay fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Doubles
  style Doubles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FAFProce55or
  style FAFProce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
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
  class GLWindowManager
  style GLWindowManager fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SoundSequencer
  style SoundSequencer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexFont
  style TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBONormalsPolysGroup
  style VBONormalsPolysGroup fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Variable
  style Variable fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Zpointer
  style Zpointer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class pBuffer
  style pBuffer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> RotaryMenuItem
  <<LinkedList>> RotaryMenuItems
  FAFProce55or <|-- fx_RotaryMenu
  FAFProce55or <|-- fx_Shockwave
  FireAndForgetLimitedWrappingProce55Viewer2d <|-- ShockwaveTest
  FireAndForgetLimitedWrappingProce55Viewer2d <|-- fx_RotaryMenuTest
  Proce55or <|-- Shockwaver
  Proce55or <|-- fx_CoolRGBAPal4f
  Proce55or <|-- fx_CoolRGBPal3f
  Proce55or <|-- fx_CoordPlane
  Proce55or <|-- fx_FBOSwitcher
  Proce55or <|-- fx_Knob
  Proce55or <|-- fx_LabeledSlider
  Proce55or <|-- fx_Presentation
  Proce55or <|-- fx_RangeSelector
  Proce55or <|-- fx_ReadOnlySlider
  Proce55or <|-- fx_Scroller
  Proce55or <|-- fx_SectionalPercentages
  Proce55or <|-- fx_Shader2d
  Proce55or <|-- fx_SimpleRGBPal3f
  Proce55or <|-- fx_Slide
  Proce55or <|-- fx_TabView
  Proce55or <|-- fx_Teletype
  Proce55or <|-- fx_TexFont
  Proce55or <|-- fx_TexFontFader
  Proce55or <|-- fx_ToggleBox
  Proce55or <|-- fx_ToggleIcon
  Proce55or <|-- fx_TweenSelect
  Proce55or <|-- fx_UglyRGBPal
  Proce55or <|-- fx_UglySlider
  Proce55or <|-- fx_UglyText
  Proce55or <|-- fx_UglyTextBox
  Proce55or <|-- fx_UglyToggleBox
  Proce55or <|-- fx_VBOView
  Proce55or <|-- fx_VScroller
  Proce55or <|-- fx_VerticalSlider
  Proce55or <|-- fx_XFade
  Proce55or <|-- fx_XYPad
  Proce55or <|-- fx_pBufferSwitcher
  RotaryMenuItems "1" *-- "many" RotaryMenuItem : list
  Shockwaver o-- FBOColorDepth
  fx_CoolRGBAPal4f o-- TexFont
  fx_CoolRGBPal3f o-- TexFont
  fx_FBOSwitcher o-- FBOColor
  fx_LabeledSlider o-- TexFont
  fx_Presentation *-- fx_Slide
  fx_Presentation *-- fx_Slides
  fx_RotaryMenu *-- RotaryMenuItems
  fx_RotaryMenuTest o-- fx_RotaryMenu
  fx_Scroller o-- Presentation
  fx_SectionalPercentages *-- Doubles
  fx_Shader2d o-- GLSLShader
  fx_Shader2d o-- Variable
  fx_Shockwave o-- FBOColorDepth
  fx_SimpleRGBPal3f o-- TexFont
  fx_Slide *-- Proce55ors
  fx_Slide *-- SoundSequencer
  fx_TabView *-- Cartesians
  fx_TabView o-- GLWindowManager
  fx_TabView o-- Presentation
  fx_Teletype *-- Delay
  fx_Teletype o-- TexFont
  fx_TexFont *-- CompositeImages
  fx_TexFont <|-- fx_TexFontBox
  fx_TexFont <|-- fx_TexFontBoxString
  fx_TexFont <|-- fx_TexNumberToggle
  fx_TexFont o-- GLWindow
  fx_TexFont o-- TexFont
  fx_TexFontFader *-- CompositeImages
  fx_TexFontFader o-- GLWindow
  fx_TexFontFader o-- TexFont
  fx_ToggleBox o-- TexFont
  fx_TweenSelect o-- Zpointer
  fx_VBOView *-- LookAtPerspective
  fx_VBOView o-- FBOColor
  fx_VBOView o-- VBONormalsPolysGroup
  fx_VScroller o-- Presentation
  fx_pBufferSwitcher o-- pBuffer
```

## Proce55 / Linear
34 classes from Presentation.h, Slide.h, Sprite2d.h, VisualAid.h.

```mermaid
classDiagram
  direction LR
  namespace file_Presentation_h {
    class Presentation
    class PresentationHandle
    class PresentationHandles
    class PresentationList
    class Presentations
  }
  namespace file_Slide_h {
    class Slide
    class Slides
  }
  namespace file_Sprite2d_h {
    class Inventory2d
    class InventorySlot2d
    class Item2d
    class Items2d
    class Sprite2d
    class Sprites2d
    class fx_Sprite2d
  }
  namespace file_VisualAid_h {
    class Aid
    class AngleController
    class CrayonController
    class DriftingRotatingVisualAid2
    class DriftingStretchingRotatingVisualAid2
    class DriftingStretchingVisualAid2
    class DriftingVisualAid2
    class MultiVisualAid
    class MultiVisualAidDL
    class PointController2d
    class SizeController2d
    class Visual
    class VisualAid
    class VisualAid2
    class VisualAidAdditive
    class VisualAids
    class VisualRotated
    class VisualSkewed
    class WanderingVisualAid2
    class WobblingVisualAid2
  }
  class Audio
  style Audio fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Cartesians
  style Cartesians fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Crayons
  style Crayons fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class DisplayList
  style DisplayList fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class DisplayLists
  style DisplayLists fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Handle
  style Handle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Handles
  style Handles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class NamedHandle
  style NamedHandle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SoundSequencer
  style SoundSequencer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Vertices
  style Vertices fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> AngleController
  <<ListItem>> CrayonController
  <<LinkedList>> Inventory2d
  <<ListItem>> InventorySlot2d
  <<ListItem>> Item2d
  <<LinkedList>> Items2d
  <<ListItem>> MultiVisualAidDL
  <<ListItem>> PointController2d
  <<Handle>> PresentationHandle
  <<LinkedList>> PresentationHandles
  <<LinkedList>> PresentationList
  <<LinkedList>> Presentations
  <<ListItem>> SizeController2d
  <<ListItem>> Slide
  <<LinkedList>> Slides
  <<ListItem>> Sprite2d
  <<LinkedList>> Sprites2d
  <<LinkedList>> VisualAids
  CrayonController *-- Crayons
  DisplayList <|-- MultiVisualAidDL
  GLWindow <|-- Presentation
  Handle <|-- InventorySlot2d
  Handle <|-- Sprite2d
  Handles <|-- Sprites2d
  Inventory2d "1" *-- "many" InventorySlot2d : list
  MultiVisualAid *-- Cartesians
  MultiVisualAid *-- DisplayLists
  NamedHandle <|-- Item2d
  PointController2d *-- AngleController
  PointController2d *-- Vertices
  Presentation *-- Slides
  Presentation o-- Audio
  Presentation o-- FBOColor
  Presentation o-- Slide
  PresentationHandle o-- Presentation
  PresentationHandles "1" *-- "many" PresentationHandle : list
  PresentationHandles <|-- PresentationList
  Presentations "1" *-- "many" Presentation : list
  Proce55or <|-- Aid
  Proce55or <|-- DriftingRotatingVisualAid2
  Proce55or <|-- DriftingStretchingRotatingVisualAid2
  Proce55or <|-- DriftingStretchingVisualAid2
  Proce55or <|-- DriftingVisualAid2
  Proce55or <|-- MultiVisualAid
  Proce55or <|-- Visual
  Proce55or <|-- VisualAid
  Proce55or <|-- VisualAid2
  Proce55or <|-- VisualRotated
  Proce55or <|-- VisualSkewed
  Proce55or <|-- WanderingVisualAid2
  Proce55or <|-- WobblingVisualAid2
  Proce55or <|-- fx_Sprite2d
  SizeController2d *-- Vertices
  Slide *-- Proce55ors
  Slide *-- SoundSequencer
  Slide o-- Presentation
  Slides o-- Presentation
  Sprites2d "1" *-- "many" Sprite2d : list
  Visual *-- AngleController
  Visual *-- CrayonController
  Visual *-- PointController2d
  Visual *-- SizeController2d
  Visual o-- Presentation
  VisualAid <|-- VisualAidAdditive
  VisualAid o-- Presentation
  VisualAids "1" *-- "many" VisualAid : list
  fx_Sprite2d *-- Cartesians
  fx_Sprite2d *-- Inventory2d
```

## Proce55 / Proce55ors
30 classes from Proce55Controller.h, Proce55or.h, Proce55orGroup.h.

```mermaid
classDiagram
  direction LR
  namespace file_Proce55Controller_h {
    class Floating1GlobalProce55Calculator
    class FloatingGlobalProce55Calculator
    class GlobalProce55Calculator
    class GlobalProce55Calculators
    class GlobalProce55Controller
    class GlobalProce55ControllerQueue
    class IntegerGlobalProce55Calculator
    class OneWayLoopingGlobalProce55Controller
    class OscillatingGlobalProce55Controller
    class Proce55Controller
    class SimpleGlobalProce55Controller
    class TweenfGlobalProce55Calculator
    class TweenifGlobalProce55Calculator
  }
  namespace file_Proce55or_h {
    class FarWorldArea
    class FarWorldAreaHandle
    class FarWorldAreaHandles
    class FarWorldAreas
    class FarWorldStorage
    class FarWorldStorageHandle
    class FarWorldStorageHandles
    class FarWorldStorages
    class MovingProce55orDebugger
    class Proce55or
    class Proce55orDebugger
    class Proce55orHandle
    class Proce55orHandles
    class Proce55ors
    class ZoneData
  }
  namespace file_Proce55orGroup_h {
    class Proce55orGroup
    class Proce55orGroups
  }
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScreenPosition
  style ScreenPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Variables
  style Variables fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ZIndexed
  style ZIndexed fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> FarWorldArea
  <<Handle>> FarWorldAreaHandle
  <<LinkedList>> FarWorldAreaHandles
  <<LinkedList>> FarWorldAreas
  <<ListItem>> FarWorldStorage
  <<Handle>> FarWorldStorageHandle
  <<LinkedList>> FarWorldStorageHandles
  <<LinkedList>> FarWorldStorages
  <<ListItem>> Floating1GlobalProce55Calculator
  <<ListItem>> FloatingGlobalProce55Calculator
  <<ListItem>> GlobalProce55Calculator
  <<LinkedList>> GlobalProce55Calculators
  <<ListItem>> GlobalProce55Controller
  <<LinkedList>> GlobalProce55ControllerQueue
  <<ListItem>> IntegerGlobalProce55Calculator
  <<ListItem>> OneWayLoopingGlobalProce55Controller
  <<ListItem>> OscillatingGlobalProce55Controller
  <<ListItem>> Proce55orGroup
  <<LinkedList>> Proce55orGroups
  <<Handle>> Proce55orHandle
  <<LinkedList>> Proce55orHandles
  <<LinkedList>> Proce55ors
  <<ListItem>> SimpleGlobalProce55Controller
  <<ListItem>> TweenfGlobalProce55Calculator
  <<ListItem>> TweenifGlobalProce55Calculator
  FarWorldArea *-- Proce55ors
  FarWorldAreaHandle o-- FarWorldArea
  FarWorldAreaHandles "1" *-- "many" FarWorldAreaHandle : list
  FarWorldAreas "1" *-- "many" FarWorldArea : list
  FarWorldStorage *-- ZIndexed
  FarWorldStorageHandle o-- FarWorldStorage
  FarWorldStorageHandles "1" *-- "many" FarWorldStorageHandle : list
  FarWorldStorages "1" *-- "many" FarWorldStorage : list
  FloatingGlobalProce55Calculator <|-- TweenfGlobalProce55Calculator
  GlobalProce55Calculator <|-- Floating1GlobalProce55Calculator
  GlobalProce55Calculator <|-- FloatingGlobalProce55Calculator
  GlobalProce55Calculator <|-- IntegerGlobalProce55Calculator
  GlobalProce55Calculators "1" *-- "many" GlobalProce55Calculator : list
  GlobalProce55Controller *-- GlobalProce55Calculators
  GlobalProce55ControllerQueue "1" *-- "many" SimpleGlobalProce55Controller : list
  IntegerGlobalProce55Calculator <|-- TweenifGlobalProce55Calculator
  Proce55Controller *-- Variables
  Proce55or *-- Proce55Controller
  Proce55or *-- ScreenPosition
  Proce55or *-- ZoneData
  Proce55or <|-- MovingProce55orDebugger
  Proce55or <|-- Proce55orDebugger
  Proce55or o-- GLWindow
  Proce55or o-- Presentation
  Proce55or o-- Proce55ors
  Proce55orGroup *-- Proce55ors
  Proce55orGroups "1" *-- "many" Proce55orGroup : list
  Proce55orHandle o-- Proce55or
  Proce55orHandles "1" *-- "many" Proce55orHandle : list
  Proce55ors "1" *-- "many" Proce55or : list
  Proce55ors o-- GLWindow
  SimpleGlobalProce55Controller *-- GlobalProce55Calculators
  SimpleGlobalProce55Controller <|-- GlobalProce55Controller
  SimpleGlobalProce55Controller <|-- OneWayLoopingGlobalProce55Controller
  SimpleGlobalProce55Controller <|-- OscillatingGlobalProce55Controller
```
