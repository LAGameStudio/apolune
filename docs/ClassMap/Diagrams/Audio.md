---
title: Audio diagrams
tags: [class-map, mermaid]
---

# Audio: class diagrams

Mermaid class diagrams for the Audio subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Audio|Open the canvas]] · [[Home|Subsystem map]]

## Audio
54 classes from Audio.h, AudioSampleLookup.h, DJ.h.

```mermaid
classDiagram
  direction LR
  namespace file_Audio_h {
    class ALBuffer
    class ALBuffers
    class ALCDeviceContext
    class ALCDeviceContexts
    class ALCaptureStream
    class ALDeviceDescription
    class ALDeviceDescriptions
    class ALSound
    class ALSoundManager
    class ALSounds
    class ALSource
    class ALSources
    class ALUREStream
    class ALUREStreams
    class ALWaveForm
    class ALWaveForms
    class Audio
    class EAXReverb
    class EFX
    class EFXAutoWah
    class EFXAuxSlot
    class EFXAuxSlots
    class EFXChorus
    class EFXCompressor
    class EFXDistortion
    class EFXEcho
    class EFXEffect
    class EFXEqualizer
    class EFXFilter
    class EFXFlanger
    class EFXFrequencyShift
    class EFXPitchShift
    class EFXReverb
    class EFXRingMod
    class EFXVocalMorph
    class SoundEvent
    class SoundEventALUREStream
    class SoundEvents
    class SoundSequencer
    class SoundVector
  }
  namespace file_AudioSampleLookup_h {
    class AudioSampleLookup
    class AudioSampleLookupHandle
    class AudioSampleLookupHandles
    class AudioSampleLookups
  }
  namespace file_DJ_h {
    class DJ
    class DJEvent
    class DJEventHandle
    class DJEventHandles
    class DJEvents
    class DJStream
    class DJTrack
    class DJTrackHandle
    class DJTrackHandles
    class DJTracks
  }
  <<ListItem>> ALBuffer
  <<LinkedList>> ALBuffers
  <<ListItem>> ALCDeviceContext
  <<LinkedList>> ALCDeviceContexts
  <<ListItem>> ALDeviceDescription
  <<LinkedList>> ALDeviceDescriptions
  <<ListItem>> ALSound
  <<LinkedList>> ALSounds
  <<ListItem>> ALSource
  <<LinkedList>> ALSources
  <<ListItem>> ALUREStream
  <<LinkedList>> ALUREStreams
  <<ListItem>> ALWaveForm
  <<LinkedList>> ALWaveForms
  <<ListItem>> AudioSampleLookup
  <<Handle>> AudioSampleLookupHandle
  <<LinkedList>> AudioSampleLookupHandles
  <<LinkedList>> AudioSampleLookups
  <<ListItem>> DJEvent
  <<Handle>> DJEventHandle
  <<LinkedList>> DJEventHandles
  <<LinkedList>> DJEvents
  <<ListItem>> DJTrack
  <<Handle>> DJTrackHandle
  <<LinkedList>> DJTrackHandles
  <<LinkedList>> DJTracks
  <<ListItem>> EAXReverb
  <<ListItem>> EFXAutoWah
  <<ListItem>> EFXAuxSlot
  <<LinkedList>> EFXAuxSlots
  <<ListItem>> EFXChorus
  <<ListItem>> EFXCompressor
  <<ListItem>> EFXDistortion
  <<ListItem>> EFXEcho
  <<ListItem>> EFXEffect
  <<ListItem>> EFXEqualizer
  <<ListItem>> EFXFlanger
  <<ListItem>> EFXFrequencyShift
  <<ListItem>> EFXPitchShift
  <<ListItem>> EFXReverb
  <<ListItem>> EFXRingMod
  <<ListItem>> EFXVocalMorph
  <<ListItem>> SoundEvent
  <<ListItem>> SoundEventALUREStream
  <<LinkedList>> SoundEvents
  <<ListItem>> SoundSequencer
  ALBuffers "1" *-- "many" ALBuffer : list
  ALCDeviceContexts "1" *-- "many" ALCDeviceContext : list
  ALDeviceDescriptions "1" *-- "many" ALDeviceDescription : list
  ALSound *-- SoundVector
  ALSound o-- ALSource
  ALSound o-- ALWaveForm
  ALSoundManager *-- ALCDeviceContexts
  ALSoundManager *-- ALDeviceDescriptions
  ALSoundManager *-- ALSounds
  ALSoundManager *-- ALUREStreams
  ALSoundManager *-- ALWaveForms
  ALSoundManager *-- EFX
  ALSounds "1" *-- "many" ALSound : list
  ALSource *-- SoundVector
  ALSources "1" *-- "many" ALSource : list
  ALUREStream *-- SoundVector
  ALUREStream <|-- SoundEventALUREStream
  ALUREStream o-- ALSoundManager
  ALUREStream o-- ALSource
  ALUREStreams "1" *-- "many" ALUREStream : list
  ALWaveForm *-- ALBuffer
  ALWaveForms "1" *-- "many" ALWaveForm : list
  Audio *-- ALSoundManager
  AudioSampleLookupHandle o-- AudioSampleLookup
  AudioSampleLookupHandles "1" *-- "many" AudioSampleLookupHandle : list
  AudioSampleLookups "1" *-- "many" AudioSampleLookup : list
  DJ *-- DJEvents
  DJ *-- DJStream
  DJ *-- DJTracks
  DJEvent o-- DJStream
  DJEvent o-- DJTrack
  DJEventHandle o-- DJEvent
  DJEventHandles "1" *-- "many" DJEventHandle : list
  DJEvents "1" *-- "many" DJEvent : list
  DJStream o-- ALUREStream
  DJStream o-- DJTrack
  DJTrackHandle o-- DJTrack
  DJTrackHandles "1" *-- "many" DJTrackHandle : list
  DJTracks "1" *-- "many" DJTrack : list
  EAXReverb *-- SoundVector
  EFX *-- EFXEffect
  EFXAuxSlot *-- EFX
  EFXEffect *-- EFX
  EFXEffect <|-- EAXReverb
  EFXEffect <|-- EFXAutoWah
  EFXEffect <|-- EFXChorus
  EFXEffect <|-- EFXCompressor
  EFXEffect <|-- EFXDistortion
  EFXEffect <|-- EFXEcho
  EFXEffect <|-- EFXEqualizer
  EFXEffect <|-- EFXFlanger
  EFXEffect <|-- EFXFrequencyShift
  EFXEffect <|-- EFXPitchShift
  EFXEffect <|-- EFXReverb
  EFXEffect <|-- EFXRingMod
  EFXEffect <|-- EFXVocalMorph
  EFXEffect o-- EFXAuxSlot
  SoundEvent o-- SoundEventALUREStream
  SoundEventALUREStream o-- SoundEvent
  SoundEvents "1" *-- "many" SoundEvent : list
  SoundSequencer *-- SoundEvents
  SoundSequencer o-- Audio
```
