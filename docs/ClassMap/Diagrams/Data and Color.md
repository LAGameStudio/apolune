---
title: Data and Color diagrams
tags: [class-map, mermaid]
---

# Data and Color: class diagrams

Mermaid class diagrams for the Data and Color subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Data and Color|Open the canvas]] · [[Home|Subsystem map]]

## Color
17 classes from ColorController.h, ColorField.h, ColorFieldTest.h, ColorNetwork.h, Crayon.h.

```mermaid
classDiagram
  direction LR
  namespace file_ColorController_h {
    class ColorController
    class ColorControllers
  }
  namespace file_ColorField_h {
    class ColorField
    class ColorFieldPoint
  }
  namespace file_ColorFieldTest_h {
    class ColorFieldTest
    class ColorGearTest
  }
  namespace file_ColorNetwork_h {
    class ColorGear
    class ColorNetwork
    class ColorNode
    class ColorWeb
    class ColorWebNode
  }
  namespace file_Crayon_h {
    class Crayon
    class CrayonBox
    class CrayonHandle
    class CrayonHandleHandle
    class CrayonHandleHandles
    class Crayons
  }
  class BlendProgram
  style BlendProgram fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Box
  style Box fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ComplexWaveProgram
  style ComplexWaveProgram fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> ColorController
  <<LinkedList>> ColorControllers
  <<LinkedList>> ColorField
  <<ListItem>> ColorFieldPoint
  <<LinkedList>> ColorGear
  <<LinkedList>> ColorNetwork
  <<ListItem>> ColorNode
  <<LinkedList>> ColorWeb
  <<ListItem>> ColorWebNode
  <<Handle>> CrayonHandle
  <<Handle>> CrayonHandleHandle
  <<LinkedList>> CrayonHandleHandles
  <<LinkedList>> Crayons
  ColorController *-- BlendProgram
  ColorController *-- ComplexWaveProgram
  ColorControllers "1" *-- "many" ColorController : list
  ColorField "1" *-- "many" ColorFieldPoint : list
  ColorField *-- Box
  ColorFieldTest *-- ColorField
  ColorGear "1" *-- "many" ColorNode : list
  ColorGearTest *-- ColorGear
  ColorNetwork "1" *-- "many" ColorNode : list
  ColorWeb "1" *-- "many" ColorWebNode : list
  CrayonHandleHandle o-- CrayonHandle
  CrayonHandleHandles "1" *-- "many" CrayonHandleHandle : list
  Crayons "1" *-- "many" CrayonHandle : list
  GLWindow <|-- ColorFieldTest
  GLWindow <|-- ColorGearTest
```

## Data
27 classes from BinaryFile.h, BinaryFileTest.h, FileLibrary.h, HistoryFileManager.h, KeyedDataStore.h, PropertySet.h, SaveData.h, SpecialPaths.h.

```mermaid
classDiagram
  direction LR
  namespace file_BinaryFile_h {
    class BinaryFile
    class BinaryFileWriteQueue
    class BinaryFileWriteQueued
  }
  class BinaryFileTest
  namespace file_FileLibrary_h {
    class ArchivedFile
    class FileLibrary
  }
  class HistoryFileManager
  namespace file_KeyedDataStore_h {
    class KeyedData
    class KeyedDataCartesian
    class KeyedDataCartesiand
    class KeyedDataCrayon
    class KeyedDataDouble
    class KeyedDataDoubleArray
    class KeyedDataFloat
    class KeyedDataFloatArray
    class KeyedDataImage
    class KeyedDataInteger
    class KeyedDataIntegerArray
    class KeyedDataStore
    class KeyedDataString
    class KeyedDataType
    class KeyedDataVertex
    class KeyedDataVertexd
  }
  class CPropertySet
  namespace file_SaveData_h {
    class SaveElement
    class SaveText
  }
  class SpecialPaths
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<LinkedList>> BinaryFileWriteQueue
  <<ListItem>> BinaryFileWriteQueued
  <<ListItem>> KeyedData
  <<ListItem>> KeyedDataCartesian
  <<ListItem>> KeyedDataCartesiand
  <<ListItem>> KeyedDataCrayon
  <<ListItem>> KeyedDataDouble
  <<ListItem>> KeyedDataDoubleArray
  <<ListItem>> KeyedDataFloat
  <<ListItem>> KeyedDataFloatArray
  <<ListItem>> KeyedDataImage
  <<ListItem>> KeyedDataInteger
  <<ListItem>> KeyedDataIntegerArray
  <<LinkedList>> KeyedDataStore
  <<ListItem>> KeyedDataString
  <<ListItem>> KeyedDataType
  <<ListItem>> KeyedDataVertex
  <<ListItem>> KeyedDataVertexd
  <<ListItem>> SaveElement
  BinaryFileWriteQueue "1" *-- "many" BinaryFileWriteQueued : list
  GLWindow <|-- BinaryFileTest
  KeyedData <|-- KeyedDataCartesian
  KeyedData <|-- KeyedDataCartesiand
  KeyedData <|-- KeyedDataCrayon
  KeyedData <|-- KeyedDataDouble
  KeyedData <|-- KeyedDataDoubleArray
  KeyedData <|-- KeyedDataFloat
  KeyedData <|-- KeyedDataFloatArray
  KeyedData <|-- KeyedDataImage
  KeyedData <|-- KeyedDataInteger
  KeyedData <|-- KeyedDataIntegerArray
  KeyedData <|-- KeyedDataString
  KeyedData <|-- KeyedDataType
  KeyedData <|-- KeyedDataVertex
  KeyedData <|-- KeyedDataVertexd
```

## Data Structures (part 1 of 2)
69 classes from Enumerated.h, FIFO.h, HashStore.h, Indexed.h, Kernel.h, LinkedList.h, ListItem.h, MemoryPool.h, Numbers.h, OrderedSet.h, PackedString.h, Recyclable.h, Reference.h, Set.h, Singleton.h, Statistic.h, StringIndexed.h, Strings.h, Variable.h.

```mermaid
classDiagram
  direction LR
  class Enumerated
  namespace file_FIFO_h {
    class Fifo
    class FifoNode
  }
  class HashStore
  class Indexed
  namespace file_Kernel_h {
    class CKernel
    class CKernelTask
  }
  namespace file_LinkedList_h {
    class Handles
    class LinkedList
    class ListItemHandle
    class ListItemHandles
    class TLinkedList
    class handle
    class handles
    class handleshandle
    class handleshandles
    class plural
    class singleHandle
    class singleHandles
    class singleHandlesHandle
    class singleHandlesHandles
    class t
    class ts
    class type_name
  }
  namespace file_ListItem_h {
    class Handle
    class ListItem
    class NamedHandle
  }
  namespace file_MemoryPool_h {
    class MemoryManager
    class MemoryPool
  }
  namespace file_Numbers_h {
    class Double
    class DoubleHandle
    class DoubleHandles
    class Doubles
    class Float
    class Floats
    class Integer
    class Integers
    class Number
    class NumberHandle
    class NumberHandles
    class Numbers
    class Pointer
    class Pointers
  }
  namespace file_OrderedSet_h {
    class OrderedNode
    class OrderedSet
  }
  class PackedString
  namespace file_Recyclable_h {
    class Collar
    class Leash
    class Recyclable
    class Recyclables
  }
  namespace file_Reference_h {
    class CAbstractRefCounter
    class CAutoRefCounter
    class CManualRefCounter
    class TAutoRefCounter
    class TReference
  }
  class Set
  namespace file_Singleton_h {
    class TAutoSingleton
    class TSingleton
  }
  namespace file_Statistic_h {
    class Statistic
    class Statistics
    class Total
    class Totals
  }
  class StringIndexed
  namespace file_Strings_h {
    class KeyValuePair
    class String
    class Strings
    class TextFile
  }
  namespace file_Variable_h {
    class Variable
    class Variables
  }
  class SafeImageLookupInt
  style SafeImageLookupInt fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SafeSoundLookup
  style SafeSoundLookup fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Zdisposable
  style Zdisposable fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Collar
  <<ListItem>> Double
  <<Handle>> DoubleHandle
  <<LinkedList>> DoubleHandles
  <<LinkedList>> Doubles
  <<ListItem>> Float
  <<LinkedList>> Floats
  <<Handle>> Handle
  <<LinkedList>> Handles
  <<ListItem>> HashStore
  <<ListItem>> Integer
  <<LinkedList>> Integers
  <<ListItem>> KeyValuePair
  <<ListItem>> Leash
  <<LinkedList>> LinkedList
  <<ListItem>> ListItem
  <<Handle>> ListItemHandle
  <<LinkedList>> ListItemHandles
  <<Handle>> NamedHandle
  <<ListItem>> Number
  <<Handle>> NumberHandle
  <<LinkedList>> NumberHandles
  <<LinkedList>> Numbers
  <<ListItem>> Pointer
  <<LinkedList>> Pointers
  <<ListItem>> Recyclable
  <<LinkedList>> Recyclables
  <<ListItem>> Statistic
  <<LinkedList>> Statistics
  <<ListItem>> String
  <<LinkedList>> Strings
  <<ListItem>> TLinkedList
  <<ListItem>> Total
  <<LinkedList>> Totals
  <<ListItem>> Variable
  <<LinkedList>> Variables
  <<ListItem>> handle
  <<LinkedList>> handles
  <<ListItem>> handleshandle
  <<LinkedList>> handleshandles
  <<LinkedList>> plural
  <<Handle>> singleHandle
  <<LinkedList>> singleHandles
  <<Handle>> singleHandlesHandle
  <<LinkedList>> singleHandlesHandles
  <<LinkedList>> t
  <<LinkedList>> ts
  <<ListItem>> type_name
  CAutoRefCounter <|-- CKernelTask
  CKernelTask *-- TReference
  CManualRefCounter <|-- CAbstractRefCounter
  CManualRefCounter <|-- CAutoRefCounter
  CManualRefCounter <|-- TAutoRefCounter
  Collar <|-- Recyclable
  DoubleHandle o-- Double
  DoubleHandles "1" *-- "many" DoubleHandle : list
  Doubles "1" *-- "many" Double : list
  Enumerated *-- SafeImageLookupInt
  Enumerated *-- SafeSoundLookup
  Fifo o-- FifoNode
  Floats "1" *-- "many" Float : list
  Handle <|-- NamedHandle
  Integers "1" *-- "many" Integer : list
  Leash o-- Recyclable
  ListItemHandles "1" *-- "many" ListItemHandle : list
  MemoryManager *-- MemoryPool
  MemoryPool *-- Zdisposable
  NumberHandle o-- Number
  NumberHandles "1" *-- "many" NumberHandle : list
  Numbers "1" *-- "many" Number : list
  OrderedSet o-- OrderedNode
  Pointers "1" *-- "many" Pointer : list
  Recyclable *-- Recyclables
  Statistics "1" *-- "many" Statistic : list
  String <|-- KeyValuePair
  TAutoRefCounter *-- TReference
  TSingleton <|-- CKernel
  TSingleton <|-- TAutoSingleton
  Total *-- Integers
  Totals "1" *-- "many" Total : list
  Variables "1" *-- "many" Variable : list
  handles "1" *-- "many" handle : list
  handleshandle o-- handles
  handleshandle o-- handleshandles
  handleshandles "1" *-- "many" handleshandle : list
  plural "1" *-- "many" t : list
  plural *-- Handles
  plural *-- ListItemHandle
  plural *-- ListItemHandles
  plural *-- handle
  plural *-- handles
  plural *-- handleshandle
  plural *-- handleshandles
  singleHandles "1" *-- "many" singleHandle : list
  singleHandlesHandle o-- singleHandles
  singleHandlesHandles "1" *-- "many" singleHandlesHandle : list
  ts "1" *-- "many" t : list
```

## Data Structures (part 2 of 2)
13 classes from ZIndexed.h, ZeroTypes.h.

```mermaid
classDiagram
  direction LR
  class ZIndexed
  namespace file_ZeroTypes_h {
    class Zbool
    class Zbyte
    class Zdisposable
    class Zdouble
    class Zfloat
    class Zint
    class Zpointer
    class Zstring
    class Zuint
    class Zushort
    class Zwas
    class pZpointer
  }
```
