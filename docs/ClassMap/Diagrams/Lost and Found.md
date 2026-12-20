---
title: Lost and Found diagrams
tags: [class-map, mermaid]
---

# Lost and Found: class diagrams

Mermaid class diagrams for the Lost and Found subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Lost and Found|Open the canvas]] · [[Home|Subsystem map]]

## Lost and Found
21 classes from CLL.h, FANSI.h, HyperspaceLoadingSequence.h, Image2Fansi.h, Introduction.h, TitleMenu.h, TitleSequence.h.

```mermaid
classDiagram
  direction LR
  namespace file_CLL_h {
    class CL
    class Vec4
  }
  class fANSIClass
  namespace file_HyperspaceLoadingSequence_h {
    class HyperspaceLoadingSequence
    class HyperspaceLoadingSequenceUnthreaded
    class HyperspaceLoadingThread
  }
  namespace file_Image2Fansi_h {
    class ConvertFANSIs
    class FansiCompressedImage
    class FansiCompressedPixel
    class FansiPixel
    class Image2Fansi
    class Image2Fansis
    class Sheet2Fansi
    class Sheets2Fansis
  }
  class Introduction
  namespace file_TitleMenu_h {
    class ExitButton
    class LoginButton
    class MainMenu
    class MainMenuActual
    class OptionsButton
  }
  class TitleSequence
  class FBOColorDepth
  style FBOColorDepth fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LoadingSequence
  style LoadingSequence fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LoadingSequenceThread
  style LoadingSequenceThread fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Presentation
  style Presentation fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ThreadedLoadingSequence
  style ThreadedLoadingSequence fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolButton
  style fx_CoolButton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> HyperspaceLoadingThread
  <<ListItem>> Image2Fansi
  <<LinkedList>> Image2Fansis
  <<ListItem>> Sheet2Fansi
  <<LinkedList>> Sheets2Fansis
  ConvertFANSIs *-- Image2Fansis
  ConvertFANSIs *-- Sheets2Fansis
  GLWindow <|-- ConvertFANSIs
  GLWindow <|-- MainMenu
  HyperspaceLoadingSequence *-- FBOColorDepth
  HyperspaceLoadingThread o-- HyperspaceLoadingSequence
  Image2Fansis "1" *-- "many" Image2Fansi : list
  LoadingSequence <|-- HyperspaceLoadingSequenceUnthreaded
  LoadingSequenceThread <|-- HyperspaceLoadingThread
  MainMenu o-- MainMenuActual
  Presentation <|-- Introduction
  Presentation <|-- MainMenuActual
  Presentation <|-- TitleSequence
  Sheets2Fansis "1" *-- "many" Sheet2Fansi : list
  ThreadedLoadingSequence <|-- HyperspaceLoadingSequence
  fx_CoolButton <|-- ExitButton
  fx_CoolButton <|-- LoginButton
  fx_CoolButton <|-- OptionsButton
```

## Vintage
16 classes from BASIC.h.

```mermaid
classDiagram
  direction LR
  namespace file_BASIC_h {
    class BASICExpression
    class BASICExpressionHandle
    class BASICExpressionHandles
    class BASICExpressions
    class BASICFile
    class BASICFileHandle
    class BASICFileHandles
    class BASICFiles
    class BASICRoutine
    class BASICRoutineHandle
    class BASICRoutineHandles
    class BASICRoutines
    class BASICVariable
    class BASICVariableHandle
    class BASICVariableHandles
    class BASICVariables
  }
  <<ListItem>> BASICExpression
  <<Handle>> BASICExpressionHandle
  <<LinkedList>> BASICExpressionHandles
  <<LinkedList>> BASICExpressions
  <<ListItem>> BASICFile
  <<Handle>> BASICFileHandle
  <<LinkedList>> BASICFileHandles
  <<LinkedList>> BASICFiles
  <<ListItem>> BASICRoutine
  <<Handle>> BASICRoutineHandle
  <<LinkedList>> BASICRoutineHandles
  <<LinkedList>> BASICRoutines
  <<ListItem>> BASICVariable
  <<Handle>> BASICVariableHandle
  <<LinkedList>> BASICVariableHandles
  <<LinkedList>> BASICVariables
  BASICExpressionHandle o-- BASICExpression
  BASICExpressionHandles "1" *-- "many" BASICExpressionHandle : list
  BASICExpressions "1" *-- "many" BASICExpression : list
  BASICFileHandle o-- BASICFile
  BASICFileHandles "1" *-- "many" BASICFileHandle : list
  BASICFiles "1" *-- "many" BASICFile : list
  BASICRoutine o-- BASICExpressions
  BASICRoutineHandle o-- BASICRoutine
  BASICRoutineHandles "1" *-- "many" BASICRoutineHandle : list
  BASICRoutines "1" *-- "many" BASICRoutine : list
  BASICVariableHandle o-- BASICVariable
  BASICVariableHandles "1" *-- "many" BASICVariableHandle : list
  BASICVariables "1" *-- "many" BASICVariable : list
```
