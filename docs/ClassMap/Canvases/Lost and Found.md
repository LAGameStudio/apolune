---
title: Lost and Found
color: '#e8604c'
tags: [class-map, canvas]
---

**Lost and Found**: 37 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Lost and Found|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## CL
`class CL`  
CLL.h line 45 · Lost and Found

## Vec4
`struct Vec4`  
CLL.h line 26 · Lost and Found

## fANSIClass
`class fANSIClass`  
FANSI.h line 21 · Lost and Found
- Uses `Indexed`

## HyperspaceLoadingSequence
`class HyperspaceLoadingSequence : ThreadedLoadingSequence`  
HyperspaceLoadingSequence.h line 28 · Lost and Found
- Contains [[Canvases/OpenGL#FBOColorDepth]]
- Uses `Crayon`, `Tween`

## HyperspaceLoadingSequenceUnthreaded
`class HyperspaceLoadingSequenceUnthreaded : LoadingSequence`  
HyperspaceLoadingSequence.h line 49 · Lost and Found
- Uses `GLImage`

## HyperspaceLoadingThread
`class HyperspaceLoadingThread : LoadingSequenceThread`  
HyperspaceLoadingSequence.h line 21 · Lost and Found
- References `HyperspaceLoadingSequence`

## ConvertFANSIs
`class ConvertFANSIs : GLWindow`  
Image2Fansi.h line 382 · Lost and Found
- Contains `Image2Fansis`, `Sheets2Fansis`

## FansiCompressedImage
`struct FansiCompressedImage`  
Image2Fansi.h line 71 · Lost and Found
- Uses `Indexed`

## FansiCompressedPixel
`struct FansiCompressedPixel`  
Image2Fansi.h line 55 · Lost and Found

## FansiPixel
`struct FansiPixel`  
Image2Fansi.h line 35 · Lost and Found

## Image2Fansi
`class Image2Fansi : ListItem`  
Image2Fansi.h line 117 · Lost and Found

## Image2Fansis
`class Image2Fansis : LinkedList`  
Image2Fansi.h line 210 · Lost and Found
- Holds a list of `Image2Fansi`

## Sheet2Fansi
`class Sheet2Fansi : ListItem`  
Image2Fansi.h line 231 · Lost and Found
- Uses `Indexed`

## Sheets2Fansis
`class Sheets2Fansis : LinkedList`  
Image2Fansi.h line 347 · Lost and Found
- Holds a list of `Sheet2Fansi`

## Introduction
`class Introduction : Presentation`  
Introduction.h line 40 · Lost and Found

## ExitButton
`class ExitButton : fx_CoolButton`  
TitleMenu.h line 65 · Lost and Found

## LoginButton
`class LoginButton : fx_CoolButton`  
TitleMenu.h line 47 · Lost and Found

## MainMenu
`class MainMenu : GLWindow`  
TitleMenu.h line 84 · Lost and Found
- References `MainMenuActual`

## MainMenuActual
`class MainMenuActual : Presentation`  
TitleMenu.h line 74 · Lost and Found

## OptionsButton
`class OptionsButton : fx_CoolButton`  
TitleMenu.h line 56 · Lost and Found

## TitleSequence
`class TitleSequence : Presentation`  
TitleSequence.h line 33 · Lost and Found
- Uses `Indexed`

## BASICExpression
`class BASICExpression : ListItem`  
BASIC.h line 233 · Framework / Vintage

## BASICExpressionHandle
`class BASICExpressionHandle : ListItem`  
BASIC.h line 240 · Framework / Vintage
- References `BASICExpression`

## BASICExpressionHandles
`class BASICExpressionHandles : LinkedList`  
BASIC.h line 240 · Framework / Vintage
- Holds a list of `BASICExpressionHandle`

## BASICExpressions
`class BASICExpressions : LinkedList`  
BASIC.h line 240 · Framework / Vintage
- Holds a list of `BASICExpression`

## BASICFile
`class BASICFile : ListItem`  
BASIC.h line 248 · Framework / Vintage

## BASICFileHandle
`class BASICFileHandle : ListItem`  
BASIC.h line 250 · Framework / Vintage
- References `BASICFile`

## BASICFileHandles
`class BASICFileHandles : LinkedList`  
BASIC.h line 250 · Framework / Vintage
- Holds a list of `BASICFileHandle`

## BASICFiles
`class BASICFiles : LinkedList`  
BASIC.h line 250 · Framework / Vintage
- Holds a list of `BASICFile`

## BASICRoutine
`class BASICRoutine : ListItem`  
BASIC.h line 243 · Framework / Vintage
- References `BASICExpressions`

## BASICRoutineHandle
`class BASICRoutineHandle : ListItem`  
BASIC.h line 245 · Framework / Vintage
- References `BASICRoutine`

## BASICRoutineHandles
`class BASICRoutineHandles : LinkedList`  
BASIC.h line 245 · Framework / Vintage
- Holds a list of `BASICRoutineHandle`

## BASICRoutines
`class BASICRoutines : LinkedList`  
BASIC.h line 245 · Framework / Vintage
- Holds a list of `BASICRoutine`

## BASICVariable
`class BASICVariable : ListItem`  
BASIC.h line 224 · Framework / Vintage

## BASICVariableHandle
`class BASICVariableHandle : ListItem`  
BASIC.h line 230 · Framework / Vintage
- References `BASICVariable`

## BASICVariableHandles
`class BASICVariableHandles : LinkedList`  
BASIC.h line 230 · Framework / Vintage
- Holds a list of `BASICVariableHandle`

## BASICVariables
`class BASICVariables : LinkedList`  
BASIC.h line 230 · Framework / Vintage
- Holds a list of `BASICVariable`

## FBOColorDepth (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColorDepth]] (FBO.h line 1115).

## fx_CoolButton (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolButton]] (fx_Buttons.h line 44).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## LoadingSequence (in Core and Platform)
Defined in [[Canvases/Core and Platform#LoadingSequence]] (LoadingSequence.h line 34).

## LoadingSequenceThread (in Core and Platform)
Defined in [[Canvases/Core and Platform#LoadingSequenceThread]] (LoadingSequence.h line 73).

## Presentation (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Presentation]] (Presentation.h line 27).

## ThreadedLoadingSequence (in Core and Platform)
Defined in [[Canvases/Core and Platform#ThreadedLoadingSequence]] (LoadingSequence.h line 83).
