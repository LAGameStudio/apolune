---
title: Interface and GUI diagrams
tags: [class-map, mermaid]
---

# Interface and GUI: class diagrams

Mermaid class diagrams for the Interface and GUI subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Interface and GUI|Open the canvas]] · [[Home|Subsystem map]]

## Interface
23 classes from ControlOptions.h, Display.h, HIDControlMapping.h, InputControls.h, Interface.h, TouchGestureDetector.h.

```mermaid
classDiagram
  direction LR
  namespace file_ControlOptions_h {
    class ControlOptions
    class ControlOptionsEditor
  }
  class Display
  namespace file_HIDControlMapping_h {
    class HIDControlMapping
    class HIDControlMappingHandle
    class HIDControlMappingHandles
    class HIDControlMappings
  }
  namespace file_InputControls_h {
    class InputControl
    class InputControlProfiles
    class InputControls
  }
  namespace file_Interface_h {
    class Gamepad
    class GamepadHandle
    class GamepadHandles
    class Gamepads
    class Interface
    class KeyBinding
    class KeyBindings
    class NullTouchArea
    class Touch
    class Touches
    class WindowsKeyboard
    class WindowsTouch
  }
  class TouchGestureDetector
  class Cartesians
  style Cartesians fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Delay
  style Delay fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLSetup
  style GLSetup fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class KeyList
  style KeyList fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class MoveableEditorWindow
  style MoveableEditorWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class NamedHandle
  style NamedHandle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Gamepad
  <<Handle>> GamepadHandle
  <<LinkedList>> GamepadHandles
  <<LinkedList>> Gamepads
  <<ListItem>> HIDControlMapping
  <<Handle>> HIDControlMappingHandle
  <<LinkedList>> HIDControlMappingHandles
  <<LinkedList>> HIDControlMappings
  <<ListItem>> InputControl
  <<LinkedList>> InputControlProfiles
  <<LinkedList>> InputControls
  <<ListItem>> KeyBinding
  <<LinkedList>> KeyBindings
  <<ListItem>> Touch
  <<LinkedList>> Touches
  Display o-- GLSetup
  GamepadHandle o-- Gamepad
  GamepadHandles "1" *-- "many" GamepadHandle : list
  Gamepads "1" *-- "many" Gamepad : list
  HIDControlMapping *-- Delay
  HIDControlMappingHandle o-- HIDControlMapping
  HIDControlMappingHandles "1" *-- "many" HIDControlMappingHandle : list
  HIDControlMappings "1" *-- "many" HIDControlMapping : list
  HIDControlMappings *-- HIDControlMappingHandles
  InputControl *-- KeyList
  InputControlProfiles "1" *-- "many" InputControls : list
  InputControls "1" *-- "many" InputControl : list
  Interface *-- Gamepads
  Interface *-- KeyList
  Interface *-- NullTouchArea
  Interface o-- Display
  Interface o-- Film
  KeyBindings "1" *-- "many" KeyBinding : list
  MoveableEditorWindow <|-- ControlOptionsEditor
  NamedHandle <|-- KeyBinding
  TouchGestureDetector *-- Cartesians
  Touches "1" *-- "many" Touch : list
```

## Interface / GUI (part 1 of 2)
61 classes from EditGUI.h, FastGUI.h, FileDialog.h, FileDialogTest.h, FormUI.h, FormUITest.h, Graphics.h, VirtualGUITest.h.

```mermaid
classDiagram
  direction LR
  namespace file_EditGUI_h {
    class FastFilmDialog
    class FastFilmDialogHandle
    class FastFilmDialogHandles
    class FastFilmDialogs
    class FastImageDialog
    class FastImageDialogHandle
    class FastImageDialogHandles
    class FastImageDialogs
    class MoveableEditorWindow
    class MoveableWindowManager
    class TempFilmReferencer
    class TempFilmReferencerHandle
    class TempFilmReferencerHandles
    class TempFilmReferencers
    class VirtualWindowNavigator
    class ZstringEditor
    class ZstringEditorHandle
    class ZstringEditorHandles
    class ZstringEditors
  }
  namespace file_FastGUI_h {
    class FastExtents
    class FastGUI
    class FastGUIState
    class FullscreenStringClassEditor
    class FullscreenStringClassTerminalEditor
    class FullscreenStringEditor
    class FullscreenStringTerminalEditor
    class FullscreenStringTerminalEditorChar
  }
  namespace file_FileDialog_h {
    class FileDialog
    class ModalFileDialogWindow
  }
  class FileDialogTest
  namespace file_FormUI_h {
    class FormEditorWidget
    class FormEditorWidgetFontProfile
    class FormEditorWindow
    class few_Angle
    class few_Blend
    class few_Button
    class few_ColorPick
    class few_DecimalTuner
    class few_Enumerated
    class few_EnumeratedList
    class few_FilmPicker
    class few_HRange
    class few_HSlider
    class few_Image
    class few_ImagePicker
    class few_IntegerTuner
    class few_Movement
    class few_Reserved
    class few_ReservedHandle
    class few_ReservedHandles
    class few_Reserveds
    class few_Text
    class few_Textbox
    class few_Toggle
    class few_ToggleList
    class few_VSlider
    class few_XYPad
  }
  class FormUITest
  class VirtualGraphics
  namespace file_VirtualGUITest_h {
    class VirtualGUITest
    class VirtualMoveableWindow
  }
  class ATexFont
  style ATexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Coord2d
  style Coord2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Delay
  style Delay fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Dim2d
  style Dim2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Dim2i
  style Dim2i fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColorDepth
  style FBOColorDepth fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindowStack
  style GLWindowStack fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GridSplitter
  style GridSplitter fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class KeyValuePair
  style KeyValuePair fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class RoundedRectangles
  style RoundedRectangles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ScreenPosition
  style ScreenPosition fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexFont
  style TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexFontHandles
  style TexFontHandles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VirtualGUI
  style VirtualGUI fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VirtualWindow
  style VirtualWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_UglyRGBPal
  style fx_UglyRGBPal fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> FastFilmDialog
  <<Handle>> FastFilmDialogHandle
  <<LinkedList>> FastFilmDialogHandles
  <<LinkedList>> FastFilmDialogs
  <<ListItem>> FastImageDialog
  <<Handle>> FastImageDialogHandle
  <<LinkedList>> FastImageDialogHandles
  <<LinkedList>> FastImageDialogs
  <<ListItem>> TempFilmReferencer
  <<Handle>> TempFilmReferencerHandle
  <<LinkedList>> TempFilmReferencerHandles
  <<LinkedList>> TempFilmReferencers
  <<Handle>> ZstringEditorHandle
  <<LinkedList>> ZstringEditorHandles
  <<LinkedList>> ZstringEditors
  <<Handle>> few_ReservedHandle
  <<LinkedList>> few_ReservedHandles
  <<LinkedList>> few_Reserveds
  FastFilmDialog o-- Film
  FastFilmDialogHandle o-- FastFilmDialog
  FastFilmDialogHandles "1" *-- "many" FastFilmDialogHandle : list
  FastFilmDialogs "1" *-- "many" FastFilmDialog : list
  FastGUI *-- Coord2d
  FastGUI *-- Dim2i
  FastGUI *-- FastGUIState
  FastGUI *-- RoundedRectangles
  FastGUI *-- TexFontHandles
  FastGUI *-- fx_UglyRGBPal
  FastGUI o-- ATexFont
  FastGUI o-- FileDialog
  FastGUI o-- TexFont
  FastGUI o-- VirtualGUI
  FastGUI o-- VirtualWindow
  FastGUIState *-- Coord2d
  FastGUIState *-- Dim2i
  FastGUIState o-- TexFont
  FastImageDialog *-- FileDialog
  FastImageDialogHandle o-- FastImageDialog
  FastImageDialogHandles "1" *-- "many" FastImageDialogHandle : list
  FastImageDialogs "1" *-- "many" FastImageDialog : list
  FileDialog *-- GLWindowStack
  FileDialog *-- ScreenPosition
  FileDialog o-- FBOColorDepth
  FileDialog o-- GLWindow
  FileDialogTest *-- FileDialog
  FormEditorWidget *-- FastExtents
  FormEditorWidget <|-- few_Angle
  FormEditorWidget <|-- few_Blend
  FormEditorWidget <|-- few_Button
  FormEditorWidget <|-- few_ColorPick
  FormEditorWidget <|-- few_DecimalTuner
  FormEditorWidget <|-- few_Enumerated
  FormEditorWidget <|-- few_EnumeratedList
  FormEditorWidget <|-- few_FilmPicker
  FormEditorWidget <|-- few_HRange
  FormEditorWidget <|-- few_HSlider
  FormEditorWidget <|-- few_Image
  FormEditorWidget <|-- few_ImagePicker
  FormEditorWidget <|-- few_IntegerTuner
  FormEditorWidget <|-- few_Movement
  FormEditorWidget <|-- few_Reserved
  FormEditorWidget <|-- few_Text
  FormEditorWidget <|-- few_Textbox
  FormEditorWidget <|-- few_Toggle
  FormEditorWidget <|-- few_ToggleList
  FormEditorWidget <|-- few_VSlider
  FormEditorWidget <|-- few_XYPad
  FormEditorWidget o-- FormEditorWidgetFontProfile
  FormEditorWidgetFontProfile *-- Dim2d
  FormEditorWidgetFontProfile *-- Dim2i
  FormEditorWidgetFontProfile o-- TexFont
  FormEditorWindow *-- FormEditorWidgetFontProfile
  FormEditorWindow *-- Proce55ors
  FormEditorWindow *-- few_ReservedHandles
  FormUITest *-- Proce55ors
  FormUITest *-- VirtualGUI
  FormUITest o-- FBOColorDepth
  FormUITest o-- Film
  FormUITest o-- FormEditorWindow
  FormUITest o-- GLWindow
  FullscreenStringClassEditor o-- FBOColorDepth
  FullscreenStringClassEditor o-- GLWindow
  FullscreenStringClassEditor o-- TexFont
  FullscreenStringClassTerminalEditor *-- Delay
  FullscreenStringClassTerminalEditor o-- FBOColorDepth
  FullscreenStringClassTerminalEditor o-- GLWindow
  FullscreenStringClassTerminalEditor o-- TexFont
  FullscreenStringEditor o-- FBOColorDepth
  FullscreenStringEditor o-- GLWindow
  FullscreenStringEditor o-- TexFont
  FullscreenStringTerminalEditor *-- Delay
  FullscreenStringTerminalEditor o-- FBOColorDepth
  FullscreenStringTerminalEditor o-- GLWindow
  FullscreenStringTerminalEditor o-- TexFont
  GLWindow <|-- FileDialogTest
  GLWindow <|-- FormUITest
  GLWindow <|-- FullscreenStringClassEditor
  GLWindow <|-- FullscreenStringClassTerminalEditor
  GLWindow <|-- FullscreenStringEditor
  GLWindow <|-- FullscreenStringTerminalEditor
  GLWindow <|-- ModalFileDialogWindow
  GLWindow <|-- MoveableWindowManager
  GLWindow <|-- VirtualGUITest
  ModalFileDialogWindow *-- GridSplitter
  ModalFileDialogWindow o-- FBOColorDepth
  ModalFileDialogWindow o-- FileDialog
  ModalFileDialogWindow o-- KeyValuePair
  MoveableEditorWindow *-- FastFilmDialogs
  MoveableEditorWindow *-- FastImageDialogs
  MoveableEditorWindow *-- TempFilmReferencers
  MoveableEditorWindow *-- VirtualWindow
  MoveableEditorWindow <|-- FormEditorWindow
  MoveableEditorWindow <|-- VirtualWindowNavigator
  MoveableEditorWindow <|-- ZstringEditor
  MoveableEditorWindow o-- Film
  MoveableEditorWindow o-- MoveableWindowManager
  MoveableWindowManager *-- Delay
  MoveableWindowManager *-- Proce55ors
  MoveableWindowManager *-- ScreenPosition
  MoveableWindowManager *-- VirtualGUI
  MoveableWindowManager o-- FBOColorDepth
  MoveableWindowManager o-- GLWindow
  Proce55or <|-- FileDialog
  Proce55or <|-- FormEditorWidget
  Proce55or <|-- MoveableEditorWindow
  Proce55or <|-- VirtualMoveableWindow
  TempFilmReferencer o-- Film
  TempFilmReferencerHandle o-- TempFilmReferencer
  TempFilmReferencerHandles "1" *-- "many" TempFilmReferencerHandle : list
  TempFilmReferencers "1" *-- "many" TempFilmReferencer : list
  VirtualGUITest *-- Proce55ors
  VirtualGraphics *-- FBOColorDepth
  VirtualGraphics *-- RoundedRectangles
  VirtualMoveableWindow *-- VirtualWindow
  VirtualWindowNavigator o-- VirtualWindow
  ZstringEditor o-- TexFont
  ZstringEditorHandle o-- ZstringEditor
  ZstringEditorHandles "1" *-- "many" ZstringEditorHandle : list
  ZstringEditors "1" *-- "many" ZstringEditor : list
  few_ImagePicker *-- FileDialog
  few_ReservedHandle o-- few_Reserved
  few_ReservedHandles "1" *-- "many" few_ReservedHandle : list
  few_Reserveds "1" *-- "many" few_Reserved : list
  few_Text *-- Dim2i
  few_Textbox o-- TexFont
```

## Interface / GUI (part 2 of 2)
16 classes from VirtualWindow.h.

```mermaid
classDiagram
  direction LR
  namespace file_VirtualWindow_h {
    class VirtualDisplay
    class VirtualGUI
    class VirtualGUIHandle
    class VirtualGUIHandles
    class VirtualGUIs
    class VirtualWindow
    class VirtualWindowHandle
    class VirtualWindowHandles
    class VirtualWindowSettings
    class VirtualWindowSettingsHeap
    class VirtualWindowSortItem
    class VirtualWindowSortItemHandle
    class VirtualWindowSortItemHandles
    class VirtualWindowSortItems
    class VirtualWindowStyle
    class VirtualWindows
  }
  class Delay
  style Delay fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55or
  style Proce55or fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55ors
  style Proce55ors fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TexFont
  style TexFont fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> VirtualDisplay
  <<ListItem>> VirtualGUI
  <<Handle>> VirtualGUIHandle
  <<LinkedList>> VirtualGUIHandles
  <<LinkedList>> VirtualGUIs
  <<ListItem>> VirtualWindow
  <<Handle>> VirtualWindowHandle
  <<LinkedList>> VirtualWindowHandles
  <<ListItem>> VirtualWindowSettings
  <<LinkedList>> VirtualWindowSettingsHeap
  <<ListItem>> VirtualWindowSortItem
  <<Handle>> VirtualWindowSortItemHandle
  <<LinkedList>> VirtualWindowSortItemHandles
  <<LinkedList>> VirtualWindowSortItems
  <<ListItem>> VirtualWindowStyle
  <<LinkedList>> VirtualWindows
  VirtualGUI *-- Delay
  VirtualGUI *-- VirtualWindowHandles
  VirtualGUI o-- GLWindow
  VirtualGUI o-- Proce55ors
  VirtualGUI o-- VirtualWindow
  VirtualGUI o-- VirtualWindowHandle
  VirtualGUIHandle o-- VirtualGUI
  VirtualGUIHandles "1" *-- "many" VirtualGUIHandle : list
  VirtualGUIs "1" *-- "many" VirtualGUI : list
  VirtualWindow *-- Delay
  VirtualWindow o-- Proce55or
  VirtualWindow o-- VirtualGUI
  VirtualWindow o-- VirtualWindowStyle
  VirtualWindowHandle o-- VirtualWindow
  VirtualWindowHandles "1" *-- "many" VirtualWindowHandle : list
  VirtualWindowSettingsHeap "1" *-- "many" VirtualWindowSettings : list
  VirtualWindowSortItem o-- VirtualWindowHandle
  VirtualWindowSortItemHandle o-- VirtualWindowSortItem
  VirtualWindowSortItemHandles "1" *-- "many" VirtualWindowSortItemHandle : list
  VirtualWindowSortItems "1" *-- "many" VirtualWindowSortItem : list
  VirtualWindowStyle o-- TexFont
  VirtualWindows "1" *-- "many" VirtualWindow : list
```
