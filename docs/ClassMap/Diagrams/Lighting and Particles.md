---
title: Lighting and Particles diagrams
tags: [class-map, mermaid]
---

# Lighting and Particles: class diagrams

Mermaid class diagrams for the Lighting and Particles subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Lighting and Particles|Open the canvas]] · [[Home|Subsystem map]]

## Lighting
63 classes from Light2d.h, LightManager2d.h, LightManager2dTest.h, LightScattering.h, Lightning2dTest.h, LightningSystem2d.h, Lights.h.

```mermaid
classDiagram
  direction LR
  namespace file_Light2d_h {
    class GPUMultiLight2dController
    class GPUNoColorMultiLight2dController
    class GPUNoRadiusMultiLight2dController
    class GPUPulsingMultiLight2dController
    class Light2d
    class Light2dBase
    class Light2dController
    class Light2dHandle
    class Light2dHandles
    class Light2ds
    class ObjectiveObstruction
    class ObjectiveObstructions
    class Obstruction2d
    class Obstruction2dHandle
    class Obstruction2dHandles
    class Obstruction2ds
    class PulsingLight2d
    class PulsingSpot2d
    class ShadedLight2d
    class ShadedLightBoard2d
    class ShadedLightBoard2ds
    class ShadedNoColorLightBoard2d
    class ShadedNoColorLightBoard2ds
    class ShadedNoRadiusLightBoard2d
    class ShadedNoRadiusLightBoard2ds
    class ShadedPulsingLightBoard2d
    class ShadedPulsingLightBoard2ds
    class ShadedShadowlessLight2d
    class ShadowlessLight2d
    class ShadowlessPulsingLight2d
    class ShadowlessPulsingSpot2d
    class ShadowlessSpot2d
    class ShadowlessStaticLight2d
    class ShadowlessStaticSpot2d
    class Spot2d
    class StaticLight2d
    class StaticSpot2d
    class TriangleSpot2d
  }
  namespace file_LightManager2d_h {
    class LightDescription2d
    class LightDescriptions2d
    class LightManager2d
    class LightMasks
  }
  class LightManager2dTest
  class LightScattering
  class Lightning2dTest
  namespace file_LightningSystem2d_h {
    class GyratingLightningTree
    class LightningCircuit2d
    class LightningCircuit2dWalker
    class LightningCurve2d
    class LightningSystem2d
    class LightningSystem2dTest
    class LineTree
    class LineTreeNode
    class LineTreeNodes
    class LineTrees
    class MovingLightningSystem2d
    class MovingLightningSystem2dTree
    class MovingPoint2d
    class MovingPoints2d
  }
  namespace file_Lights_h {
    class Light
    class LightHandle
    class LightList
    class Lights
  }
  class Cartesians
  style Cartesians fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Crayons
  style Crayons fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColorDepth
  style FBOColorDepth fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GPUMultiLight2d
  style GPUMultiLight2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GPUNoColorMultiLight2d
  style GPUNoColorMultiLight2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GPUNoRadiusMultiLight2d
  style GPUNoRadiusMultiLight2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GPUPulsingMultiLight2d
  style GPUPulsingMultiLight2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LimitedWrappingProce55Viewer2d
  style LimitedWrappingProce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Line
  style Line fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Numbers
  style Numbers fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Polygons
  style Polygons fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Postprocessor
  style Postprocessor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55Controller
  style Proce55Controller fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> GPUMultiLight2dController
  <<ListItem>> GPUNoColorMultiLight2dController
  <<ListItem>> GPUNoRadiusMultiLight2dController
  <<ListItem>> GPUPulsingMultiLight2dController
  <<ListItem>> GyratingLightningTree
  <<ListItem>> Light
  <<ListItem>> Light2d
  <<ListItem>> Light2dBase
  <<ListItem>> Light2dController
  <<Handle>> Light2dHandle
  <<LinkedList>> Light2dHandles
  <<LinkedList>> Light2ds
  <<ListItem>> LightDescription2d
  <<LinkedList>> LightDescriptions2d
  <<Handle>> LightHandle
  <<LinkedList>> LightList
  <<ListItem>> LightManager2d
  <<LinkedList>> LightMasks
  <<ListItem>> LightScattering
  <<ListItem>> LightningCircuit2d
  <<ListItem>> LightningCircuit2dWalker
  <<ListItem>> LightningCurve2d
  <<LinkedList>> LightningSystem2d
  <<LinkedList>> Lights
  <<ListItem>> LineTree
  <<ListItem>> LineTreeNode
  <<LinkedList>> LineTreeNodes
  <<LinkedList>> LineTrees
  <<ListItem>> MovingLightningSystem2d
  <<ListItem>> MovingLightningSystem2dTree
  <<ListItem>> MovingPoint2d
  <<LinkedList>> MovingPoints2d
  <<ListItem>> ObjectiveObstruction
  <<LinkedList>> ObjectiveObstructions
  <<ListItem>> Obstruction2d
  <<Handle>> Obstruction2dHandle
  <<LinkedList>> Obstruction2dHandles
  <<LinkedList>> Obstruction2ds
  <<ListItem>> PulsingLight2d
  <<ListItem>> PulsingSpot2d
  <<ListItem>> ShadedLight2d
  <<ListItem>> ShadedLightBoard2d
  <<LinkedList>> ShadedLightBoard2ds
  <<ListItem>> ShadedNoColorLightBoard2d
  <<LinkedList>> ShadedNoColorLightBoard2ds
  <<ListItem>> ShadedNoRadiusLightBoard2d
  <<LinkedList>> ShadedNoRadiusLightBoard2ds
  <<ListItem>> ShadedPulsingLightBoard2d
  <<LinkedList>> ShadedPulsingLightBoard2ds
  <<ListItem>> ShadedShadowlessLight2d
  <<ListItem>> ShadowlessLight2d
  <<ListItem>> ShadowlessPulsingLight2d
  <<ListItem>> ShadowlessPulsingSpot2d
  <<ListItem>> ShadowlessSpot2d
  <<ListItem>> ShadowlessStaticLight2d
  <<ListItem>> ShadowlessStaticSpot2d
  <<ListItem>> Spot2d
  <<ListItem>> StaticLight2d
  <<ListItem>> StaticSpot2d
  <<ListItem>> TriangleSpot2d
  Cartesians <|-- LightMasks
  GLWindow <|-- LightManager2dTest
  GLWindow <|-- LightningSystem2dTest
  GPUMultiLight2dController o-- GPUMultiLight2d
  GPUMultiLight2dController o-- ShadedLightBoard2ds
  GPUNoColorMultiLight2dController o-- GPUNoColorMultiLight2d
  GPUNoColorMultiLight2dController o-- ShadedNoColorLightBoard2ds
  GPUNoRadiusMultiLight2dController o-- GPUNoRadiusMultiLight2d
  GPUNoRadiusMultiLight2dController o-- ShadedNoRadiusLightBoard2ds
  GPUPulsingMultiLight2dController o-- GPUPulsingMultiLight2d
  GPUPulsingMultiLight2dController o-- ShadedPulsingLightBoard2ds
  GyratingLightningTree *-- LightningSystem2d
  GyratingLightningTree *-- Line
  GyratingLightningTree *-- MovingLightningSystem2dTree
  Light *-- Proce55Controller
  Light2d *-- Obstruction2dHandles
  Light2d *-- Polygons
  Light2d <|-- Light2dController
  Light2d <|-- PulsingLight2d
  Light2d <|-- ShadedLight2d
  Light2d <|-- ShadowlessLight2d
  Light2d <|-- ShadowlessStaticLight2d
  Light2d <|-- Spot2d
  Light2d <|-- StaticLight2d
  Light2dBase <|-- Light2d
  Light2dController <|-- GPUMultiLight2dController
  Light2dController <|-- GPUNoColorMultiLight2dController
  Light2dController <|-- GPUNoRadiusMultiLight2dController
  Light2dController <|-- GPUPulsingMultiLight2dController
  Light2dHandle o-- Light2d
  Light2dHandles "1" *-- "many" Light2dHandle : list
  Light2ds "1" *-- "many" Light2d : list
  LightDescriptions2d "1" *-- "many" LightDescription2d : list
  LightHandle o-- Light
  LightList "1" *-- "many" LightHandle : list
  LightManager2d *-- FBOColorDepth
  LightManager2d *-- Light2ds
  LightManager2d *-- ObjectiveObstructions
  LightManager2d *-- Obstruction2ds
  LightManager2d *-- ShadedLightBoard2ds
  LightManager2d *-- ShadedNoColorLightBoard2ds
  LightManager2d *-- ShadedNoRadiusLightBoard2ds
  LightManager2d *-- ShadedPulsingLightBoard2ds
  LightManager2d o-- FBOColor
  LightManager2dTest *-- LightManager2d
  LightManager2dTest o-- Light2d
  LightningSystem2d "1" *-- "many" LightningCircuit2d : list
  LightningSystem2d *-- Line
  LightningSystem2dTest *-- GyratingLightningTree
  LightningSystem2dTest *-- LightningSystem2d
  LightningSystem2dTest *-- MovingLightningSystem2d
  LightningSystem2dTest *-- MovingPoints2d
  LightningSystem2dTest o-- LightningCircuit2d
  Lights "1" *-- "many" Light : list
  LimitedWrappingProce55Viewer2d <|-- Lightning2dTest
  LineTree *-- LineTreeNodes
  LineTree <|-- MovingLightningSystem2dTree
  LineTreeNode *-- Line
  LineTreeNode *-- LineTreeNodes
  LineTreeNode o-- LineTree
  LineTreeNodes "1" *-- "many" LineTreeNode : list
  LineTrees "1" *-- "many" LineTree : list
  MovingLightningSystem2d *-- LightningSystem2d
  MovingLightningSystem2d *-- Line
  MovingLightningSystem2d *-- MovingLightningSystem2dTree
  MovingLightningSystem2d *-- MovingPoints2d
  MovingLightningSystem2dTree o-- LightningSystem2d
  MovingPoints2d "1" *-- "many" MovingPoint2d : list
  MovingPoints2d *-- Line
  ObjectiveObstruction *-- Obstruction2ds
  ObjectiveObstructions "1" *-- "many" ObjectiveObstruction : list
  Obstruction2dHandle o-- Obstruction2d
  Obstruction2dHandles "1" *-- "many" Obstruction2dHandle : list
  Obstruction2ds "1" *-- "many" Obstruction2d : list
  Postprocessor <|-- LightScattering
  PulsingLight2d *-- Crayons
  PulsingLight2d *-- Numbers
  PulsingLight2d <|-- ShadowlessPulsingLight2d
  ShadedLight2d <|-- ShadedShadowlessLight2d
  ShadedLightBoard2d *-- GPUMultiLight2d
  ShadedLightBoard2ds "1" *-- "many" ShadedLightBoard2d : list
  ShadedNoColorLightBoard2d *-- GPUNoColorMultiLight2d
  ShadedNoColorLightBoard2ds "1" *-- "many" ShadedNoColorLightBoard2d : list
  ShadedNoRadiusLightBoard2d *-- GPUNoRadiusMultiLight2d
  ShadedNoRadiusLightBoard2ds "1" *-- "many" ShadedNoRadiusLightBoard2d : list
  ShadedPulsingLightBoard2d *-- GPUPulsingMultiLight2d
  ShadedPulsingLightBoard2ds "1" *-- "many" ShadedPulsingLightBoard2d : list
  Spot2d <|-- PulsingSpot2d
  Spot2d <|-- ShadowlessPulsingSpot2d
  Spot2d <|-- ShadowlessSpot2d
  Spot2d <|-- ShadowlessStaticSpot2d
  Spot2d <|-- StaticSpot2d
  Spot2d <|-- TriangleSpot2d
```

## Particles
24 classes from GameEffects.h, MultiPointSprite.h, Particle.h, Particle2d.h, Particles.h.

```mermaid
classDiagram
  direction LR
  namespace file_GameEffects_h {
    class Arboretum
    class Cloth
    class Cloud
    class Pendulum
    class Scatter
    class Smoke
  }
  namespace file_MultiPointSprite_h {
    class MultiColorMultiPointFilmTest
    class MultiColorMultiPointSprite
    class MultiColorMultiPointSpriteTest
    class MultiColorMultiPointSprites
    class MultiPointSprite
    class MultiPointSpriteTest
    class MultiPointSprites
  }
  class Particle
  namespace file_Particle2d_h {
    class Particlef2d
    class Particlei2d
    class c
    class h
  }
  namespace file_Particles_h {
    class ParticleMovie
    class ParticleMovies
    class ParticleProjector
    class ParticleSystem
    class ParticleSystems
    class Particles
  }
  class Euler
  style Euler fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Film
  style Film fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Forces
  style Forces fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Image2Model
  style Image2Model fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateModel
  style ImmediateModel fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Integrator
  style Integrator fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class LookAtPerspective
  style LookAtPerspective fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Spring
  style Spring fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticV
  style VBOStaticV fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVC
  style VBOStaticVC fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class t
  style t fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ts
  style ts fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Arboretum
  <<ListItem>> Cloth
  <<ListItem>> Cloud
  <<ListItem>> MultiColorMultiPointSprite
  <<LinkedList>> MultiColorMultiPointSprites
  <<ListItem>> MultiPointSprite
  <<LinkedList>> MultiPointSprites
  <<ListItem>> Particle
  <<ListItem>> ParticleMovie
  <<LinkedList>> ParticleMovies
  <<ListItem>> ParticleProjector
  <<ListItem>> ParticleSystem
  <<LinkedList>> ParticleSystems
  <<ListItem>> Particlef2d
  <<ListItem>> Particlei2d
  <<LinkedList>> Particles
  <<ListItem>> Pendulum
  <<ListItem>> Scatter
  <<ListItem>> Smoke
  <<LinkedList>> c
  <<ListItem>> h
  Cloth *-- Euler
  Cloud o-- Particle
  GLWindow <|-- MultiColorMultiPointFilmTest
  GLWindow <|-- MultiColorMultiPointSpriteTest
  GLWindow <|-- MultiPointSpriteTest
  MultiColorMultiPointFilmTest *-- LookAtPerspective
  MultiColorMultiPointFilmTest *-- MultiColorMultiPointSprite
  MultiColorMultiPointFilmTest o-- Film
  MultiColorMultiPointSprite *-- Image2Model
  MultiColorMultiPointSprite *-- ImmediateModel
  MultiColorMultiPointSprite *-- VBOStaticVC
  MultiColorMultiPointSpriteTest *-- LookAtPerspective
  MultiColorMultiPointSpriteTest *-- MultiColorMultiPointSprite
  MultiColorMultiPointSprites "1" *-- "many" MultiColorMultiPointSprite : list
  MultiPointSprite *-- VBOStaticV
  MultiPointSpriteTest *-- LookAtPerspective
  MultiPointSpriteTest *-- MultiPointSprite
  MultiPointSprites "1" *-- "many" MultiPointSprite : list
  ParticleMovie *-- ParticleSystems
  ParticleMovies "1" *-- "many" ParticleMovie : list
  ParticleProjector o-- ParticleMovie
  ParticleProjector o-- ParticleSystem
  ParticleSystem *-- Forces
  ParticleSystem *-- Particles
  ParticleSystem <|-- Arboretum
  ParticleSystem <|-- Cloth
  ParticleSystem <|-- Cloud
  ParticleSystem <|-- Pendulum
  ParticleSystem <|-- Scatter
  ParticleSystem <|-- Smoke
  ParticleSystem o-- Integrator
  ParticleSystems "1" *-- "many" ParticleSystem : list
  Particles "1" *-- "many" Particle : list
  Pendulum o-- Particle
  Pendulum o-- Spring
  c "1" *-- "many" t : list
  h o-- ts
```
