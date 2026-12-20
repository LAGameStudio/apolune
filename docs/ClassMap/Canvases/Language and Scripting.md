---
title: Language and Scripting
color: '#da70d6'
tags: [class-map, canvas]
---

**Language and Scripting**: 220 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Language and Scripting|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## fx_FastGUIButtonScriptable
`class fx_FastGUIButtonScriptable : ScriptableProce55or`  
FastGUIProcessors.h line 22 · Framework / Language
- References [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Cartesian`, `Consulate`, `GLImage`

## fx_FastGUIIconScriptable
`class fx_FastGUIIconScriptable : ScriptableProce55or`  
FastGUIProcessors.h line 122 · Framework / Language
- Uses `Blends`, `Cartesian`, `Consulate`, `Crayon`, `GLImage`

## fx_FastGUITextScriptable
`class fx_FastGUITextScriptable : ScriptableProce55or`  
FastGUIProcessors.h line 213 · Framework / Language
- References [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Cartesian`, `Consulate`, `Crayon`

## BoundArea
`class BoundArea : BoundFunction`  
Functions.h line 105 · Framework / Language
- Uses `Cartesian`, `Crayon`

## BoundAudioCue
`class BoundAudioCue : BoundFunction`  
Functions.h line 896 · Framework / Language

## BoundAudioCueLimited
`class BoundAudioCueLimited : BoundFunction`  
Functions.h line 917 · Framework / Language

## BoundAudioCueLimitedLoop
`class BoundAudioCueLimitedLoop : BoundFunction`  
Functions.h line 924 · Framework / Language

## BoundAudioCueLoop
`class BoundAudioCueLoop : BoundFunction`  
Functions.h line 903 · Framework / Language

## BoundAudioCueSingleton
`class BoundAudioCueSingleton : BoundFunction`  
Functions.h line 910 · Framework / Language

## BoundAudioPlay
`class BoundAudioPlay : BoundFunction`  
Functions.h line 882 · Framework / Language

## BoundAudioStop
`class BoundAudioStop : BoundFunction`  
Functions.h line 889 · Framework / Language

## BoundAudioVolumeMaster
`class BoundAudioVolumeMaster : BoundFunction`  
Functions.h line 931 · Framework / Language

## BoundAudioVolumeMusic
`class BoundAudioVolumeMusic : BoundFunction`  
Functions.h line 938 · Framework / Language

## BoundAudioVolumeSounds
`class BoundAudioVolumeSounds : BoundFunction`  
Functions.h line 945 · Framework / Language

## BoundBoolEqual
`class BoundBoolEqual : BoundFunction`  
Functions.h line 435 · Framework / Language

## BoundBoolEven
`class BoundBoolEven : BoundFunction`  
Functions.h line 482 · Framework / Language

## BoundBoolLess
`class BoundBoolLess : BoundFunction`  
Functions.h line 443 · Framework / Language

## BoundBoolLessEqual
`class BoundBoolLessEqual : BoundFunction`  
Functions.h line 459 · Framework / Language

## BoundBoolMore
`class BoundBoolMore : BoundFunction`  
Functions.h line 451 · Framework / Language

## BoundBoolMoreEqual
`class BoundBoolMoreEqual : BoundFunction`  
Functions.h line 467 · Framework / Language

## BoundBoolOdd
`class BoundBoolOdd : BoundFunction`  
Functions.h line 475 · Framework / Language

## BoundCartesianH
`class BoundCartesianH : BoundFunction`  
Functions.h line 599 · Framework / Language

## BoundCartesianW
`class BoundCartesianW : BoundFunction`  
Functions.h line 591 · Framework / Language

## BoundCartesianX
`class BoundCartesianX : BoundFunction`  
Functions.h line 575 · Framework / Language

## BoundCartesianX2
`class BoundCartesianX2 : BoundFunction`  
Functions.h line 607 · Framework / Language

## BoundCartesianY
`class BoundCartesianY : BoundFunction`  
Functions.h line 583 · Framework / Language

## BoundCartesianY2
`class BoundCartesianY2 : BoundFunction`  
Functions.h line 615 · Framework / Language

## BoundCircle
`class BoundCircle : BoundFunction`  
Functions.h line 91 · Framework / Language

## BoundCircleFilled
`class BoundCircleFilled : BoundFunction`  
Functions.h line 98 · Framework / Language

## BoundCrayonA
`class BoundCrayonA : BoundFunction`  
Functions.h line 649 · Framework / Language

## BoundCrayonA255
`class BoundCrayonA255 : BoundFunction`  
Functions.h line 681 · Framework / Language

## BoundCrayonB
`class BoundCrayonB : BoundFunction`  
Functions.h line 641 · Framework / Language

## BoundCrayonB255
`class BoundCrayonB255 : BoundFunction`  
Functions.h line 673 · Framework / Language

## BoundCrayonG
`class BoundCrayonG : BoundFunction`  
Functions.h line 633 · Framework / Language

## BoundCrayonG255
`class BoundCrayonG255 : BoundFunction`  
Functions.h line 665 · Framework / Language

## BoundCrayonR
`class BoundCrayonR : BoundFunction`  
Functions.h line 625 · Framework / Language

## BoundCrayonR255
`class BoundCrayonR255 : BoundFunction`  
Functions.h line 657 · Framework / Language

## BoundDiscard
`class BoundDiscard : BoundFunction`  
Functions.h line 181 · Framework / Language

## BoundFBOActivate
`class BoundFBOActivate : BoundFunction`  
Functions.h line 799 · Framework / Language

## BoundFBODeactivate
`class BoundFBODeactivate : BoundFunction`  
Functions.h line 807 · Framework / Language

## BoundFBORead
`class BoundFBORead : BoundFunction`  
Functions.h line 821 · Framework / Language

## BoundFBOReadDepth
`class BoundFBOReadDepth : BoundFunction`  
Functions.h line 837 · Framework / Language

## BoundFBOReadStencil
`class BoundFBOReadStencil : BoundFunction`  
Functions.h line 829 · Framework / Language

## BoundFBOStretch
`class BoundFBOStretch : BoundFunction`  
Functions.h line 814 · Framework / Language

## BoundFunction
`class BoundFunction : ListItem`  
Functions.h line 37 · Framework / Language
- Contains [[Canvases/Data and Color#PackedString]], `Variadic`
- 110 derived classes

## BoundFunctions
`class BoundFunctions : LinkedList`  
Functions.h line 56 · Framework / Language
- Holds a list of `BoundFunction`

## BoundGeoBoxBox
`class BoundGeoBoxBox : BoundFunction`  
Functions.h line 725 · Framework / Language

## BoundGeoBoxBoxIntersection
`class BoundGeoBoxBoxIntersection : BoundFunction`  
Functions.h line 733 · Framework / Language

## BoundGeoBoxLine
`class BoundGeoBoxLine : BoundFunction`  
Functions.h line 741 · Framework / Language

## BoundGeoDist1d
`class BoundGeoDist1d : BoundFunction`  
Functions.h line 701 · Framework / Language

## BoundGeoDist2d
`class BoundGeoDist2d : BoundFunction`  
Functions.h line 709 · Framework / Language

## BoundGeoDist3d
`class BoundGeoDist3d : BoundFunction`  
Functions.h line 717 · Framework / Language

## BoundGeoLineCircle
`class BoundGeoLineCircle : BoundFunction`  
Functions.h line 773 · Framework / Language

## BoundGeoLineCircleIntersection
`class BoundGeoLineCircleIntersection : BoundFunction`  
Functions.h line 781 · Framework / Language

## BoundGeoLineLine
`class BoundGeoLineLine : BoundFunction`  
Functions.h line 749 · Framework / Language

## BoundGeoLineLineIntersection
`class BoundGeoLineLineIntersection : BoundFunction`  
Functions.h line 757 · Framework / Language

## BoundGeoPointCircle
`class BoundGeoPointCircle : BoundFunction`  
Functions.h line 765 · Framework / Language

## BoundGeoRotate
`class BoundGeoRotate : BoundFunction`  
Functions.h line 789 · Framework / Language

## BoundImageName
`class BoundImageName : BoundFunction`  
Functions.h line 691 · Framework / Language

## BoundLinewidth
`class BoundLinewidth : BoundFunction`  
Functions.h line 190 · Framework / Language

## BoundMathAdd
`class BoundMathAdd : BoundFunction`  
Functions.h line 321 · Framework / Language

## BoundMathDeg
`class BoundMathDeg : BoundFunction`  
Functions.h line 369 · Framework / Language

## BoundMathDice
`class BoundMathDice : BoundFunction`  
Functions.h line 393 · Framework / Language

## BoundMathDiv
`class BoundMathDiv : BoundFunction`  
Functions.h line 337 · Framework / Language

## BoundMathGreatest
`class BoundMathGreatest : BoundFunction`  
Functions.h line 385 · Framework / Language

## BoundMathLeast
`class BoundMathLeast : BoundFunction`  
Functions.h line 377 · Framework / Language

## BoundMathLerp
`class BoundMathLerp : BoundFunction`  
Functions.h line 417 · Framework / Language

## BoundMathMod
`class BoundMathMod : BoundFunction`  
Functions.h line 353 · Framework / Language

## BoundMathMul
`class BoundMathMul : BoundFunction`  
Functions.h line 345 · Framework / Language

## BoundMathPseudo
`class BoundMathPseudo : BoundFunction`  
Functions.h line 409 · Framework / Language

## BoundMathRad
`class BoundMathRad : BoundFunction`  
Functions.h line 361 · Framework / Language

## BoundMathRandom
`class BoundMathRandom : BoundFunction`  
Functions.h line 401 · Framework / Language

## BoundMathRange
`class BoundMathRange : BoundFunction`  
Functions.h line 425 · Framework / Language

## BoundMathSub
`class BoundMathSub : BoundFunction`  
Functions.h line 329 · Framework / Language

## BoundPresentation
`class BoundPresentation : BoundFunction`  
Functions.h line 165 · Framework / Language
- References `PresentationScriptable`

## BoundRectangle
`class BoundRectangle : BoundFunction`  
Functions.h line 116 · Framework / Language
- Uses `Cartesian`, `Crayon`

## BoundStretch
`class BoundStretch : BoundFunction`  
Functions.h line 127 · Framework / Language
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`

## BoundStringChar
`class BoundStringChar : BoundFunction`  
Functions.h line 220 · Framework / Language

## BoundStringConcat
`class BoundStringConcat : BoundFunction`  
Functions.h line 287 · Framework / Language

## BoundStringConcatLine
`class BoundStringConcatLine : BoundFunction`  
Functions.h line 295 · Framework / Language

## BoundStringDecimal
`class BoundStringDecimal : BoundFunction`  
Functions.h line 237 · Framework / Language

## BoundStringInteger
`class BoundStringInteger : BoundFunction`  
Functions.h line 229 · Framework / Language

## BoundStringLine
`class BoundStringLine : BoundFunction`  
Functions.h line 270 · Framework / Language

## BoundStringLines
`class BoundStringLines : BoundFunction`  
Functions.h line 279 · Framework / Language

## BoundStringLoad
`class BoundStringLoad : BoundFunction`  
Functions.h line 202 · Framework / Language

## BoundStringMatches
`class BoundStringMatches : BoundFunction`  
Functions.h line 262 · Framework / Language

## BoundStringReplace
`class BoundStringReplace : BoundFunction`  
Functions.h line 303 · Framework / Language

## BoundStringReplace1
`class BoundStringReplace1 : BoundFunction`  
Functions.h line 311 · Framework / Language

## BoundStringSave
`class BoundStringSave : BoundFunction`  
Functions.h line 211 · Framework / Language

## BoundStringWord
`class BoundStringWord : BoundFunction`  
Functions.h line 245 · Framework / Language

## BoundStringWords
`class BoundStringWords : BoundFunction`  
Functions.h line 254 · Framework / Language

## BoundSystemMouse
`class BoundSystemMouse : BoundFunction`  
Functions.h line 998 · Framework / Language

## BoundSystemTCPConnect
`class BoundSystemTCPConnect : BoundFunction`  
Functions.h line 970 · Framework / Language

## BoundSystemTCPDisconnect
`class BoundSystemTCPDisconnect : BoundFunction`  
Functions.h line 991 · Framework / Language

## BoundSystemTCPListen
`class BoundSystemTCPListen : BoundFunction`  
Functions.h line 984 · Framework / Language

## BoundSystemTCPSend
`class BoundSystemTCPSend : BoundFunction`  
Functions.h line 977 · Framework / Language

## BoundSystemTime
`class BoundSystemTime : BoundFunction`  
Functions.h line 1014 · Framework / Language

## BoundSystemTouches
`class BoundSystemTouches : BoundFunction`  
Functions.h line 1006 · Framework / Language

## BoundSystemURL
`class BoundSystemURL : BoundFunction`  
Functions.h line 954 · Framework / Language

## BoundSystemURLSecured
`class BoundSystemURLSecured : BoundFunction`  
Functions.h line 962 · Framework / Language

## BoundTweenInstant
`class BoundTweenInstant : BoundFunction`  
Functions.h line 565 · Framework / Language

## BoundTypeBlend
`class BoundTypeBlend : BoundFunction`  
Functions.h line 523 · Framework / Language

## BoundTypeCartesian
`class BoundTypeCartesian : BoundFunction`  
Functions.h line 547 · Framework / Language

## BoundTypeCrayon
`class BoundTypeCrayon : BoundFunction`  
Functions.h line 539 · Framework / Language

## BoundTypeDecimal
`class BoundTypeDecimal : BoundFunction`  
Functions.h line 507 · Framework / Language

## BoundTypeImage
`class BoundTypeImage : BoundFunction`  
Functions.h line 531 · Framework / Language

## BoundTypeInteger
`class BoundTypeInteger : BoundFunction`  
Functions.h line 499 · Framework / Language

## BoundTypeIs
`class BoundTypeIs : BoundFunction`  
Functions.h line 491 · Framework / Language

## BoundTypeString
`class BoundTypeString : BoundFunction`  
Functions.h line 515 · Framework / Language

## BoundTypeTween
`class BoundTypeTween : BoundFunction`  
Functions.h line 555 · Framework / Language

## BoundUIVirtual
`class BoundUIVirtual : BoundFunction`  
Functions.h line 873 · Framework / Language

## BoundVBOLoad
`class BoundVBOLoad : BoundFunction`  
Functions.h line 847 · Framework / Language

## BoundVBOSave
`class BoundVBOSave : BoundFunction`  
Functions.h line 855 · Framework / Language

## BoundVBOView
`class BoundVBOView : BoundFunction`  
Functions.h line 863 · Framework / Language

## BoundWindow
`class BoundWindow : BoundFunction`  
Functions.h line 156 · Framework / Language

## FunctionStore
`class FunctionStore : HashStore`  
Functions.h line 65 · Framework / Language

## GLWindowScriptable
`class GLWindowScriptable : GLWindow`  
Functions.h line 143 · Framework / Language
- Contains [[Canvases/Proce55 Processes#Proce55ors]]
- Uses `Consulate`

## PresentationScriptable
`class PresentationScriptable : Presentation`  
PresentationScriptable.h line 33 · Framework / Language
- References `ScriptableSlide`
- Uses `Consulate`

## ScriptableSlide
`class ScriptableSlide : Slide`  
PresentationScriptable.h line 23 · Framework / Language
- References `PresentationScriptable`
- Uses `Consulate`

## ScriptableAid
`class ScriptableAid : Aid`  
ScriptableFX.h line 64 · Framework / Language
- Uses `Consulate`

## ScriptableDriftingRotatingVisualAid2
`class ScriptableDriftingRotatingVisualAid2 : DriftingRotatingVisualAid2`  
ScriptableFX.h line 120 · Framework / Language
- Uses `Consulate`

## ScriptableDriftingStretchingRotatingVisualAid2
`class ScriptableDriftingStretchingRotatingVisualAid2 : DriftingStretchingRotatingVisualAid2`  
ScriptableFX.h line 127 · Framework / Language
- Uses `Consulate`

## ScriptableDriftingStretchingVisualAid2
`class ScriptableDriftingStretchingVisualAid2 : DriftingStretchingVisualAid2`  
ScriptableFX.h line 113 · Framework / Language
- Uses `Consulate`

## ScriptableDriftingVisualAid2
`class ScriptableDriftingVisualAid2 : DriftingVisualAid2`  
ScriptableFX.h line 106 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Box
`class Scriptablefx_Box : fx_Box`  
ScriptableFX.h line 162 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Circle2d
`class Scriptablefx_Circle2d : fx_Circle2d`  
ScriptableFX.h line 176 · Framework / Language
- Uses `Consulate`

## Scriptablefx_CoolButton
`class Scriptablefx_CoolButton : fx_CoolButton`  
ScriptableFX.h line 225 · Framework / Language
- Uses `Consulate`

## Scriptablefx_CoolButtonToggle
`class Scriptablefx_CoolButtonToggle : fx_CoolButtonToggle`  
ScriptableFX.h line 260 · Framework / Language
- Uses `Consulate`

## Scriptablefx_CoolRGBAPal4f
`class Scriptablefx_CoolRGBAPal4f : fx_CoolRGBAPal4f`  
ScriptableFX.h line 316 · Framework / Language
- Uses `Consulate`

## Scriptablefx_CoolRGBPal3f
`class Scriptablefx_CoolRGBPal3f : fx_CoolRGBPal3f`  
ScriptableFX.h line 323 · Framework / Language
- Uses `Consulate`

## Scriptablefx_CoolToggle
`class Scriptablefx_CoolToggle : fx_CoolToggle`  
ScriptableFX.h line 267 · Framework / Language
- Uses `Consulate`

## Scriptablefx_CoordPlane
`class Scriptablefx_CoordPlane : fx_CoordPlane`  
ScriptableFX.h line 360 · Framework / Language
- Uses `Consulate`

## Scriptablefx_DirectButton
`class Scriptablefx_DirectButton : fx_DirectButton`  
ScriptableFX.h line 239 · Framework / Language
- Uses `Consulate`

## Scriptablefx_FadeIn
`class Scriptablefx_FadeIn : fx_FadeIn`  
ScriptableFX.h line 500 · Framework / Language
- Uses `Consulate`

## Scriptablefx_FadeOut
`class Scriptablefx_FadeOut : fx_FadeOut`  
ScriptableFX.h line 507 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Film
`class Scriptablefx_Film : fx_Film`  
ScriptableFX.h line 451 · Framework / Language
- Uses `Consulate`

## Scriptablefx_FilmIsotrapf
`class Scriptablefx_FilmIsotrapf : fx_FilmIsotrapf`  
ScriptableFX.h line 479 · Framework / Language
- Uses `Consulate`

## Scriptablefx_FilmLineFader
`class Scriptablefx_FilmLineFader : fx_FilmLineFader`  
ScriptableFX.h line 472 · Framework / Language
- Uses `Consulate`

## Scriptablefx_FilmLoop
`class Scriptablefx_FilmLoop : fx_FilmLoop`  
ScriptableFX.h line 458 · Framework / Language
- Uses `Consulate`

## Scriptablefx_FilmLoopFader
`class Scriptablefx_FilmLoopFader : fx_FilmLoopFader`  
ScriptableFX.h line 465 · Framework / Language
- Uses `Consulate`

## Scriptablefx_FloatSelect
`class Scriptablefx_FloatSelect : fx_FloatSelect`  
ScriptableFX.h line 309 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Glow
`class Scriptablefx_Glow : fx_Glow`  
ScriptableFX.h line 134 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Glow2
`class Scriptablefx_Glow2 : fx_Glow2`  
ScriptableFX.h line 141 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Glow3
`class Scriptablefx_Glow3 : fx_Glow3`  
ScriptableFX.h line 148 · Framework / Language
- Uses `Consulate`

## Scriptablefx_IconSelect
`class Scriptablefx_IconSelect : fx_IconSelect`  
ScriptableFX.h line 295 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Image
`class Scriptablefx_Image : fx_Image`  
ScriptableFX.h line 155 · Framework / Language
- Uses `Consulate`

## Scriptablefx_IntegerSelect
`class Scriptablefx_IntegerSelect : fx_IntegerSelect`  
ScriptableFX.h line 302 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Knob
`class Scriptablefx_Knob : fx_Knob`  
ScriptableFX.h line 381 · Framework / Language
- Uses `Consulate`

## Scriptablefx_LabeledSlider
`class Scriptablefx_LabeledSlider : fx_LabeledSlider`  
ScriptableFX.h line 416 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Lightning2d
`class Scriptablefx_Lightning2d : fx_Lightning2d`  
ScriptableFX.h line 486 · Framework / Language
- Uses `Consulate`

## Scriptablefx_LineGraph
`class Scriptablefx_LineGraph : fx_LineGraph`  
ScriptableFX.h line 493 · Framework / Language
- Uses `Consulate`

## Scriptablefx_MovingLine
`class Scriptablefx_MovingLine : fx_MovingLine`  
ScriptableFX.h line 514 · Framework / Language
- Uses `Consulate`

## Scriptablefx_RangeSelector
`class Scriptablefx_RangeSelector : fx_RangeSelector`  
ScriptableFX.h line 353 · Framework / Language
- Uses `Consulate`

## Scriptablefx_ReadOnlySlider
`class Scriptablefx_ReadOnlySlider : fx_ReadOnlySlider`  
ScriptableFX.h line 437 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Scroller
`class Scriptablefx_Scroller : fx_Scroller`  
ScriptableFX.h line 388 · Framework / Language
- Uses `Consulate`

## Scriptablefx_SectionalPercentages
`class Scriptablefx_SectionalPercentages : fx_SectionalPercentages`  
ScriptableFX.h line 346 · Framework / Language
- Uses `Consulate`

## Scriptablefx_Shader2d
`class Scriptablefx_Shader2d : fx_Shader2d`  
ScriptableFX.h line 409 · Framework / Language
- Uses `Consulate`

## Scriptablefx_SimpleRGBPal3f
`class Scriptablefx_SimpleRGBPal3f : fx_SimpleRGBPal3f`  
ScriptableFX.h line 330 · Framework / Language
- Uses `Consulate`

## Scriptablefx_TabView
`class Scriptablefx_TabView : fx_TabView`  
ScriptableFX.h line 402 · Framework / Language
- Uses `Consulate`

## Scriptablefx_TexFont
`class Scriptablefx_TexFont : fx_TexFont`  
ScriptableFX.h line 183 · Framework / Language
- Uses `Consulate`

## Scriptablefx_TexFontBox
`class Scriptablefx_TexFontBox : fx_TexFontBox`  
ScriptableFX.h line 197 · Framework / Language
- Uses `Consulate`

## Scriptablefx_TexFontBoxString
`class Scriptablefx_TexFontBoxString : fx_TexFontBoxString`  
ScriptableFX.h line 204 · Framework / Language
- Uses `Consulate`

## Scriptablefx_TexFontCoolButton
`class Scriptablefx_TexFontCoolButton : fx_TexFontCoolButton`  
ScriptableFX.h line 253 · Framework / Language
- Uses `Consulate`

## Scriptablefx_TexFontFader
`class Scriptablefx_TexFontFader : fx_TexFontFader`  
ScriptableFX.h line 190 · Framework / Language
- Uses `Consulate`

## Scriptablefx_TexNumberToggle
`class Scriptablefx_TexNumberToggle : fx_TexNumberToggle`  
ScriptableFX.h line 211 · Framework / Language
- Uses `Consulate`

## Scriptablefx_ToggleBox
`class Scriptablefx_ToggleBox : fx_ToggleBox`  
ScriptableFX.h line 274 · Framework / Language
- Uses `Consulate`

## Scriptablefx_ToggleIcon
`class Scriptablefx_ToggleIcon : fx_ToggleIcon`  
ScriptableFX.h line 281 · Framework / Language
- Uses `Consulate`

## Scriptablefx_TweenSelect
`class Scriptablefx_TweenSelect : fx_TweenSelect`  
ScriptableFX.h line 374 · Framework / Language
- Uses `Consulate`

## Scriptablefx_UglyButton
`class Scriptablefx_UglyButton : fx_UglyButton`  
ScriptableFX.h line 246 · Framework / Language
- Uses `Consulate`

## Scriptablefx_UglyCoolButton
`class Scriptablefx_UglyCoolButton : fx_UglyCoolButton`  
ScriptableFX.h line 232 · Framework / Language
- Uses `Consulate`

## Scriptablefx_UglyRGBPal
`class Scriptablefx_UglyRGBPal : fx_UglyRGBPal`  
ScriptableFX.h line 337 · Framework / Language
- Uses `Consulate`

## Scriptablefx_UglySlider
`class Scriptablefx_UglySlider : fx_UglySlider`  
ScriptableFX.h line 423 · Framework / Language
- Uses `Consulate`

## Scriptablefx_UglyText
`class Scriptablefx_UglyText : fx_UglyText`  
ScriptableFX.h line 444 · Framework / Language
- Uses `Consulate`

## Scriptablefx_UglyTextBox
`class Scriptablefx_UglyTextBox : fx_UglyTextBox`  
ScriptableFX.h line 169 · Framework / Language
- Uses `Consulate`

## Scriptablefx_UglyToggleBox
`class Scriptablefx_UglyToggleBox : fx_UglyToggleBox`  
ScriptableFX.h line 288 · Framework / Language
- Uses `Consulate`

## Scriptablefx_VerticalSlider
`class Scriptablefx_VerticalSlider : fx_VerticalSlider`  
ScriptableFX.h line 430 · Framework / Language
- Uses `Consulate`

## Scriptablefx_VScroller
`class Scriptablefx_VScroller : fx_VScroller`  
ScriptableFX.h line 395 · Framework / Language
- Uses `Consulate`

## Scriptablefx_XFade
`class Scriptablefx_XFade : fx_XFade`  
ScriptableFX.h line 218 · Framework / Language
- Uses `Consulate`

## Scriptablefx_XYPad
`class Scriptablefx_XYPad : fx_XYPad`  
ScriptableFX.h line 367 · Framework / Language
- Uses `Consulate`

## ScriptableVisual
`class ScriptableVisual : Visual`  
ScriptableFX.h line 43 · Framework / Language
- Uses `Consulate`

## ScriptableVisualAid
`class ScriptableVisualAid : VisualAid`  
ScriptableFX.h line 50 · Framework / Language
- Uses `Consulate`

## ScriptableVisualAid2
`class ScriptableVisualAid2 : VisualAid2`  
ScriptableFX.h line 57 · Framework / Language
- Uses `Consulate`

## ScriptableVisualAidAdditive
`class ScriptableVisualAidAdditive : VisualAidAdditive`  
ScriptableFX.h line 71 · Framework / Language
- Uses `Consulate`

## ScriptableVisualRotated
`class ScriptableVisualRotated : VisualRotated`  
ScriptableFX.h line 78 · Framework / Language
- Uses `Consulate`

## ScriptableVisualSkewed
`class ScriptableVisualSkewed : VisualSkewed`  
ScriptableFX.h line 85 · Framework / Language
- Uses `Consulate`

## ScriptableWanderingVisualAid2
`class ScriptableWanderingVisualAid2 : WanderingVisualAid2`  
ScriptableFX.h line 99 · Framework / Language
- Uses `Consulate`

## ScriptableWobblingVisualAid2
`class ScriptableWobblingVisualAid2 : WobblingVisualAid2`  
ScriptableFX.h line 92 · Framework / Language
- Uses `Consulate`

## ScriptableProce55or
`class ScriptableProce55or : Proce55or`  
ScriptableProce55or.h line 19 · Framework / Language
- Uses `Consulate`
- 3 derived classes

## CodeBlock
`class CodeBlock : ListItem`  
Scripting.h line 61 · Framework / Language
- 5 derived classes

## CodeBlockAssignment
`class CodeBlockAssignment : CodeBlock`  
Scripting.h line 140 · Framework / Language
- Contains `CodeExpression`, `CodeReference`

## CodeBlockElse
`class CodeBlockElse : ListItem`  
Scripting.h line 88 · Framework / Language
- Contains `CodeBlocks`, `CodeExpression`

## CodeBlockElses
`class CodeBlockElses : LinkedList`  
Scripting.h line 104 · Framework / Language
- Holds a list of `CodeBlockElse`

## CodeBlockExecute
`class CodeBlockExecute : CodeBlock`  
Scripting.h line 159 · Framework / Language
- References `Procedure`

## CodeBlockInvoke
`class CodeBlockInvoke : CodeBlock`  
Scripting.h line 151 · Framework / Language
- References `BoundFunction`

## CodeBlocks
`class CodeBlocks : LinkedList`  
Scripting.h line 68 · Framework / Language
- Holds a list of `CodeBlock`
- References `CodeBlockWhen`

## CodeBlockWhen
`class CodeBlockWhen : CodeBlock`  
Scripting.h line 115 · Framework / Language
- Contains `CodeBlockElses`, `CodeBlocks`, `CodeExpression`

## CodeBlockWith
`class CodeBlockWith : CodeBlock`  
Scripting.h line 129 · Framework / Language
- Uses `Consulate`

## CodeExecutionStack
`class CodeExecutionStack : LinkedList`  
Scripting.h line 445 · Framework / Language
- Holds a list of `CodeExecutionStackItem`

## CodeExecutionStackItem
`class CodeExecutionStackItem : ListItem`  
Scripting.h line 433 · Framework / Language
- References `CodeBlock`, `CodeBlocks`

## CodeExpression
`class CodeExpression : ListItem`  
Scripting.h line 28 · Framework / Language

## CodeReference
`class CodeReference : ListItem`  
Scripting.h line 44 · Framework / Language

## Consulate
`class Consulate`  
Scripting.h line 522 · Framework / Language
- Contains `CodeExecutionStack`, `Scripts`
- References `Script`, `VariableStore`

## Procedure
`class Procedure : ListItem`  
Scripting.h line 167 · Framework / Language
- Contains `CodeBlocks`, [[Canvases/Data and Color#PackedString]]

## Procedures
`class Procedures : LinkedList`  
Scripting.h line 192 · Framework / Language
- Holds a list of `Procedure`

## ProcedureStore
`class ProcedureStore : HashStore`  
Scripting.h line 204 · Framework / Language

## Script
`class Script : ListItem`  
Scripting.h line 230 · Framework / Language

## Scripts
`class Scripts : LinkedList`  
Scripting.h line 366 · Framework / Language
- Holds a list of `Script`

## VariableStore
`class VariableStore : HashStore`  
Variadics.h line 191 · Framework / Language

## Variadic
`class Variadic : ListItem`  
Variadics.h line 50 · Framework / Language
- Contains [[Canvases/Data and Color#Float]], [[Canvases/Data and Color#Floats]], [[Canvases/3D#ImmediateModel]], [[Canvases/Data and Color#Integer]], [[Canvases/Data and Color#KeyValuePair]], [[Canvases/Data and Color#Numbers]], [[Canvases/Data and Color#PackedString]]
- References [[Canvases/3D#mPolygon]]
- Uses `Blends`, `Cartesian`, `Crayon`, `GLImage`, `Tween`, `Vertex`, `Vertexd`

## VariadicHandle
`class VariadicHandle : ListItem`  
Variadics.h line 177 · Framework / Language
- References `Variadic`

## VariadicHandles
`class VariadicHandles : LinkedList`  
Variadics.h line 177 · Framework / Language
- Holds a list of `VariadicHandle`

## Variadics
`class Variadics : LinkedList`  
Variadics.h line 179 · Framework / Language
- Holds a list of `Variadic`

## ByteEncoder
`class ByteEncoder`  
ByteEncoder.h line 38 · Framework / Language / Legacy Ideas

## ByteProgram
`class ByteProgram : ListItem`  
ByteEncoder.h line 20 · Framework / Language / Legacy Ideas

## ClassDecoder
`class ClassDecoder`  
ClassDecoder.h line 52 · Framework / Language / Legacy Ideas
- References [[Canvases/Core and Platform#matrix2d]]

## ClassDescription
`class ClassDescription : String`  
ClassDecoder.h line 37 · Framework / Language / Legacy Ideas
- References `ClassDeployer`

## ClassDescriptions
`class ClassDescriptions : LinkedList`  
ClassDecoder.h line 44 · Framework / Language / Legacy Ideas
- Holds a list of `ClassDescription`

## ClassDeployer
`class ClassDeployer : ListItem`  
ClassDeployer.h line 22 · Framework / Language / Legacy Ideas

## RenderProcess
`class RenderProcess : ListItem`  
RenderProcess.h line 20 · Framework / Language / Legacy Ideas
- 31 derived classes

## RenderProcesses
`class RenderProcesses : LinkedList`  
RenderProcess.h line 30 · Framework / Language / Legacy Ideas
- Holds a list of `RenderProcess`

## Aid (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Aid]] (VisualAid.h line 455).

## DriftingRotatingVisualAid2 (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#DriftingRotatingVisualAid2]] (VisualAid.h line 1394).

## DriftingStretchingRotatingVisualAid2 (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#DriftingStretchingRotatingVisualAid2]] (VisualAid.h line 1504).

## DriftingStretchingVisualAid2 (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#DriftingStretchingVisualAid2]] (VisualAid.h line 1290).

## DriftingVisualAid2 (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#DriftingVisualAid2]] (VisualAid.h line 1189).

## Float (in Data and Color)
Defined in [[Canvases/Data and Color#Float]] (Numbers.h line 173).

## Floats (in Data and Color)
Defined in [[Canvases/Data and Color#Floats]] (Numbers.h line 199).

## fx_Box (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Box]] (fx_MixedBag.h line 97).

## fx_Circle2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Circle2d]] (fx_MixedBag.h line 271).

## fx_CoolButton (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolButton]] (fx_Buttons.h line 44).

## fx_CoolButtonToggle (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolButtonToggle]] (fx_Buttons.h line 751).

## fx_CoolRGBAPal4f (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolRGBAPal4f]] (fx_RGBAPal.h line 39).

## fx_CoolRGBPal3f (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolRGBPal3f]] (fx_RGBAPal.h line 294).

## fx_CoolToggle (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolToggle]] (fx_Buttons.h line 1184).

## fx_CoordPlane (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoordPlane]] (fx_Sliders.h line 468).

## fx_DirectButton (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_DirectButton]] (fx_Buttons.h line 219).

## fx_FadeIn (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_FadeIn]] (fx_MixedBag.h line 39).

## fx_FadeOut (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_FadeOut]] (fx_MixedBag.h line 53).

## fx_Film (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Film]] (fx_Film.h line 24).

## fx_FilmIsotrapf (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_FilmIsotrapf]] (fx_Film.h line 108).

## fx_FilmLineFader (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_FilmLineFader]] (fx_Film.h line 39).

## fx_FilmLoop (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_FilmLoop]] (fx_Film.h line 29).

## fx_FilmLoopFader (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_FilmLoopFader]] (fx_Film.h line 34).

## fx_FloatSelect (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_FloatSelect]] (fx_Numbers.h line 118).

## fx_Glow (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Glow]] (fx_Glow.h line 38).

## fx_Glow2 (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Glow2]] (fx_Glow.h line 122).

## fx_Glow3 (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Glow3]] (fx_Glow.h line 213).

## fx_IconSelect (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_IconSelect]] (fx_IconSelect.h line 75).

## fx_Image (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Image]] (fx_Glow.h line 269).

## fx_IntegerSelect (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_IntegerSelect]] (fx_Numbers.h line 46).

## fx_Knob (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Knob]] (fx_Tweakables.h line 51).

## fx_LabeledSlider (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_LabeledSlider]] (fx_Sliders.h line 32).

## fx_Lightning2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Lightning2d]] (fx_Lightning.h line 121).

## fx_LineGraph (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_LineGraph]] (fx_LineGraph.h line 29).

## fx_MovingLine (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_MovingLine]] (fx_MixedBag.h line 67).

## fx_RangeSelector (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_RangeSelector]] (fx_Sliders.h line 283).

## fx_ReadOnlySlider (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_ReadOnlySlider]] (fx_Sliders.h line 599).

## fx_Scroller (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Scroller]] (fx_Tweakables.h line 189).

## fx_SectionalPercentages (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_SectionalPercentages]] (fx_SectionalPercentages.h line 22).

## fx_Shader2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_Shader2d]] (fx_Shader2d.h line 77).

## fx_SimpleRGBPal3f (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_SimpleRGBPal3f]] (fx_RGBAPal.h line 528).

## fx_TabView (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_TabView]] (fx_Tweakables.h line 55).

## fx_TexFont (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_TexFont]] (fx_TexFont.h line 45).

## fx_TexFontBox (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_TexFontBox]] (fx_TexFont.h line 266).

## fx_TexFontBoxString (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_TexFontBoxString]] (fx_TexFont.h line 364).

## fx_TexFontCoolButton (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_TexFontCoolButton]] (fx_Buttons.h line 554).

## fx_TexFontFader (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_TexFontFader]] (fx_TexFont.h line 146).

## fx_TexNumberToggle (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_TexNumberToggle]] (fx_TexFont.h line 460).

## fx_ToggleBox (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_ToggleBox]] (fx_Toggles.h line 28).

## fx_ToggleIcon (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_ToggleIcon]] (fx_Toggles.h line 114).

## fx_TweenSelect (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_TweenSelect]] (fx_Tween.h line 44).

## fx_UglyButton (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglyButton]] (fx_Buttons.h line 941).

## fx_UglyCoolButton (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglyCoolButton]] (fx_Buttons.h line 385).

## fx_UglyRGBPal (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglyRGBPal]] (fx_RGBAPal.h line 797).

## fx_UglySlider (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglySlider]] (fx_Sliders.h line 671).

## fx_UglyText (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglyText]] (fx_UglyText.h line 34).

## fx_UglyTextBox (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglyTextBox]] (fx_UglyText.h line 129).

## fx_UglyToggleBox (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglyToggleBox]] (fx_Toggles.h line 268).

## fx_VerticalSlider (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_VerticalSlider]] (fx_Sliders.h line 163).

## fx_VScroller (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_VScroller]] (fx_Tweakables.h line 293).

## fx_XFade (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_XFade]] (fx_Tweakables.h line 43).

## fx_XYPad (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_XYPad]] (fx_Tweakables.h line 47).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## HashStore (in Data and Color)
Defined in [[Canvases/Data and Color#HashStore]] (HashStore.h line 22).

## ImmediateModel (in 3D)
Defined in [[Canvases/3D#ImmediateModel]] (Model.h line 74).

## Integer (in Data and Color)
Defined in [[Canvases/Data and Color#Integer]] (Numbers.h line 27).

## KeyValuePair (in Data and Color)
Defined in [[Canvases/Data and Color#KeyValuePair]] (Strings.h line 97).

## matrix2d (in Core and Platform)
Defined in [[Canvases/Core and Platform#matrix2d]] (macros.h line 105).

## mPolygon (in 3D)
Defined in [[Canvases/3D#mPolygon]] (Polygon.h line 40).

## Numbers (in Data and Color)
Defined in [[Canvases/Data and Color#Numbers]] (Numbers.h line 442).

## PackedString (in Data and Color)
Defined in [[Canvases/Data and Color#PackedString]] (PackedString.h line 20).

## Presentation (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Presentation]] (Presentation.h line 27).

## Proce55or (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55or]] (Proce55or.h line 71).

## Proce55ors (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55ors]] (Proce55or.h line 260).

## Slide (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Slide]] (Slide.h line 26).

## String (in Data and Color)
Defined in [[Canvases/Data and Color#String]] (Strings.h line 28).

## TexFont (in Fonts)
Defined in [[Canvases/Fonts#TexFont]] (TexFont.h line 71).

## Visual (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Visual]] (VisualAid.h line 383).

## VisualAid (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#VisualAid]] (VisualAid.h line 485).

## VisualAid2 (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#VisualAid2]] (VisualAid.h line 608).

## VisualAidAdditive (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#VisualAidAdditive]] (VisualAid.h line 598).

## VisualRotated (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#VisualRotated]] (VisualAid.h line 721).

## VisualSkewed (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#VisualSkewed]] (VisualAid.h line 843).

## WanderingVisualAid2 (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#WanderingVisualAid2]] (VisualAid.h line 1094).

## WobblingVisualAid2 (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#WobblingVisualAid2]] (VisualAid.h line 998).
