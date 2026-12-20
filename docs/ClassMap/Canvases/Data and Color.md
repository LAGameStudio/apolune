---
title: Data and Color
color: '#8b949e'
tags: [class-map, canvas]
---

**Data and Color**: 126 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Data and Color|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## ColorController
`class ColorController : ListItem`  
ColorController.h line 21 · Framework / Color
- Contains [[Canvases/2D#BlendProgram]], [[Canvases/2D#ComplexWaveProgram]]
- Uses `Blends`, `Crayon`

## ColorControllers
`class ColorControllers : LinkedList`  
ColorController.h line 85 · Framework / Color
- Holds a list of `ColorController`

## ColorField
`class ColorField : LinkedList`  
ColorField.h line 27 · Framework / Color
- Holds a list of `ColorFieldPoint`
- Contains [[Canvases/Physics#Box]]

## ColorFieldPoint
`class ColorFieldPoint : ListItem`  
ColorField.h line 19 · Framework / Color
- Uses `Crayon`

## ColorFieldTest
`class ColorFieldTest : GLWindow`  
ColorFieldTest.h line 21 · Framework / Color
- Contains `ColorField`
- Uses `Crayon`

## ColorGearTest
`class ColorGearTest : GLWindow`  
ColorFieldTest.h line 78 · Framework / Color
- Contains `ColorGear`
- Uses `Crayon`

## ColorGear
`class ColorGear : LinkedList`  
ColorNetwork.h line 183 · Framework / Color
- Holds a list of `ColorNode`

## ColorNetwork
`class ColorNetwork : LinkedList`  
ColorNetwork.h line 26 · Framework / Color
- Holds a list of `ColorNode`

## ColorNode
`class ColorNode : ListItem`  
ColorNetwork.h line 19 · Framework / Color
- Uses `Crayon`

## ColorWeb
`class ColorWeb : LinkedList`  
ColorNetwork.h line 178 · Framework / Color
- Holds a list of `ColorWebNode`

## ColorWebNode
`class ColorWebNode : ListItem`  
ColorNetwork.h line 174 · Framework / Color

## Crayon
`struct Crayon`  
Crayon.h line 211 · Framework / Color

## CrayonBox
`class CrayonBox`  
Crayon.h line 751 · Framework / Color
- Uses `Indexed`

## CrayonHandle
`class CrayonHandle : ListItem`  
Crayon.h line 827 · Framework / Color
- Uses `Crayon`

## CrayonHandleHandle
`class CrayonHandleHandle : ListItem`  
Crayon.h line 839 · Framework / Color
- References `CrayonHandle`

## CrayonHandleHandles
`class CrayonHandleHandles : LinkedList`  
Crayon.h line 839 · Framework / Color
- Holds a list of `CrayonHandleHandle`

## Crayons
`class Crayons : LinkedList`  
Crayon.h line 839 · Framework / Color
- Holds a list of `CrayonHandle`
- Uses `Crayon`

## BinaryFile
`class BinaryFile`  
BinaryFile.h line 29 · Framework / Data

## BinaryFileWriteQueue
`class BinaryFileWriteQueue : LinkedList`  
BinaryFile.h line 355 · Framework / Data
- Holds a list of `BinaryFileWriteQueued`

## BinaryFileWriteQueued
`class BinaryFileWriteQueued : ListItem`  
BinaryFile.h line 303 · Framework / Data

## BinaryFileTest
`class BinaryFileTest : GLWindow`  
BinaryFileTest.h line 20 · Framework / Data

## ArchivedFile
`class ArchivedFile`  
FileLibrary.h line 28 · Framework / Data

## FileLibrary
`class FileLibrary`  
FileLibrary.h line 20 · Framework / Data

## HistoryFileManager
`class HistoryFileManager`  
HistoryFileManager.h line 38 · Framework / Data

## KeyedData
`class KeyedData : ListItem`  
KeyedDataStore.h line 43 · Framework / Data
- 14 derived classes

## KeyedDataCartesian
`class KeyedDataCartesian : KeyedData`  
KeyedDataStore.h line 247 · Framework / Data
- Uses `Cartesian`

## KeyedDataCartesiand
`class KeyedDataCartesiand : KeyedData`  
KeyedDataStore.h line 263 · Framework / Data
- Uses `Cartesiand`

## KeyedDataCrayon
`class KeyedDataCrayon : KeyedData`  
KeyedDataStore.h line 181 · Framework / Data
- Uses `Crayon`

## KeyedDataDouble
`class KeyedDataDouble : KeyedData`  
KeyedDataStore.h line 105 · Framework / Data

## KeyedDataDoubleArray
`class KeyedDataDoubleArray : KeyedData`  
KeyedDataStore.h line 161 · Framework / Data

## KeyedDataFloat
`class KeyedDataFloat : KeyedData`  
KeyedDataStore.h line 89 · Framework / Data

## KeyedDataFloatArray
`class KeyedDataFloatArray : KeyedData`  
KeyedDataStore.h line 141 · Framework / Data

## KeyedDataImage
`class KeyedDataImage : KeyedData`  
KeyedDataStore.h line 196 · Framework / Data
- Uses `GLImage`

## KeyedDataInteger
`class KeyedDataInteger : KeyedData`  
KeyedDataStore.h line 73 · Framework / Data

## KeyedDataIntegerArray
`class KeyedDataIntegerArray : KeyedData`  
KeyedDataStore.h line 121 · Framework / Data

## KeyedDataStore
`class KeyedDataStore : LinkedList`  
KeyedDataStore.h line 297 · Framework / Data

## KeyedDataString
`class KeyedDataString : KeyedData`  
KeyedDataStore.h line 57 · Framework / Data

## KeyedDataType
`class KeyedDataType : KeyedData`  
KeyedDataStore.h line 279 · Framework / Data

## KeyedDataVertex
`class KeyedDataVertex : KeyedData`  
KeyedDataStore.h line 215 · Framework / Data
- Uses `Vertex`

## KeyedDataVertexd
`class KeyedDataVertexd : KeyedData`  
KeyedDataStore.h line 231 · Framework / Data
- Uses `Vertexd`

## CPropertySet
`class CPropertySet`  
PropertySet.h line 39 · Framework / Data

## SaveElement
`class SaveElement : ListItem`  
SaveData.h line 32 · Framework / Data

## SaveText
`class SaveText`  
SaveData.h line 99 · Framework / Data

## SpecialPaths
`class SpecialPaths`  
SpecialPaths.h line 22 · Framework / Data

## Enumerated
`class Enumerated`  
Enumerated.h line 25 · Framework / Data Structures · template
- Contains [[Canvases/Core and Platform#SafeImageLookupInt]], [[Canvases/Core and Platform#SafeSoundLookup]]
- Uses `Indexed`

## Fifo
`class Fifo`  
FIFO.h line 24 · Framework / Data Structures · template
- References `FifoNode`

## FifoNode
`class FifoNode`  
FIFO.h line 17 · Framework / Data Structures · template

## HashStore
`class HashStore : ListItem`  
HashStore.h line 22 · Framework / Data Structures · template
- Uses `Indexed`
- 3 derived classes

## Indexed
`class Indexed`  
Indexed.h line 22 · Framework / Data Structures · template
- 4 derived classes

## CKernel
`class CKernel : TSingleton`  
Kernel.h line 79 · Framework / Data Structures

## CKernelTask
`class CKernelTask : CAutoRefCounter`  
Kernel.h line 42 · Framework / Data Structures
- Contains `TReference`
- 1 derived class

## handle (LinkedList.h)
`class handle : ListItem`  
LinkedList.h line 641 · Framework / Data Structures

## Handles
`class Handles : LinkedList`  
LinkedList.h line 453 · Framework / Data Structures
- 2 derived classes

## handles (LinkedList.h)
`class handles : LinkedList`  
LinkedList.h line 657 · Framework / Data Structures
- Holds a list of `handle`

## handleshandle
`class handleshandle : ListItem`  
LinkedList.h line 708 · Framework / Data Structures
- References `handles`, `handleshandles`

## handleshandles
`class handleshandles : LinkedList`  
LinkedList.h line 712 · Framework / Data Structures
- Holds a list of `handleshandle`

## LinkedList
`class LinkedList : ListItem`  
LinkedList.h line 334 · Framework / Data Structures
- 620 derived classes

## ListItemHandle
`class ListItemHandle : ListItem`  
LinkedList.h line 760 · Framework / Data Structures

## ListItemHandles
`class ListItemHandles : LinkedList`  
LinkedList.h line 760 · Framework / Data Structures
- Holds a list of `ListItemHandle`

## plural
`class plural : LinkedList`  
LinkedList.h line 48 · Framework / Data Structures
- Holds a list of `t`
- Contains `handle`, `Handles`, `handles`, `handleshandle`, `handleshandles`, `ListItemHandle`, `ListItemHandles`

## singleHandle
`class singleHandle : ListItem`  
LinkedList.h line 46 · Framework / Data Structures

## singleHandles
`class singleHandles : LinkedList`  
LinkedList.h line 46 · Framework / Data Structures
- Holds a list of `singleHandle`

## singleHandlesHandle
`class singleHandlesHandle : ListItem`  
LinkedList.h line 47 · Framework / Data Structures
- References `singleHandles`

## singleHandlesHandles
`class singleHandlesHandles : LinkedList`  
LinkedList.h line 47 · Framework / Data Structures
- Holds a list of `singleHandlesHandle`

## t
`class t : LinkedList`  
LinkedList.h line 313 · Framework / Data Structures

## TLinkedList
`class TLinkedList : ListItem`  
LinkedList.h line 481 · Framework / Data Structures · template

## ts
`class ts : LinkedList`  
LinkedList.h line 309 · Framework / Data Structures
- Holds a list of `t`

## type_name
`class type_name : ListItem`  
LinkedList.h line 65 · Framework / Data Structures

## Handle
`class Handle : ListItem`  
ListItem.h line 83 · Framework / Data Structures · template
- 8 derived classes

## ListItem
`class ListItem`  
ListItem.h line 32 · Framework / Data Structures
- 653 derived classes

## NamedHandle
`class NamedHandle : Handle`  
ListItem.h line 105 · Framework / Data Structures · template
- 3 derived classes

## MemoryManager
`class MemoryManager`  
MemoryPool.h line 36 · Framework / Data Structures
- Contains `MemoryPool`

## MemoryPool
`struct MemoryPool`  
MemoryPool.h line 27 · Framework / Data Structures
- Contains `Zdisposable`

## Double
`class Double : ListItem`  
Numbers.h line 266 · Framework / Data Structures

## DoubleHandle
`class DoubleHandle : ListItem`  
Numbers.h line 288 · Framework / Data Structures
- References `Double`

## DoubleHandles
`class DoubleHandles : LinkedList`  
Numbers.h line 288 · Framework / Data Structures
- Holds a list of `DoubleHandle`

## Doubles
`class Doubles : LinkedList`  
Numbers.h line 288 · Framework / Data Structures
- Holds a list of `Double`

## Float
`class Float : ListItem`  
Numbers.h line 173 · Framework / Data Structures

## Floats
`class Floats : LinkedList`  
Numbers.h line 199 · Framework / Data Structures
- Holds a list of `Float`

## Integer
`class Integer : ListItem`  
Numbers.h line 27 · Framework / Data Structures

## Integers
`class Integers : LinkedList`  
Numbers.h line 90 · Framework / Data Structures
- Holds a list of `Integer`

## Number
`class Number : ListItem`  
Numbers.h line 359 · Framework / Data Structures

## NumberHandle
`class NumberHandle : ListItem`  
Numbers.h line 442 · Framework / Data Structures
- References `Number`

## NumberHandles
`class NumberHandles : LinkedList`  
Numbers.h line 442 · Framework / Data Structures
- Holds a list of `NumberHandle`

## Numbers
`class Numbers : LinkedList`  
Numbers.h line 442 · Framework / Data Structures
- Holds a list of `Number`

## Pointer
`class Pointer : ListItem`  
Numbers.h line 510 · Framework / Data Structures

## Pointers
`class Pointers : LinkedList`  
Numbers.h line 518 · Framework / Data Structures
- Holds a list of `Pointer`

## OrderedNode
`class OrderedNode`  
OrderedSet.h line 31 · Framework / Data Structures · template

## OrderedSet
`class OrderedSet`  
OrderedSet.h line 40 · Framework / Data Structures · template
- References `OrderedNode`

## PackedString
`class PackedString : Indexed`  
PackedString.h line 20 · Framework / Data Structures

## Collar
`class Collar : ListItem`  
Recyclable.h line 19 · Framework / Data Structures
- 1 derived class

## Leash
`class Leash : ListItem`  
Recyclable.h line 59 · Framework / Data Structures · template
- References `Recyclable`

## Recyclable
`class Recyclable : Collar`  
Recyclable.h line 38 · Framework / Data Structures · template
- Contains `Recyclables`

## Recyclables
`class Recyclables : LinkedList`  
Recyclable.h line 119 · Framework / Data Structures · template

## CAbstractRefCounter
`class CAbstractRefCounter : CManualRefCounter`  
Reference.h line 179 · Framework / Data Structures

## CAutoRefCounter
`class CAutoRefCounter : CManualRefCounter`  
Reference.h line 157 · Framework / Data Structures
- 2 derived classes

## CManualRefCounter
`class CManualRefCounter`  
Reference.h line 126 · Framework / Data Structures
- 4 derived classes

## TAutoRefCounter
`class TAutoRefCounter : CManualRefCounter`  
Reference.h line 169 · Framework / Data Structures · template
- Contains `TReference`

## TReference
`class TReference`  
Reference.h line 38 · Framework / Data Structures · template

## Set
`class Set`  
Set.h line 23 · Framework / Data Structures · template

## TAutoSingleton
`class TAutoSingleton : TSingleton`  
Singleton.h line 83 · Framework / Data Structures · template
- 1 derived class

## TSingleton
`class TSingleton`  
Singleton.h line 42 · Framework / Data Structures · template
- 4 derived classes

## Statistic
`class Statistic : ListItem`  
Statistic.h line 20 · Framework / Data Structures

## Statistics
`class Statistics : LinkedList`  
Statistic.h line 62 · Framework / Data Structures
- Holds a list of `Statistic`

## Total
`class Total : ListItem`  
Statistic.h line 389 · Framework / Data Structures
- Contains `Integers`

## Totals
`class Totals : LinkedList`  
Statistic.h line 399 · Framework / Data Structures
- Holds a list of `Total`

## StringIndexed
`class StringIndexed`  
StringIndexed.h line 23 · Framework / Data Structures · template
- Uses `Indexed`

## KeyValuePair
`class KeyValuePair : String`  
Strings.h line 97 · Framework / Data Structures

## String
`class String : ListItem`  
Strings.h line 28 · Framework / Data Structures
- 2 derived classes

## Strings
`class Strings : LinkedList`  
Strings.h line 165 · Framework / Data Structures
- 1 derived class

## TextFile
`class TextFile`  
Strings.h line 574 · Framework / Data Structures

## Variable
`class Variable : ListItem`  
Variable.h line 26 · Framework / Data Structures
- Uses `Tween`

## Variables
`class Variables : LinkedList`  
Variable.h line 145 · Framework / Data Structures
- Holds a list of `Variable`

## pZpointer
`class pZpointer`  
ZeroTypes.h line 1613 · Framework / Data Structures · template

## Zbool
`class Zbool`  
ZeroTypes.h line 68 · Framework / Data Structures

## Zbyte
`class Zbyte`  
ZeroTypes.h line 346 · Framework / Data Structures

## Zdisposable
`class Zdisposable`  
ZeroTypes.h line 1678 · Framework / Data Structures · template

## Zdouble
`class Zdouble`  
ZeroTypes.h line 981 · Framework / Data Structures

## Zfloat
`class Zfloat`  
ZeroTypes.h line 117 · Framework / Data Structures

## Zint
`class Zint`  
ZeroTypes.h line 628 · Framework / Data Structures

## Zpointer
`class Zpointer`  
ZeroTypes.h line 1564 · Framework / Data Structures · template

## Zstring
`class Zstring`  
ZeroTypes.h line 1163 · Framework / Data Structures

## Zuint
`class Zuint`  
ZeroTypes.h line 851 · Framework / Data Structures

## Zushort
`class Zushort`  
ZeroTypes.h line 510 · Framework / Data Structures

## Zwas
`class Zwas`  
ZeroTypes.h line 87 · Framework / Data Structures

## ZIndexed
`class ZIndexed`  
ZIndexed.h line 22 · Framework / Data Structures · template

## BlendProgram (in 2D)
Defined in [[Canvases/2D#BlendProgram]] (Art.h line 31).

## Box (in Physics)
Defined in [[Canvases/Physics#Box]] (Trigger.h line 557).

## ComplexWaveProgram (in 2D)
Defined in [[Canvases/2D#ComplexWaveProgram]] (ComplexWave.h line 57).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## SafeImageLookupInt (in Core and Platform)
Defined in [[Canvases/Core and Platform#SafeImageLookupInt]] (SafeMediaLookup.h line 155).

## SafeSoundLookup (in Core and Platform)
Defined in [[Canvases/Core and Platform#SafeSoundLookup]] (SafeMediaLookup.h line 159).
