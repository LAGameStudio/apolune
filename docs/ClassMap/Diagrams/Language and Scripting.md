---
title: Language and Scripting diagrams
tags: [class-map, mermaid]
---

# Language and Scripting: class diagrams

Mermaid class diagrams for the Language and Scripting subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Language and Scripting|Open the canvas]] · [[Home|Subsystem map]]

## Language (part 1 of 5)
3 classes from FastGUIProcessors.h.

```mermaid
classDiagram
  direction LR
  namespace file_FastGUIProcessors_h {
    class fx_FastGUIButtonScriptable
    class fx_FastGUIIconScriptable
    class fx_FastGUITextScriptable
  }
  class ScriptableProce55or
  style ScriptableProce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexFont
  style TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  ScriptableProce55or <|-- fx_FastGUIButtonScriptable
  ScriptableProce55or <|-- fx_FastGUIIconScriptable
  ScriptableProce55or <|-- fx_FastGUITextScriptable
  fx_FastGUIButtonScriptable o-- TexFont
  fx_FastGUITextScriptable o-- TexFont
```

## Language (part 2 of 5)
70 classes from Functions.h.

```mermaid
classDiagram
  direction LR
  namespace file_Functions_h {
    class BoundArea
    class BoundBoolEqual
    class BoundBoolEven
    class BoundBoolLess
    class BoundBoolLessEqual
    class BoundBoolMore
    class BoundBoolMoreEqual
    class BoundBoolOdd
    class BoundCartesianH
    class BoundCartesianW
    class BoundCartesianX
    class BoundCartesianX2
    class BoundCartesianY
    class BoundCartesianY2
    class BoundCircle
    class BoundCircleFilled
    class BoundCrayonA
    class BoundCrayonB
    class BoundCrayonG
    class BoundCrayonG255
    class BoundCrayonR
    class BoundCrayonR255
    class BoundDiscard
    class BoundFunction
    class BoundFunctions
    class BoundLinewidth
    class BoundMathAdd
    class BoundMathDeg
    class BoundMathDice
    class BoundMathDiv
    class BoundMathGreatest
    class BoundMathLeast
    class BoundMathLerp
    class BoundMathMod
    class BoundMathMul
    class BoundMathPseudo
    class BoundMathRad
    class BoundMathRandom
    class BoundMathRange
    class BoundMathSub
    class BoundPresentation
    class BoundRectangle
    class BoundStretch
    class BoundStringChar
    class BoundStringConcat
    class BoundStringConcatLine
    class BoundStringDecimal
    class BoundStringInteger
    class BoundStringLine
    class BoundStringLines
    class BoundStringLoad
    class BoundStringMatches
    class BoundStringReplace
    class BoundStringReplace1
    class BoundStringSave
    class BoundStringWord
    class BoundStringWords
    class BoundTweenInstant
    class BoundTypeBlend
    class BoundTypeCartesian
    class BoundTypeCrayon
    class BoundTypeDecimal
    class BoundTypeImage
    class BoundTypeInteger
    class BoundTypeIs
    class BoundTypeString
    class BoundTypeTween
    class BoundWindow
    class FunctionStore
    class GLWindowScriptable
  }
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class HashStore
  style HashStore fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PackedString
  style PackedString fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PresentationScriptable
  style PresentationScriptable fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Variadic
  style Variadic fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<LinkedList>> BoundFunctions
  <<ListItem>> FunctionStore
  BoundFunction *-- PackedString
  BoundFunction *-- Variadic
  BoundFunction <|-- BoundArea
  BoundFunction <|-- BoundBoolEqual
  BoundFunction <|-- BoundBoolEven
  BoundFunction <|-- BoundBoolLess
  BoundFunction <|-- BoundBoolLessEqual
  BoundFunction <|-- BoundBoolMore
  BoundFunction <|-- BoundBoolMoreEqual
  BoundFunction <|-- BoundBoolOdd
  BoundFunction <|-- BoundCartesianH
  BoundFunction <|-- BoundCartesianW
  BoundFunction <|-- BoundCartesianX
  BoundFunction <|-- BoundCartesianX2
  BoundFunction <|-- BoundCartesianY
  BoundFunction <|-- BoundCartesianY2
  BoundFunction <|-- BoundCircle
  BoundFunction <|-- BoundCircleFilled
  BoundFunction <|-- BoundCrayonA
  BoundFunction <|-- BoundCrayonB
  BoundFunction <|-- BoundCrayonG
  BoundFunction <|-- BoundCrayonG255
  BoundFunction <|-- BoundCrayonR
  BoundFunction <|-- BoundCrayonR255
  BoundFunction <|-- BoundDiscard
  BoundFunction <|-- BoundLinewidth
  BoundFunction <|-- BoundMathAdd
  BoundFunction <|-- BoundMathDeg
  BoundFunction <|-- BoundMathDice
  BoundFunction <|-- BoundMathDiv
  BoundFunction <|-- BoundMathGreatest
  BoundFunction <|-- BoundMathLeast
  BoundFunction <|-- BoundMathLerp
  BoundFunction <|-- BoundMathMod
  BoundFunction <|-- BoundMathMul
  BoundFunction <|-- BoundMathPseudo
  BoundFunction <|-- BoundMathRad
  BoundFunction <|-- BoundMathRandom
  BoundFunction <|-- BoundMathRange
  BoundFunction <|-- BoundMathSub
  BoundFunction <|-- BoundPresentation
  BoundFunction <|-- BoundRectangle
  BoundFunction <|-- BoundStretch
  BoundFunction <|-- BoundStringChar
  BoundFunction <|-- BoundStringConcat
  BoundFunction <|-- BoundStringConcatLine
  BoundFunction <|-- BoundStringDecimal
  BoundFunction <|-- BoundStringInteger
  BoundFunction <|-- BoundStringLine
  BoundFunction <|-- BoundStringLines
  BoundFunction <|-- BoundStringLoad
  BoundFunction <|-- BoundStringMatches
  BoundFunction <|-- BoundStringReplace
  BoundFunction <|-- BoundStringReplace1
  BoundFunction <|-- BoundStringSave
  BoundFunction <|-- BoundStringWord
  BoundFunction <|-- BoundStringWords
  BoundFunction <|-- BoundTweenInstant
  BoundFunction <|-- BoundTypeBlend
  BoundFunction <|-- BoundTypeCartesian
  BoundFunction <|-- BoundTypeCrayon
  BoundFunction <|-- BoundTypeDecimal
  BoundFunction <|-- BoundTypeImage
  BoundFunction <|-- BoundTypeInteger
  BoundFunction <|-- BoundTypeIs
  BoundFunction <|-- BoundTypeString
  BoundFunction <|-- BoundTypeTween
  BoundFunction <|-- BoundWindow
  BoundFunctions "1" *-- "many" BoundFunction : list
  BoundPresentation o-- PresentationScriptable
  GLWindow <|-- GLWindowScriptable
  GLWindowScriptable *-- Proce55ors
  HashStore <|-- FunctionStore
```

## Language (part 3 of 5)
46 classes from Functions.h, PresentationScriptable.h.

```mermaid
classDiagram
  direction LR
  namespace file_Functions_h {
    class BoundAudioCue
    class BoundAudioCueLimited
    class BoundAudioCueLimitedLoop
    class BoundAudioCueLoop
    class BoundAudioCueSingleton
    class BoundAudioPlay
    class BoundAudioStop
    class BoundAudioVolumeMaster
    class BoundAudioVolumeMusic
    class BoundAudioVolumeSounds
    class BoundCrayonA255
    class BoundCrayonB255
    class BoundFBOActivate
    class BoundFBODeactivate
    class BoundFBORead
    class BoundFBOReadDepth
    class BoundFBOReadStencil
    class BoundFBOStretch
    class BoundGeoBoxBox
    class BoundGeoBoxBoxIntersection
    class BoundGeoBoxLine
    class BoundGeoDist1d
    class BoundGeoDist2d
    class BoundGeoDist3d
    class BoundGeoLineCircle
    class BoundGeoLineCircleIntersection
    class BoundGeoLineLine
    class BoundGeoLineLineIntersection
    class BoundGeoPointCircle
    class BoundGeoRotate
    class BoundImageName
    class BoundSystemMouse
    class BoundSystemTCPConnect
    class BoundSystemTCPDisconnect
    class BoundSystemTCPListen
    class BoundSystemTCPSend
    class BoundSystemTime
    class BoundSystemTouches
    class BoundSystemURL
    class BoundSystemURLSecured
    class BoundUIVirtual
    class BoundVBOLoad
    class BoundVBOSave
    class BoundVBOView
  }
  namespace file_PresentationScriptable_h {
    class PresentationScriptable
    class ScriptableSlide
  }
  class BoundFunction
  style BoundFunction fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Slide
  style Slide fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> ScriptableSlide
  BoundFunction <|-- BoundAudioCue
  BoundFunction <|-- BoundAudioCueLimited
  BoundFunction <|-- BoundAudioCueLimitedLoop
  BoundFunction <|-- BoundAudioCueLoop
  BoundFunction <|-- BoundAudioCueSingleton
  BoundFunction <|-- BoundAudioPlay
  BoundFunction <|-- BoundAudioStop
  BoundFunction <|-- BoundAudioVolumeMaster
  BoundFunction <|-- BoundAudioVolumeMusic
  BoundFunction <|-- BoundAudioVolumeSounds
  BoundFunction <|-- BoundCrayonA255
  BoundFunction <|-- BoundCrayonB255
  BoundFunction <|-- BoundFBOActivate
  BoundFunction <|-- BoundFBODeactivate
  BoundFunction <|-- BoundFBORead
  BoundFunction <|-- BoundFBOReadDepth
  BoundFunction <|-- BoundFBOReadStencil
  BoundFunction <|-- BoundFBOStretch
  BoundFunction <|-- BoundGeoBoxBox
  BoundFunction <|-- BoundGeoBoxBoxIntersection
  BoundFunction <|-- BoundGeoBoxLine
  BoundFunction <|-- BoundGeoDist1d
  BoundFunction <|-- BoundGeoDist2d
  BoundFunction <|-- BoundGeoDist3d
  BoundFunction <|-- BoundGeoLineCircle
  BoundFunction <|-- BoundGeoLineCircleIntersection
  BoundFunction <|-- BoundGeoLineLine
  BoundFunction <|-- BoundGeoLineLineIntersection
  BoundFunction <|-- BoundGeoPointCircle
  BoundFunction <|-- BoundGeoRotate
  BoundFunction <|-- BoundImageName
  BoundFunction <|-- BoundSystemMouse
  BoundFunction <|-- BoundSystemTCPConnect
  BoundFunction <|-- BoundSystemTCPDisconnect
  BoundFunction <|-- BoundSystemTCPListen
  BoundFunction <|-- BoundSystemTCPSend
  BoundFunction <|-- BoundSystemTime
  BoundFunction <|-- BoundSystemTouches
  BoundFunction <|-- BoundSystemURL
  BoundFunction <|-- BoundSystemURLSecured
  BoundFunction <|-- BoundUIVirtual
  BoundFunction <|-- BoundVBOLoad
  BoundFunction <|-- BoundVBOSave
  BoundFunction <|-- BoundVBOView
  Presentation <|-- PresentationScriptable
  PresentationScriptable o-- ScriptableSlide
  ScriptableSlide o-- PresentationScriptable
  Slide <|-- ScriptableSlide
```

## Language (part 4 of 5)
69 classes from ScriptableFX.h, ScriptableProce55or.h.

```mermaid
classDiagram
  direction LR
  namespace file_ScriptableFX_h {
    class ScriptableAid
    class ScriptableDriftingRotatingVisualAid2
    class ScriptableDriftingStretchingRotatingVisualAid2
    class ScriptableDriftingStretchingVisualAid2
    class ScriptableDriftingVisualAid2
    class ScriptableVisual
    class ScriptableVisualAid
    class ScriptableVisualAid2
    class ScriptableVisualAidAdditive
    class ScriptableVisualRotated
    class ScriptableVisualSkewed
    class ScriptableWanderingVisualAid2
    class ScriptableWobblingVisualAid2
    class Scriptablefx_Box
    class Scriptablefx_Circle2d
    class Scriptablefx_CoolButton
    class Scriptablefx_CoolButtonToggle
    class Scriptablefx_CoolRGBAPal4f
    class Scriptablefx_CoolRGBPal3f
    class Scriptablefx_CoolToggle
    class Scriptablefx_CoordPlane
    class Scriptablefx_DirectButton
    class Scriptablefx_FadeIn
    class Scriptablefx_FadeOut
    class Scriptablefx_Film
    class Scriptablefx_FilmIsotrapf
    class Scriptablefx_FilmLineFader
    class Scriptablefx_FilmLoop
    class Scriptablefx_FilmLoopFader
    class Scriptablefx_FloatSelect
    class Scriptablefx_Glow
    class Scriptablefx_Glow2
    class Scriptablefx_Glow3
    class Scriptablefx_IconSelect
    class Scriptablefx_Image
    class Scriptablefx_IntegerSelect
    class Scriptablefx_Knob
    class Scriptablefx_LabeledSlider
    class Scriptablefx_Lightning2d
    class Scriptablefx_LineGraph
    class Scriptablefx_MovingLine
    class Scriptablefx_RangeSelector
    class Scriptablefx_ReadOnlySlider
    class Scriptablefx_Scroller
    class Scriptablefx_SectionalPercentages
    class Scriptablefx_Shader2d
    class Scriptablefx_SimpleRGBPal3f
    class Scriptablefx_TabView
    class Scriptablefx_TexFont
    class Scriptablefx_TexFontBox
    class Scriptablefx_TexFontBoxString
    class Scriptablefx_TexFontCoolButton
    class Scriptablefx_TexFontFader
    class Scriptablefx_TexNumberToggle
    class Scriptablefx_ToggleBox
    class Scriptablefx_ToggleIcon
    class Scriptablefx_TweenSelect
    class Scriptablefx_UglyButton
    class Scriptablefx_UglyCoolButton
    class Scriptablefx_UglyRGBPal
    class Scriptablefx_UglySlider
    class Scriptablefx_UglyText
    class Scriptablefx_UglyTextBox
    class Scriptablefx_UglyToggleBox
    class Scriptablefx_VScroller
    class Scriptablefx_VerticalSlider
    class Scriptablefx_XFade
    class Scriptablefx_XYPad
  }
  class ScriptableProce55or
  class Aid
  style Aid fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class DriftingRotatingVisualAid2
  style DriftingRotatingVisualAid2 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class DriftingStretchingRotatingVisualAid2
  style DriftingStretchingRotatingVisualAid2 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class DriftingStretchingVisualAid2
  style DriftingStretchingVisualAid2 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class DriftingVisualAid2
  style DriftingVisualAid2 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Visual
  style Visual fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VisualAid
  style VisualAid fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VisualAid2
  style VisualAid2 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VisualAidAdditive
  style VisualAidAdditive fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VisualRotated
  style VisualRotated fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VisualSkewed
  style VisualSkewed fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class WanderingVisualAid2
  style WanderingVisualAid2 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class WobblingVisualAid2
  style WobblingVisualAid2 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Box
  style fx_Box fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Circle2d
  style fx_Circle2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolButton
  style fx_CoolButton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolButtonToggle
  style fx_CoolButtonToggle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolRGBAPal4f
  style fx_CoolRGBAPal4f fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolRGBPal3f
  style fx_CoolRGBPal3f fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolToggle
  style fx_CoolToggle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoordPlane
  style fx_CoordPlane fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_DirectButton
  style fx_DirectButton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_FadeIn
  style fx_FadeIn fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_FadeOut
  style fx_FadeOut fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Film
  style fx_Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_FilmIsotrapf
  style fx_FilmIsotrapf fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_FilmLineFader
  style fx_FilmLineFader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_FilmLoop
  style fx_FilmLoop fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_FilmLoopFader
  style fx_FilmLoopFader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_FloatSelect
  style fx_FloatSelect fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Glow
  style fx_Glow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Glow2
  style fx_Glow2 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Glow3
  style fx_Glow3 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_IconSelect
  style fx_IconSelect fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Image
  style fx_Image fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_IntegerSelect
  style fx_IntegerSelect fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Knob
  style fx_Knob fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_LabeledSlider
  style fx_LabeledSlider fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Lightning2d
  style fx_Lightning2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_LineGraph
  style fx_LineGraph fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_MovingLine
  style fx_MovingLine fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_RangeSelector
  style fx_RangeSelector fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_ReadOnlySlider
  style fx_ReadOnlySlider fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Scroller
  style fx_Scroller fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_SectionalPercentages
  style fx_SectionalPercentages fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_Shader2d
  style fx_Shader2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_SimpleRGBPal3f
  style fx_SimpleRGBPal3f fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TabView
  style fx_TabView fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TexFont
  style fx_TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TexFontBox
  style fx_TexFontBox fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TexFontBoxString
  style fx_TexFontBoxString fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TexFontCoolButton
  style fx_TexFontCoolButton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TexFontFader
  style fx_TexFontFader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TexNumberToggle
  style fx_TexNumberToggle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_ToggleBox
  style fx_ToggleBox fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_ToggleIcon
  style fx_ToggleIcon fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_TweenSelect
  style fx_TweenSelect fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyButton
  style fx_UglyButton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyCoolButton
  style fx_UglyCoolButton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyRGBPal
  style fx_UglyRGBPal fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglySlider
  style fx_UglySlider fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyText
  style fx_UglyText fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyTextBox
  style fx_UglyTextBox fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyToggleBox
  style fx_UglyToggleBox fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_VScroller
  style fx_VScroller fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_VerticalSlider
  style fx_VerticalSlider fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_XFade
  style fx_XFade fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_XYPad
  style fx_XYPad fill:#e6e6e6,stroke:#9a9a9a,color:#555
  Aid <|-- ScriptableAid
  DriftingRotatingVisualAid2 <|-- ScriptableDriftingRotatingVisualAid2
  DriftingStretchingRotatingVisualAid2 <|-- ScriptableDriftingStretchingRotatingVisualAid2
  DriftingStretchingVisualAid2 <|-- ScriptableDriftingStretchingVisualAid2
  DriftingVisualAid2 <|-- ScriptableDriftingVisualAid2
  Proce55or <|-- ScriptableProce55or
  Visual <|-- ScriptableVisual
  VisualAid <|-- ScriptableVisualAid
  VisualAid2 <|-- ScriptableVisualAid2
  VisualAidAdditive <|-- ScriptableVisualAidAdditive
  VisualRotated <|-- ScriptableVisualRotated
  VisualSkewed <|-- ScriptableVisualSkewed
  WanderingVisualAid2 <|-- ScriptableWanderingVisualAid2
  WobblingVisualAid2 <|-- ScriptableWobblingVisualAid2
  fx_Box <|-- Scriptablefx_Box
  fx_Circle2d <|-- Scriptablefx_Circle2d
  fx_CoolButton <|-- Scriptablefx_CoolButton
  fx_CoolButtonToggle <|-- Scriptablefx_CoolButtonToggle
  fx_CoolRGBAPal4f <|-- Scriptablefx_CoolRGBAPal4f
  fx_CoolRGBPal3f <|-- Scriptablefx_CoolRGBPal3f
  fx_CoolToggle <|-- Scriptablefx_CoolToggle
  fx_CoordPlane <|-- Scriptablefx_CoordPlane
  fx_DirectButton <|-- Scriptablefx_DirectButton
  fx_FadeIn <|-- Scriptablefx_FadeIn
  fx_FadeOut <|-- Scriptablefx_FadeOut
  fx_Film <|-- Scriptablefx_Film
  fx_FilmIsotrapf <|-- Scriptablefx_FilmIsotrapf
  fx_FilmLineFader <|-- Scriptablefx_FilmLineFader
  fx_FilmLoop <|-- Scriptablefx_FilmLoop
  fx_FilmLoopFader <|-- Scriptablefx_FilmLoopFader
  fx_FloatSelect <|-- Scriptablefx_FloatSelect
  fx_Glow <|-- Scriptablefx_Glow
  fx_Glow2 <|-- Scriptablefx_Glow2
  fx_Glow3 <|-- Scriptablefx_Glow3
  fx_IconSelect <|-- Scriptablefx_IconSelect
  fx_Image <|-- Scriptablefx_Image
  fx_IntegerSelect <|-- Scriptablefx_IntegerSelect
  fx_Knob <|-- Scriptablefx_Knob
  fx_LabeledSlider <|-- Scriptablefx_LabeledSlider
  fx_Lightning2d <|-- Scriptablefx_Lightning2d
  fx_LineGraph <|-- Scriptablefx_LineGraph
  fx_MovingLine <|-- Scriptablefx_MovingLine
  fx_RangeSelector <|-- Scriptablefx_RangeSelector
  fx_ReadOnlySlider <|-- Scriptablefx_ReadOnlySlider
  fx_Scroller <|-- Scriptablefx_Scroller
  fx_SectionalPercentages <|-- Scriptablefx_SectionalPercentages
  fx_Shader2d <|-- Scriptablefx_Shader2d
  fx_SimpleRGBPal3f <|-- Scriptablefx_SimpleRGBPal3f
  fx_TabView <|-- Scriptablefx_TabView
  fx_TexFont <|-- Scriptablefx_TexFont
  fx_TexFontBox <|-- Scriptablefx_TexFontBox
  fx_TexFontBoxString <|-- Scriptablefx_TexFontBoxString
  fx_TexFontCoolButton <|-- Scriptablefx_TexFontCoolButton
  fx_TexFontFader <|-- Scriptablefx_TexFontFader
  fx_TexNumberToggle <|-- Scriptablefx_TexNumberToggle
  fx_ToggleBox <|-- Scriptablefx_ToggleBox
  fx_ToggleIcon <|-- Scriptablefx_ToggleIcon
  fx_TweenSelect <|-- Scriptablefx_TweenSelect
  fx_UglyButton <|-- Scriptablefx_UglyButton
  fx_UglyCoolButton <|-- Scriptablefx_UglyCoolButton
  fx_UglyRGBPal <|-- Scriptablefx_UglyRGBPal
  fx_UglySlider <|-- Scriptablefx_UglySlider
  fx_UglyText <|-- Scriptablefx_UglyText
  fx_UglyTextBox <|-- Scriptablefx_UglyTextBox
  fx_UglyToggleBox <|-- Scriptablefx_UglyToggleBox
  fx_VScroller <|-- Scriptablefx_VScroller
  fx_VerticalSlider <|-- Scriptablefx_VerticalSlider
  fx_XFade <|-- Scriptablefx_XFade
  fx_XYPad <|-- Scriptablefx_XYPad
```

## Language (part 5 of 5)
24 classes from Scripting.h, Variadics.h.

```mermaid
classDiagram
  direction LR
  namespace file_Scripting_h {
    class CodeBlock
    class CodeBlockAssignment
    class CodeBlockElse
    class CodeBlockElses
    class CodeBlockExecute
    class CodeBlockInvoke
    class CodeBlockWhen
    class CodeBlockWith
    class CodeBlocks
    class CodeExecutionStack
    class CodeExecutionStackItem
    class CodeExpression
    class CodeReference
    class Consulate
    class Procedure
    class ProcedureStore
    class Procedures
    class Script
    class Scripts
  }
  namespace file_Variadics_h {
    class VariableStore
    class Variadic
    class VariadicHandle
    class VariadicHandles
    class Variadics
  }
  class BoundFunction
  style BoundFunction fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Float
  style Float fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Floats
  style Floats fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class HashStore
  style HashStore fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateModel
  style ImmediateModel fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Integer
  style Integer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class KeyValuePair
  style KeyValuePair fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Numbers
  style Numbers fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class PackedString
  style PackedString fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class mPolygon
  style mPolygon fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> CodeBlock
  <<ListItem>> CodeBlockAssignment
  <<ListItem>> CodeBlockElse
  <<LinkedList>> CodeBlockElses
  <<ListItem>> CodeBlockExecute
  <<ListItem>> CodeBlockInvoke
  <<ListItem>> CodeBlockWhen
  <<ListItem>> CodeBlockWith
  <<LinkedList>> CodeBlocks
  <<LinkedList>> CodeExecutionStack
  <<ListItem>> CodeExecutionStackItem
  <<ListItem>> CodeExpression
  <<ListItem>> CodeReference
  <<ListItem>> Procedure
  <<ListItem>> ProcedureStore
  <<LinkedList>> Procedures
  <<ListItem>> Script
  <<LinkedList>> Scripts
  <<ListItem>> VariableStore
  <<ListItem>> Variadic
  <<Handle>> VariadicHandle
  <<LinkedList>> VariadicHandles
  <<LinkedList>> Variadics
  CodeBlock <|-- CodeBlockAssignment
  CodeBlock <|-- CodeBlockExecute
  CodeBlock <|-- CodeBlockInvoke
  CodeBlock <|-- CodeBlockWhen
  CodeBlock <|-- CodeBlockWith
  CodeBlockAssignment *-- CodeExpression
  CodeBlockAssignment *-- CodeReference
  CodeBlockElse *-- CodeBlocks
  CodeBlockElse *-- CodeExpression
  CodeBlockElses "1" *-- "many" CodeBlockElse : list
  CodeBlockExecute o-- Procedure
  CodeBlockInvoke o-- BoundFunction
  CodeBlockWhen *-- CodeBlockElses
  CodeBlockWhen *-- CodeBlocks
  CodeBlockWhen *-- CodeExpression
  CodeBlocks "1" *-- "many" CodeBlock : list
  CodeBlocks o-- CodeBlockWhen
  CodeExecutionStack "1" *-- "many" CodeExecutionStackItem : list
  CodeExecutionStackItem o-- CodeBlock
  CodeExecutionStackItem o-- CodeBlocks
  Consulate *-- CodeExecutionStack
  Consulate *-- Scripts
  Consulate o-- Script
  Consulate o-- VariableStore
  HashStore <|-- ProcedureStore
  HashStore <|-- VariableStore
  Procedure *-- CodeBlocks
  Procedure *-- PackedString
  Procedures "1" *-- "many" Procedure : list
  Scripts "1" *-- "many" Script : list
  Variadic *-- Float
  Variadic *-- Floats
  Variadic *-- ImmediateModel
  Variadic *-- Integer
  Variadic *-- KeyValuePair
  Variadic *-- Numbers
  Variadic *-- PackedString
  Variadic o-- mPolygon
  VariadicHandle o-- Variadic
  VariadicHandles "1" *-- "many" VariadicHandle : list
  Variadics "1" *-- "many" Variadic : list
```

## Language / Legacy Ideas
8 classes from ByteEncoder.h, ClassDecoder.h, ClassDeployer.h, RenderProcess.h.

```mermaid
classDiagram
  direction LR
  namespace file_ByteEncoder_h {
    class ByteEncoder
    class ByteProgram
  }
  namespace file_ClassDecoder_h {
    class ClassDecoder
    class ClassDescription
    class ClassDescriptions
  }
  class ClassDeployer
  namespace file_RenderProcess_h {
    class RenderProcess
    class RenderProcesses
  }
  class String
  style String fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class matrix2d
  style matrix2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> ByteProgram
  <<ListItem>> ClassDeployer
  <<ListItem>> ClassDescription
  <<LinkedList>> ClassDescriptions
  <<ListItem>> RenderProcess
  <<LinkedList>> RenderProcesses
  ClassDecoder o-- matrix2d
  ClassDescription o-- ClassDeployer
  ClassDescriptions "1" *-- "many" ClassDescription : list
  RenderProcesses "1" *-- "many" RenderProcess : list
  String <|-- ClassDescription
```
