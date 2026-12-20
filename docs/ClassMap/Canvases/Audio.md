---
title: Audio
color: '#da70d6'
tags: [class-map, canvas]
---

**Audio**: 54 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Audio|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## ALBuffer
`class ALBuffer : ListItem`  
Audio.h line 174 · Framework / Audio

## ALBuffers
`class ALBuffers : LinkedList`  
Audio.h line 200 · Framework / Audio
- Holds a list of `ALBuffer`

## ALCaptureStream
`class ALCaptureStream`  
Audio.h line 430 · Framework / Audio

## ALCDeviceContext
`class ALCDeviceContext : ListItem`  
Audio.h line 1019 · Framework / Audio

## ALCDeviceContexts
`class ALCDeviceContexts : LinkedList`  
Audio.h line 1069 · Framework / Audio
- Holds a list of `ALCDeviceContext`

## ALDeviceDescription
`class ALDeviceDescription : ListItem`  
Audio.h line 1633 · Framework / Audio

## ALDeviceDescriptions
`class ALDeviceDescriptions : LinkedList`  
Audio.h line 1638 · Framework / Audio
- Holds a list of `ALDeviceDescription`

## ALSound
`class ALSound : ListItem`  
Audio.h line 734 · Framework / Audio
- Contains `SoundVector`
- References `ALSource`, `ALWaveForm`

## ALSoundManager
`class ALSoundManager`  
Audio.h line 1653 · Framework / Audio
- Contains `ALCDeviceContexts`, `ALDeviceDescriptions`, `ALSounds`, `ALUREStreams`, `ALWaveForms`, `EFX`

## ALSounds
`class ALSounds : LinkedList`  
Audio.h line 988 · Framework / Audio
- Holds a list of `ALSound`

## ALSource
`class ALSource : ListItem`  
Audio.h line 220 · Framework / Audio
- Contains `SoundVector`

## ALSources
`class ALSources : LinkedList`  
Audio.h line 281 · Framework / Audio
- Holds a list of `ALSource`

## ALUREStream
`class ALUREStream : ListItem`  
Audio.h line 299 · Framework / Audio
- Contains `SoundVector`
- References `ALSoundManager`, `ALSource`
- 1 derived class

## ALUREStreams
`class ALUREStreams : LinkedList`  
Audio.h line 424 · Framework / Audio
- Holds a list of `ALUREStream`

## ALWaveForm
`class ALWaveForm : ListItem`  
Audio.h line 593 · Framework / Audio
- Contains `ALBuffer`

## ALWaveForms
`class ALWaveForms : LinkedList`  
Audio.h line 714 · Framework / Audio
- Holds a list of `ALWaveForm`

## Audio
`class Audio`  
Audio.h line 2037 · Framework / Audio
- Contains `ALSoundManager`

## EAXReverb
`class EAXReverb : EFXEffect`  
Audio.h line 1174 · Framework / Audio
- Contains `SoundVector`

## EFX
`class EFX`  
Audio.h line 1483 · Framework / Audio
- Contains `EFXEffect`

## EFXAutoWah
`class EFXAutoWah : EFXEffect`  
Audio.h line 1430 · Framework / Audio

## EFXAuxSlot
`class EFXAuxSlot : ListItem`  
Audio.h line 1101 · Framework / Audio
- Contains `EFX`

## EFXAuxSlots
`class EFXAuxSlots : LinkedList`  
Audio.h line 1119 · Framework / Audio

## EFXChorus
`class EFXChorus : EFXEffect`  
Audio.h line 1301 · Framework / Audio

## EFXCompressor
`class EFXCompressor : EFXEffect`  
Audio.h line 1445 · Framework / Audio

## EFXDistortion
`class EFXDistortion : EFXEffect`  
Audio.h line 1321 · Framework / Audio

## EFXEcho
`class EFXEcho : EFXEffect`  
Audio.h line 1338 · Framework / Audio

## EFXEffect
`class EFXEffect : ListItem`  
Audio.h line 1130 · Framework / Audio
- Contains `EFX`
- References `EFXAuxSlot`
- 13 derived classes

## EFXEqualizer
`class EFXEqualizer : EFXEffect`  
Audio.h line 1453 · Framework / Audio

## EFXFilter
`class EFXFilter`  
Audio.h line 1480 · Framework / Audio

## EFXFlanger
`class EFXFlanger : EFXEffect`  
Audio.h line 1355 · Framework / Audio

## EFXFrequencyShift
`class EFXFrequencyShift : EFXEffect`  
Audio.h line 1375 · Framework / Audio

## EFXPitchShift
`class EFXPitchShift : EFXEffect`  
Audio.h line 1406 · Framework / Audio

## EFXReverb
`class EFXReverb : EFXEffect`  
Audio.h line 1255 · Framework / Audio

## EFXRingMod
`class EFXRingMod : EFXEffect`  
Audio.h line 1417 · Framework / Audio

## EFXVocalMorph
`class EFXVocalMorph : EFXEffect`  
Audio.h line 1387 · Framework / Audio

## SoundEvent
`class SoundEvent : ListItem`  
Audio.h line 2074 · Framework / Audio
- References `SoundEventALUREStream`

## SoundEventALUREStream
`class SoundEventALUREStream : ALUREStream`  
Audio.h line 2068 · Framework / Audio
- References `SoundEvent`

## SoundEvents
`class SoundEvents : LinkedList`  
Audio.h line 2104 · Framework / Audio
- Holds a list of `SoundEvent`

## SoundSequencer
`class SoundSequencer : ListItem`  
Audio.h line 2110 · Framework / Audio
- Contains `SoundEvents`
- References `Audio`

## SoundVector
`struct SoundVector`  
Audio.h line 154 · Framework / Audio

## AudioSampleLookup
`class AudioSampleLookup : ListItem`  
AudioSampleLookup.h line 20 · Framework / Audio

## AudioSampleLookupHandle
`class AudioSampleLookupHandle : ListItem`  
AudioSampleLookup.h line 32 · Framework / Audio
- References `AudioSampleLookup`

## AudioSampleLookupHandles
`class AudioSampleLookupHandles : LinkedList`  
AudioSampleLookup.h line 32 · Framework / Audio
- Holds a list of `AudioSampleLookupHandle`

## AudioSampleLookups
`class AudioSampleLookups : LinkedList`  
AudioSampleLookup.h line 32 · Framework / Audio
- Holds a list of `AudioSampleLookup`

## DJ
`class DJ`  
DJ.h line 201 · Framework / Audio
- Contains `DJEvents`, `DJStream`, `DJTracks`

## DJEvent
`class DJEvent : ListItem`  
DJ.h line 108 · Framework / Audio
- References `DJStream`, `DJTrack`

## DJEventHandle
`class DJEventHandle : ListItem`  
DJ.h line 159 · Framework / Audio
- References `DJEvent`

## DJEventHandles
`class DJEventHandles : LinkedList`  
DJ.h line 159 · Framework / Audio
- Holds a list of `DJEventHandle`

## DJEvents
`class DJEvents : LinkedList`  
DJ.h line 159 · Framework / Audio
- Holds a list of `DJEvent`

## DJStream
`class DJStream`  
DJ.h line 48 · Framework / Audio
- References `ALUREStream`, `DJTrack`

## DJTrack
`class DJTrack : ListItem`  
DJ.h line 20 · Framework / Audio

## DJTrackHandle
`class DJTrackHandle : ListItem`  
DJ.h line 43 · Framework / Audio
- References `DJTrack`

## DJTrackHandles
`class DJTrackHandles : LinkedList`  
DJ.h line 43 · Framework / Audio
- Holds a list of `DJTrackHandle`

## DJTracks
`class DJTracks : LinkedList`  
DJ.h line 43 · Framework / Audio
- Holds a list of `DJTrack`
