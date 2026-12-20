---
title: Interface and GUI
color: '#da70d6'
tags: [class-map, canvas]
---

**Interface and GUI**: 100 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Interface and GUI|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## ControlOptions
`class ControlOptions`  
ControlOptions.h line 20 · Framework / Interface

## ControlOptionsEditor
`class ControlOptionsEditor : MoveableEditorWindow`  
ControlOptions.h line 25 · Framework / Interface

## Display
`struct Display`  
Display.h line 24 · Framework / Interface
- References [[Canvases/OpenGL#GLSetup]]
- Uses `Cartesian`, `Cartesiand`

## HIDControlMapping
`class HIDControlMapping : ListItem`  
HIDControlMapping.h line 33 · Framework / Interface
- Contains [[Canvases/Core and Platform#Delay]]

## HIDControlMappingHandle
`class HIDControlMappingHandle : ListItem`  
HIDControlMapping.h line 133 · Framework / Interface
- References `HIDControlMapping`

## HIDControlMappingHandles
`class HIDControlMappingHandles : LinkedList`  
HIDControlMapping.h line 133 · Framework / Interface
- Holds a list of `HIDControlMappingHandle`

## HIDControlMappings
`class HIDControlMappings : LinkedList`  
HIDControlMapping.h line 133 · Framework / Interface
- Holds a list of `HIDControlMapping`
- Contains `HIDControlMappingHandles`

## InputControl
`class InputControl : ListItem`  
InputControls.h line 21 · Framework / Interface
- Contains [[Canvases/Not In Project#KeyList]]

## InputControlProfiles
`class InputControlProfiles : LinkedList`  
InputControls.h line 73 · Framework / Interface
- Holds a list of `InputControls`

## InputControls
`class InputControls : LinkedList`  
InputControls.h line 45 · Framework / Interface
- Holds a list of `InputControl`

## Gamepad
`class Gamepad : ListItem`  
Interface.h line 122 · Framework / Interface

## GamepadHandle
`class GamepadHandle : ListItem`  
Interface.h line 306 · Framework / Interface
- References `Gamepad`

## GamepadHandles
`class GamepadHandles : LinkedList`  
Interface.h line 306 · Framework / Interface
- Holds a list of `GamepadHandle`

## Gamepads
`class Gamepads : LinkedList`  
Interface.h line 306 · Framework / Interface
- Holds a list of `Gamepad`

## Interface
`class Interface`  
Interface.h line 1222 · Framework / Interface
- Contains `Gamepads`, [[Canvases/Not In Project#KeyList]], `NullTouchArea`
- References `Display`, [[Canvases/2D#Film]]
- Uses `Crayon`, `GLImage`
- 1 derived class

## KeyBinding
`class KeyBinding : NamedHandle`  
Interface.h line 1049 · Framework / Interface

## KeyBindings
`class KeyBindings : LinkedList`  
Interface.h line 1054 · Framework / Interface
- Holds a list of `KeyBinding`

## NullTouchArea
`class NullTouchArea`  
Interface.h line 1205 · Framework / Interface

## Touch
`class Touch : ListItem`  
Interface.h line 1099 · Framework / Interface

## Touches
`class Touches : LinkedList`  
Interface.h line 1172 · Framework / Interface
- Holds a list of `Touch`

## WindowsKeyboard
`class WindowsKeyboard`  
Interface.h line 354 · Framework / Interface

## WindowsTouch
`class WindowsTouch`  
Interface.h line 1062 · Framework / Interface

## TouchGestureDetector
`class TouchGestureDetector`  
TouchGestureDetector.h line 23 · Framework / Interface
- Contains [[Canvases/3D#Cartesians]]
- Uses `Cartesian`

## FastFilmDialog
`class FastFilmDialog : ListItem`  
EditGUI.h line 76 · Framework / Interface / GUI
- References [[Canvases/2D#Film]]

## FastFilmDialogHandle
`class FastFilmDialogHandle : ListItem`  
EditGUI.h line 99 · Framework / Interface / GUI
- References `FastFilmDialog`

## FastFilmDialogHandles
`class FastFilmDialogHandles : LinkedList`  
EditGUI.h line 99 · Framework / Interface / GUI
- Holds a list of `FastFilmDialogHandle`

## FastFilmDialogs
`class FastFilmDialogs : LinkedList`  
EditGUI.h line 99 · Framework / Interface / GUI
- Holds a list of `FastFilmDialog`

## FastImageDialog
`class FastImageDialog : ListItem`  
EditGUI.h line 40 · Framework / Interface / GUI
- Contains `FileDialog`
- Uses `GLImage`

## FastImageDialogHandle
`class FastImageDialogHandle : ListItem`  
EditGUI.h line 65 · Framework / Interface / GUI
- References `FastImageDialog`

## FastImageDialogHandles
`class FastImageDialogHandles : LinkedList`  
EditGUI.h line 65 · Framework / Interface / GUI
- Holds a list of `FastImageDialogHandle`

## FastImageDialogs
`class FastImageDialogs : LinkedList`  
EditGUI.h line 65 · Framework / Interface / GUI
- Holds a list of `FastImageDialog`

## MoveableEditorWindow
`class MoveableEditorWindow : Proce55or`  
EditGUI.h line 112 · Framework / Interface / GUI
- Contains `FastFilmDialogs`, `FastImageDialogs`, `TempFilmReferencers`, `VirtualWindow`
- References [[Canvases/2D#Film]], `MoveableWindowManager`
- Uses `GLImage`
- 5 derived classes

## MoveableWindowManager
`class MoveableWindowManager : GLWindow`  
EditGUI.h line 352 · Framework / Interface / GUI
- Contains [[Canvases/Core and Platform#Delay]], [[Canvases/Proce55 Processes#Proce55ors]], [[Canvases/2D#ScreenPosition]], `VirtualGUI`
- References [[Canvases/OpenGL#FBOColorDepth]], [[Canvases/Core and Platform#GLWindow]]
- 2 derived classes

## TempFilmReferencer
`class TempFilmReferencer : ListItem`  
EditGUI.h line 25 · Framework / Interface / GUI
- References [[Canvases/2D#Film]]

## TempFilmReferencerHandle
`class TempFilmReferencerHandle : ListItem`  
EditGUI.h line 27 · Framework / Interface / GUI
- References `TempFilmReferencer`

## TempFilmReferencerHandles
`class TempFilmReferencerHandles : LinkedList`  
EditGUI.h line 27 · Framework / Interface / GUI
- Holds a list of `TempFilmReferencerHandle`

## TempFilmReferencers
`class TempFilmReferencers : LinkedList`  
EditGUI.h line 27 · Framework / Interface / GUI
- Holds a list of `TempFilmReferencer`

## VirtualWindowNavigator
`class VirtualWindowNavigator : MoveableEditorWindow`  
EditGUI.h line 214 · Framework / Interface / GUI
- References `VirtualWindow`
- Uses `Crayon`

## ZstringEditor
`class ZstringEditor : MoveableEditorWindow`  
EditGUI.h line 435 · Framework / Interface / GUI
- References [[Canvases/Fonts#TexFont]]
- Uses `Cartesian`

## ZstringEditorHandle
`class ZstringEditorHandle : ListItem`  
EditGUI.h line 477 · Framework / Interface / GUI
- References `ZstringEditor`

## ZstringEditorHandles
`class ZstringEditorHandles : LinkedList`  
EditGUI.h line 477 · Framework / Interface / GUI
- Holds a list of `ZstringEditorHandle`

## ZstringEditors
`class ZstringEditors : LinkedList`  
EditGUI.h line 477 · Framework / Interface / GUI
- Holds a list of `ZstringEditor`

## FastExtents
`struct FastExtents`  
FastGUI.h line 718 · Framework / Interface / GUI

## FastGUI
`class FastGUI`  
FastGUI.h line 761 · Framework / Interface / GUI
- Contains [[Canvases/3D#Coord2d]], [[Canvases/3D#Dim2i]], `FastGUIState`, [[Canvases/Proce55 Processes#fx_UglyRGBPal]], [[Canvases/2D#RoundedRectangles]], [[Canvases/Fonts#TexFontHandles]]
- References [[Canvases/Fonts#ATexFont]], `FileDialog`, [[Canvases/Fonts#TexFont]], `VirtualGUI`, `VirtualWindow`
- Uses `Blends`, `Cartesian`, `Cartesiand`, `Crayon`, `GLImage`

## FastGUIState
`struct FastGUIState`  
FastGUI.h line 733 · Framework / Interface / GUI
- Contains [[Canvases/3D#Coord2d]], [[Canvases/3D#Dim2i]]
- References [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Cartesiand`, `Crayon`

## FullscreenStringClassEditor
`class FullscreenStringClassEditor : GLWindow`  
FastGUI.h line 376 · Framework / Interface / GUI
- References [[Canvases/OpenGL#FBOColorDepth]], [[Canvases/Core and Platform#GLWindow]], [[Canvases/Fonts#TexFont]]
- Uses `Blends`

## FullscreenStringClassTerminalEditor
`class FullscreenStringClassTerminalEditor : GLWindow`  
FastGUI.h line 402 · Framework / Interface / GUI
- Contains [[Canvases/Core and Platform#Delay]]
- References [[Canvases/OpenGL#FBOColorDepth]], [[Canvases/Core and Platform#GLWindow]], [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Cartesian`, `Crayon`

## FullscreenStringEditor
`class FullscreenStringEditor : GLWindow`  
FastGUI.h line 49 · Framework / Interface / GUI
- References [[Canvases/OpenGL#FBOColorDepth]], [[Canvases/Core and Platform#GLWindow]], [[Canvases/Fonts#TexFont]]
- Uses `Blends`

## FullscreenStringTerminalEditor
`class FullscreenStringTerminalEditor : GLWindow`  
FastGUI.h line 84 · Framework / Interface / GUI
- Contains [[Canvases/Core and Platform#Delay]]
- References [[Canvases/OpenGL#FBOColorDepth]], [[Canvases/Core and Platform#GLWindow]], [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Cartesian`, `Crayon`

## FullscreenStringTerminalEditorChar
`class FullscreenStringTerminalEditorChar`  
FastGUI.h line 74 · Framework / Interface / GUI

## FileDialog
`class FileDialog : Proce55or`  
FileDialog.h line 22 · Framework / Interface / GUI
- Contains [[Canvases/Core and Platform#GLWindowStack]], [[Canvases/2D#ScreenPosition]]
- References [[Canvases/OpenGL#FBOColorDepth]], [[Canvases/Core and Platform#GLWindow]]
- Uses `Crayon`

## ModalFileDialogWindow
`class ModalFileDialogWindow : GLWindow`  
FileDialog.h line 77 · Framework / Interface / GUI
- Contains [[Canvases/2D#GridSplitter]]
- References [[Canvases/OpenGL#FBOColorDepth]], `FileDialog`, [[Canvases/Data and Color#KeyValuePair]]
- Uses `Cartesian`

## FileDialogTest
`class FileDialogTest : GLWindow`  
FileDialogTest.h line 21 · Framework / Interface / GUI
- Contains `FileDialog`

## few_Angle
`class few_Angle : FormEditorWidget`  
FormUI.h line 554 · Framework / Interface / GUI

## few_Blend
`class few_Blend : FormEditorWidget`  
FormUI.h line 52 · Framework / Interface / GUI
- Uses `Blends`

## few_Button
`class few_Button : FormEditorWidget`  
FormUI.h line 792 · Framework / Interface / GUI

## few_ColorPick
`class few_ColorPick : FormEditorWidget`  
FormUI.h line 586 · Framework / Interface / GUI
- Uses `Cartesian`, `Crayon`

## few_DecimalTuner
`class few_DecimalTuner : FormEditorWidget`  
FormUI.h line 205 · Framework / Interface / GUI
- Uses `Cartesian`

## few_Enumerated
`class few_Enumerated : FormEditorWidget`  
FormUI.h line 77 · Framework / Interface / GUI

## few_EnumeratedList
`class few_EnumeratedList : FormEditorWidget`  
FormUI.h line 106 · Framework / Interface / GUI

## few_FilmPicker
`class few_FilmPicker : FormEditorWidget`  
FormUI.h line 750 · Framework / Interface / GUI
- Uses `Cartesian`

## few_HRange
`class few_HRange : FormEditorWidget`  
FormUI.h line 343 · Framework / Interface / GUI

## few_HSlider
`class few_HSlider : FormEditorWidget`  
FormUI.h line 266 · Framework / Interface / GUI
- Uses `Cartesian`

## few_Image
`class few_Image : FormEditorWidget`  
FormUI.h line 684 · Framework / Interface / GUI
- Uses `Blends`, `Crayon`, `GLImage`

## few_ImagePicker
`class few_ImagePicker : FormEditorWidget`  
FormUI.h line 383 · Framework / Interface / GUI
- Contains `FileDialog`

## few_IntegerTuner
`class few_IntegerTuner : FormEditorWidget`  
FormUI.h line 169 · Framework / Interface / GUI
- Uses `Cartesian`

## few_Movement
`class few_Movement : FormEditorWidget`  
FormUI.h line 455 · Framework / Interface / GUI
- Uses `Cartesian`, `Cartesiand`

## few_Reserved
`class few_Reserved : FormEditorWidget`  
FormUI.h line 796 · Framework / Interface / GUI
- Uses `Cartesian`

## few_ReservedHandle
`class few_ReservedHandle : ListItem`  
FormUI.h line 817 · Framework / Interface / GUI
- References `few_Reserved`

## few_ReservedHandles
`class few_ReservedHandles : LinkedList`  
FormUI.h line 817 · Framework / Interface / GUI
- Holds a list of `few_ReservedHandle`

## few_Reserveds
`class few_Reserveds : LinkedList`  
FormUI.h line 817 · Framework / Interface / GUI
- Holds a list of `few_Reserved`

## few_Text
`class few_Text : FormEditorWidget`  
FormUI.h line 719 · Framework / Interface / GUI
- Contains [[Canvases/3D#Dim2i]]
- Uses `Crayon`

## few_Textbox
`class few_Textbox : FormEditorWidget`  
FormUI.h line 409 · Framework / Interface / GUI
- References [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Cartesian`

## few_Toggle
`class few_Toggle : FormEditorWidget`  
FormUI.h line 640 · Framework / Interface / GUI
- Uses `Cartesian`

## few_ToggleList
`class few_ToggleList : FormEditorWidget`  
FormUI.h line 140 · Framework / Interface / GUI

## few_VSlider
`class few_VSlider : FormEditorWidget`  
FormUI.h line 307 · Framework / Interface / GUI

## few_XYPad
`class few_XYPad : FormEditorWidget`  
FormUI.h line 511 · Framework / Interface / GUI
- Uses `Cartesian`, `Cartesiand`

## FormEditorWidget
`class FormEditorWidget : Proce55or`  
FormUI.h line 41 · Framework / Interface / GUI
- Contains `FastExtents`
- References `FormEditorWidgetFontProfile`
- 21 derived classes

## FormEditorWidgetFontProfile
`class FormEditorWidgetFontProfile`  
FormUI.h line 22 · Framework / Interface / GUI
- Contains [[Canvases/3D#Dim2d]], [[Canvases/3D#Dim2i]]
- References [[Canvases/Fonts#TexFont]]
- Uses `Blends`

## FormEditorWindow
`class FormEditorWindow : MoveableEditorWindow`  
FormUI.h line 820 · Framework / Interface / GUI
- Contains `few_ReservedHandles`, `FormEditorWidgetFontProfile`, [[Canvases/Proce55 Processes#Proce55ors]]
- Uses `Cartesian`

## FormUITest
`class FormUITest : GLWindow`  
FormUITest.h line 19 · Framework / Interface / GUI
- Contains [[Canvases/Proce55 Processes#Proce55ors]], `VirtualGUI`
- References [[Canvases/OpenGL#FBOColorDepth]], [[Canvases/2D#Film]], `FormEditorWindow`, [[Canvases/Core and Platform#GLWindow]]
- Uses `Cartesian`, `Cartesiand`, `Crayon`, `GLImage`

## VirtualGraphics
`class VirtualGraphics`  
Graphics.h line 28 · Framework / Interface / GUI
- Contains [[Canvases/OpenGL#FBOColorDepth]], [[Canvases/2D#RoundedRectangles]]
- Uses `Cartesiand`

## VirtualGUITest
`class VirtualGUITest : GLWindow`  
VirtualGUITest.h line 61 · Framework / Interface / GUI
- Contains [[Canvases/Proce55 Processes#Proce55ors]]

## VirtualMoveableWindow
`class VirtualMoveableWindow : Proce55or`  
VirtualGUITest.h line 19 · Framework / Interface / GUI
- Contains `VirtualWindow`

## VirtualDisplay
`class VirtualDisplay : ListItem`  
VirtualWindow.h line 29 · Framework / Interface / GUI

## VirtualGUI
`class VirtualGUI : ListItem`  
VirtualWindow.h line 454 · Framework / Interface / GUI
- Contains [[Canvases/Core and Platform#Delay]], `VirtualWindowHandles`
- References [[Canvases/Core and Platform#GLWindow]], [[Canvases/Proce55 Processes#Proce55ors]], `VirtualWindow`, `VirtualWindowHandle`
- Uses `Cartesiand`, `GLImage`

## VirtualGUIHandle
`class VirtualGUIHandle : ListItem`  
VirtualWindow.h line 1062 · Framework / Interface / GUI
- References `VirtualGUI`

## VirtualGUIHandles
`class VirtualGUIHandles : LinkedList`  
VirtualWindow.h line 1062 · Framework / Interface / GUI
- Holds a list of `VirtualGUIHandle`

## VirtualGUIs
`class VirtualGUIs : LinkedList`  
VirtualWindow.h line 1062 · Framework / Interface / GUI
- Holds a list of `VirtualGUI`

## VirtualWindow
`class VirtualWindow : ListItem`  
VirtualWindow.h line 99 · Framework / Interface / GUI
- Contains [[Canvases/Core and Platform#Delay]]
- References [[Canvases/Proce55 Processes#Proce55or]], `VirtualGUI`, `VirtualWindowStyle`
- Uses `Cartesian`, `Cartesiand`, `Crayon`

## VirtualWindowHandle
`class VirtualWindowHandle : ListItem`  
VirtualWindow.h line 346 · Framework / Interface / GUI
- References `VirtualWindow`

## VirtualWindowHandles
`class VirtualWindowHandles : LinkedList`  
VirtualWindow.h line 346 · Framework / Interface / GUI
- Holds a list of `VirtualWindowHandle`

## VirtualWindows
`class VirtualWindows : LinkedList`  
VirtualWindow.h line 346 · Framework / Interface / GUI
- Holds a list of `VirtualWindow`

## VirtualWindowSettings
`class VirtualWindowSettings : ListItem`  
VirtualWindow.h line 349 · Framework / Interface / GUI
- Uses `Cartesiand`

## VirtualWindowSettingsHeap
`class VirtualWindowSettingsHeap : LinkedList`  
VirtualWindow.h line 380 · Framework / Interface / GUI
- Holds a list of `VirtualWindowSettings`

## VirtualWindowSortItem
`class VirtualWindowSortItem : ListItem`  
VirtualWindow.h line 423 · Framework / Interface / GUI
- References `VirtualWindowHandle`

## VirtualWindowSortItemHandle
`class VirtualWindowSortItemHandle : ListItem`  
VirtualWindow.h line 426 · Framework / Interface / GUI
- References `VirtualWindowSortItem`

## VirtualWindowSortItemHandles
`class VirtualWindowSortItemHandles : LinkedList`  
VirtualWindow.h line 426 · Framework / Interface / GUI
- Holds a list of `VirtualWindowSortItemHandle`

## VirtualWindowSortItems
`class VirtualWindowSortItems : LinkedList`  
VirtualWindow.h line 426 · Framework / Interface / GUI
- Holds a list of `VirtualWindowSortItem`

## VirtualWindowStyle
`class VirtualWindowStyle : ListItem`  
VirtualWindow.h line 32 · Framework / Interface / GUI
- References [[Canvases/Fonts#TexFont]]
- Uses `Blends`, `Cartesiand`, `Crayon`

## ATexFont (in Fonts)
Defined in [[Canvases/Fonts#ATexFont]] (ATFont.h line 114).

## Cartesians (in 3D)
Defined in [[Canvases/3D#Cartesians]] (Cartesian.h line 565).

## Coord2d (in 3D)
Defined in [[Canvases/3D#Coord2d]] (Vertexd.h line 19).

## Delay (in Core and Platform)
Defined in [[Canvases/Core and Platform#Delay]] (Delay.h line 25).

## Dim2d (in 3D)
Defined in [[Canvases/3D#Dim2d]] (Vertex.h line 75).

## Dim2i (in 3D)
Defined in [[Canvases/3D#Dim2i]] (Vertex.h line 68).

## FBOColorDepth (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColorDepth]] (FBO.h line 1115).

## Film (in 2D)
Defined in [[Canvases/2D#Film]] (Film.h line 34).

## fx_UglyRGBPal (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_UglyRGBPal]] (fx_RGBAPal.h line 797).

## GLSetup (in OpenGL)
Defined in [[Canvases/OpenGL#GLSetup]] (GLSetup.h line 563).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## GLWindowStack (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindowStack]] (GLWindow.h line 325).

## GridSplitter (in 2D)
Defined in [[Canvases/2D#GridSplitter]] (GridSplitter.h line 438).

## KeyList (in Not In Project)
Defined in [[Canvases/Not In Project#KeyList]] (DI_Interface.h line 207).

## KeyValuePair (in Data and Color)
Defined in [[Canvases/Data and Color#KeyValuePair]] (Strings.h line 97).

## NamedHandle (in Data and Color)
Defined in [[Canvases/Data and Color#NamedHandle]] (ListItem.h line 105).

## Proce55or (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55or]] (Proce55or.h line 71).

## Proce55ors (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55ors]] (Proce55or.h line 260).

## RoundedRectangles (in 2D)
Defined in [[Canvases/2D#RoundedRectangles]] (RoundedRectangle.h line 69).

## ScreenPosition (in 2D)
Defined in [[Canvases/2D#ScreenPosition]] (ScreenPosition.h line 21).

## TexFont (in Fonts)
Defined in [[Canvases/Fonts#TexFont]] (TexFont.h line 71).

## TexFontHandles (in Fonts)
Defined in [[Canvases/Fonts#TexFontHandles]] (TexFont.h line 177).
