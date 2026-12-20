---
title: Lighting and Particles
color: '#58a6ff'
tags: [class-map, canvas]
---

**Lighting and Particles**: 87 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Lighting and Particles|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## GPUMultiLight2dController
`class GPUMultiLight2dController : Light2dController`  
Light2d.h line 1451 · Framework / Lighting
- References [[Canvases/Shaders#GPUMultiLight2d]], `ShadedLightBoard2ds`

## GPUNoColorMultiLight2dController
`class GPUNoColorMultiLight2dController : Light2dController`  
Light2d.h line 1487 · Framework / Lighting
- References [[Canvases/Shaders#GPUNoColorMultiLight2d]], `ShadedNoColorLightBoard2ds`

## GPUNoRadiusMultiLight2dController
`class GPUNoRadiusMultiLight2dController : Light2dController`  
Light2d.h line 1469 · Framework / Lighting
- References [[Canvases/Shaders#GPUNoRadiusMultiLight2d]], `ShadedNoRadiusLightBoard2ds`

## GPUPulsingMultiLight2dController
`class GPUPulsingMultiLight2dController : Light2dController`  
Light2d.h line 1505 · Framework / Lighting
- References [[Canvases/Shaders#GPUPulsingMultiLight2d]], `ShadedPulsingLightBoard2ds`

## Light2d
`class Light2d : Light2dBase`  
Light2d.h line 335 · Framework / Lighting
- Contains `Obstruction2dHandles`, [[Canvases/3D#Polygons]]
- Uses `Blends`, `Cartesiand`, `Crayon`, `GLImage`, `Vertexd`
- 7 derived classes

## Light2dBase
`class Light2dBase : ListItem`  
Light2d.h line 330 · Framework / Lighting
- 1 derived class

## Light2dController
`class Light2dController : Light2d`  
Light2d.h line 1438 · Framework / Lighting
- 4 derived classes

## Light2dHandle
`class Light2dHandle : ListItem`  
Light2d.h line 666 · Framework / Lighting
- References `Light2d`

## Light2dHandles
`class Light2dHandles : LinkedList`  
Light2d.h line 666 · Framework / Lighting
- Holds a list of `Light2dHandle`

## Light2ds
`class Light2ds : LinkedList`  
Light2d.h line 1523 · Framework / Lighting
- Holds a list of `Light2d`
- Uses `Cartesian`, `Crayon`

## ObjectiveObstruction
`class ObjectiveObstruction : ListItem`  
Light2d.h line 283 · Framework / Lighting
- Contains `Obstruction2ds`
- Uses `Vertexd`

## ObjectiveObstructions
`class ObjectiveObstructions : LinkedList`  
Light2d.h line 304 · Framework / Lighting
- Holds a list of `ObjectiveObstruction`
- Uses `Crayon`

## Obstruction2d
`struct Obstruction2d : ListItem`  
Light2d.h line 77 · Framework / Lighting
- Uses `Crayon`, `Vertexd`

## Obstruction2dHandle
`class Obstruction2dHandle : ListItem`  
Light2d.h line 168 · Framework / Lighting
- References `Obstruction2d`

## Obstruction2dHandles
`class Obstruction2dHandles : LinkedList`  
Light2d.h line 168 · Framework / Lighting
- Holds a list of `Obstruction2dHandle`

## Obstruction2ds
`class Obstruction2ds : LinkedList`  
Light2d.h line 171 · Framework / Lighting
- Holds a list of `Obstruction2d`
- Uses `Crayon`, `Vertexd`

## PulsingLight2d
`class PulsingLight2d : Light2d`  
Light2d.h line 949 · Framework / Lighting
- Contains [[Canvases/Data and Color#Crayons]], [[Canvases/Data and Color#Numbers]]
- Uses `Crayon`
- 1 derived class

## PulsingSpot2d
`class PulsingSpot2d : Spot2d`  
Light2d.h line 1040 · Framework / Lighting

## ShadedLight2d
`class ShadedLight2d : Light2d`  
Light2d.h line 811 · Framework / Lighting
- Uses `Cartesiand`
- 1 derived class

## ShadedLightBoard2d
`class ShadedLightBoard2d : ListItem`  
Light2d.h line 1164 · Framework / Lighting
- Contains [[Canvases/Shaders#GPUMultiLight2d]]

## ShadedLightBoard2ds
`class ShadedLightBoard2ds : LinkedList`  
Light2d.h line 1182 · Framework / Lighting
- Holds a list of `ShadedLightBoard2d`

## ShadedNoColorLightBoard2d
`class ShadedNoColorLightBoard2d : ListItem`  
Light2d.h line 1299 · Framework / Lighting
- Contains [[Canvases/Shaders#GPUNoColorMultiLight2d]]

## ShadedNoColorLightBoard2ds
`class ShadedNoColorLightBoard2ds : LinkedList`  
Light2d.h line 1317 · Framework / Lighting
- Holds a list of `ShadedNoColorLightBoard2d`

## ShadedNoRadiusLightBoard2d
`class ShadedNoRadiusLightBoard2d : ListItem`  
Light2d.h line 1232 · Framework / Lighting
- Contains [[Canvases/Shaders#GPUNoRadiusMultiLight2d]]

## ShadedNoRadiusLightBoard2ds
`class ShadedNoRadiusLightBoard2ds : LinkedList`  
Light2d.h line 1250 · Framework / Lighting
- Holds a list of `ShadedNoRadiusLightBoard2d`

## ShadedPulsingLightBoard2d
`class ShadedPulsingLightBoard2d : ListItem`  
Light2d.h line 1365 · Framework / Lighting
- Contains [[Canvases/Shaders#GPUPulsingMultiLight2d]]

## ShadedPulsingLightBoard2ds
`class ShadedPulsingLightBoard2ds : LinkedList`  
Light2d.h line 1383 · Framework / Lighting
- Holds a list of `ShadedPulsingLightBoard2d`

## ShadedShadowlessLight2d
`class ShadedShadowlessLight2d : ShadedLight2d`  
Light2d.h line 886 · Framework / Lighting
- Uses `Cartesiand`

## ShadowlessLight2d
`class ShadowlessLight2d : Light2d`  
Light2d.h line 1104 · Framework / Lighting
- Uses `Cartesiand`

## ShadowlessPulsingLight2d
`class ShadowlessPulsingLight2d : PulsingLight2d`  
Light2d.h line 1013 · Framework / Lighting

## ShadowlessPulsingSpot2d
`class ShadowlessPulsingSpot2d : Spot2d`  
Light2d.h line 1049 · Framework / Lighting

## ShadowlessSpot2d
`class ShadowlessSpot2d : Spot2d`  
Light2d.h line 1058 · Framework / Lighting

## ShadowlessStaticLight2d
`class ShadowlessStaticLight2d : Light2d`  
Light2d.h line 1005 · Framework / Lighting

## ShadowlessStaticSpot2d
`class ShadowlessStaticSpot2d : Spot2d`  
Light2d.h line 1031 · Framework / Lighting

## Spot2d
`class Spot2d : Light2d`  
Light2d.h line 669 · Framework / Lighting
- Uses `Cartesiand`
- 6 derived classes

## StaticLight2d
`class StaticLight2d : Light2d`  
Light2d.h line 993 · Framework / Lighting

## StaticSpot2d
`class StaticSpot2d : Spot2d`  
Light2d.h line 1022 · Framework / Lighting

## TriangleSpot2d
`class TriangleSpot2d : Spot2d`  
Light2d.h line 1077 · Framework / Lighting

## LightDescription2d
`class LightDescription2d : ListItem`  
LightManager2d.h line 286 · Framework / Lighting
- Uses `Blends`, `Crayon`, `GLImage`, `Vertexd`

## LightDescriptions2d
`class LightDescriptions2d : LinkedList`  
LightManager2d.h line 397 · Framework / Lighting
- Holds a list of `LightDescription2d`

## LightManager2d
`class LightManager2d : ListItem`  
LightManager2d.h line 25 · Framework / Lighting
- Contains [[Canvases/OpenGL#FBOColorDepth]], `Light2ds`, `ObjectiveObstructions`, `Obstruction2ds`, `ShadedLightBoard2ds`, `ShadedNoColorLightBoard2ds`, `ShadedNoRadiusLightBoard2ds`, `ShadedPulsingLightBoard2ds`
- References [[Canvases/OpenGL#FBOColor]]
- Uses `Blends`, `Cartesian`, `Crayon`
- 1 derived class

## LightMasks
`class LightMasks : Cartesians`  
LightManager2d.h line 269 · Framework / Lighting
- Uses `Crayon`

## LightManager2dTest
`class LightManager2dTest : GLWindow`  
LightManager2dTest.h line 19 · Framework / Lighting
- Contains `LightManager2d`
- References `Light2d`
- Uses `GLImage`

## Lightning2dTest
`class Lightning2dTest : LimitedWrappingProce55Viewer2d`  
Lightning2dTest.h line 20 · Framework / Lighting

## GyratingLightningTree
`class GyratingLightningTree : ListItem`  
LightningSystem2d.h line 825 · Framework / Lighting
- Contains `LightningSystem2d`, [[Canvases/Physics#Line]], `MovingLightningSystem2dTree`
- Uses `Tween`

## LightningCircuit2d
`class LightningCircuit2d : ListItem`  
LightningSystem2d.h line 360 · Framework / Lighting
- Uses `Crayon`, `Tween`, `Vertexd`

## LightningCircuit2dWalker
`class LightningCircuit2dWalker : ListItem`  
LightningSystem2d.h line 870 · Framework / Lighting

## LightningCurve2d
`class LightningCurve2d : ListItem`  
LightningSystem2d.h line 356 · Framework / Lighting

## LightningSystem2d
`class LightningSystem2d : LinkedList`  
LightningSystem2d.h line 525 · Framework / Lighting
- Holds a list of `LightningCircuit2d`
- Contains [[Canvases/Physics#Line]]

## LightningSystem2dTest
`class LightningSystem2dTest : GLWindow`  
LightningSystem2d.h line 873 · Framework / Lighting
- Contains `GyratingLightningTree`, `LightningSystem2d`, `MovingLightningSystem2d`, `MovingPoints2d`
- References `LightningCircuit2d`

## LineTree
`class LineTree : ListItem`  
LightningSystem2d.h line 55 · Framework / Lighting
- Contains `LineTreeNodes`
- 1 derived class

## LineTreeNode
`class LineTreeNode : ListItem`  
LightningSystem2d.h line 28 · Framework / Lighting
- Contains [[Canvases/Physics#Line]], `LineTreeNodes`
- References `LineTree`

## LineTreeNodes
`class LineTreeNodes : LinkedList`  
LightningSystem2d.h line 50 · Framework / Lighting
- Holds a list of `LineTreeNode`

## LineTrees
`class LineTrees : LinkedList`  
LightningSystem2d.h line 146 · Framework / Lighting
- Holds a list of `LineTree`

## MovingLightningSystem2d
`class MovingLightningSystem2d : ListItem`  
LightningSystem2d.h line 697 · Framework / Lighting
- Contains `LightningSystem2d`, [[Canvases/Physics#Line]], `MovingLightningSystem2dTree`, `MovingPoints2d`
- Uses `Crayon`, `Tween`

## MovingLightningSystem2dTree
`class MovingLightningSystem2dTree : LineTree`  
LightningSystem2d.h line 653 · Framework / Lighting
- References `LightningSystem2d`
- Uses `Tween`

## MovingPoint2d
`class MovingPoint2d : ListItem`  
LightningSystem2d.h line 152 · Framework / Lighting
- Uses `Crayon`, `Tween`, `Vertexd`

## MovingPoints2d
`class MovingPoints2d : LinkedList`  
LightningSystem2d.h line 193 · Framework / Lighting
- Holds a list of `MovingPoint2d`
- Contains [[Canvases/Physics#Line]]
- Uses `Blends`

## Light
`class Light : ListItem`  
Lights.h line 42 · Framework / Lighting
- Contains [[Canvases/Proce55 Processes#Proce55Controller]]
- Uses `Blends`, `Crayon`, `Vertex`

## LightHandle
`class LightHandle : ListItem`  
Lights.h line 110 · Framework / Lighting
- References `Light`

## LightList
`class LightList : LinkedList`  
Lights.h line 119 · Framework / Lighting
- Holds a list of `LightHandle`

## Lights
`class Lights : LinkedList`  
Lights.h line 135 · Framework / Lighting
- Holds a list of `Light`
- Uses `Vertex`

## LightScattering
`class LightScattering : Postprocessor`  
LightScattering.h line 31 · Framework / Lighting

## Arboretum
`class Arboretum : ParticleSystem`  
GameEffects.h line 358 · Framework / Particles

## Cloth
`class Cloth : ParticleSystem`  
GameEffects.h line 257 · Framework / Particles
- Contains [[Canvases/3D#Euler]]
- Uses `Vertex`

## Cloud
`class Cloud : ParticleSystem`  
GameEffects.h line 330 · Framework / Particles
- References `Particle`
- Uses `Vertex`

## Pendulum
`class Pendulum : ParticleSystem`  
GameEffects.h line 95 · Framework / Particles
- References `Particle`, [[Canvases/Physics#Spring]]
- Uses `Vertex`

## Scatter
`class Scatter : ParticleSystem`  
GameEffects.h line 35 · Framework / Particles

## Smoke
`class Smoke : ParticleSystem`  
GameEffects.h line 194 · Framework / Particles
- Uses `Vertex`

## MultiColorMultiPointFilmTest
`class MultiColorMultiPointFilmTest : GLWindow`  
MultiPointSprite.h line 341 · Framework / Particles
- Contains [[Canvases/3D#LookAtPerspective]], `MultiColorMultiPointSprite`
- References [[Canvases/2D#Film]]

## MultiColorMultiPointSprite
`class MultiColorMultiPointSprite : ListItem`  
MultiPointSprite.h line 109 · Framework / Particles
- Contains [[Canvases/2D#Image2Model]], [[Canvases/3D#ImmediateModel]], [[Canvases/OpenGL#VBOStaticVC]]
- Uses `Blends`, `GLImage`, `Vertexd`

## MultiColorMultiPointSprites
`class MultiColorMultiPointSprites : LinkedList`  
MultiPointSprite.h line 255 · Framework / Particles
- Holds a list of `MultiColorMultiPointSprite`

## MultiColorMultiPointSpriteTest
`class MultiColorMultiPointSpriteTest : GLWindow`  
MultiPointSprite.h line 301 · Framework / Particles
- Contains [[Canvases/3D#LookAtPerspective]], `MultiColorMultiPointSprite`

## MultiPointSprite
`class MultiPointSprite : ListItem`  
MultiPointSprite.h line 27 · Framework / Particles
- Contains [[Canvases/OpenGL#VBOStaticV]]
- Uses `Blends`, `Crayon`, `GLImage`, `Vertexd`

## MultiPointSprites
`class MultiPointSprites : LinkedList`  
MultiPointSprite.h line 104 · Framework / Particles
- Holds a list of `MultiPointSprite`

## MultiPointSpriteTest
`class MultiPointSpriteTest : GLWindow`  
MultiPointSprite.h line 263 · Framework / Particles
- Contains [[Canvases/3D#LookAtPerspective]], `MultiPointSprite`

## Particle
`class Particle : ListItem`  
Particle.h line 34 · Framework / Particles
- Uses `Vertex`

## c
`class c : LinkedList`  
Particle2d.h line 25 · Framework / Particles
- Holds a list of [[Canvases/Data and Color#t]]

## h
`class h : ListItem`  
Particle2d.h line 39 · Framework / Particles
- References [[Canvases/Data and Color#ts]]

## Particlef2d
`class Particlef2d : ListItem`  
Particle2d.h line 172 · Framework / Particles
- 4 derived classes

## Particlei2d
`class Particlei2d : ListItem`  
Particle2d.h line 186 · Framework / Particles

## ParticleMovie
`class ParticleMovie : ListItem`  
Particles.h line 173 · Framework / Particles
- Contains `ParticleSystems`

## ParticleMovies
`class ParticleMovies : LinkedList`  
Particles.h line 193 · Framework / Particles
- Holds a list of `ParticleMovie`

## ParticleProjector
`class ParticleProjector : ListItem`  
Particles.h line 203 · Framework / Particles
- References `ParticleMovie`, `ParticleSystem`

## Particles
`class Particles : LinkedList`  
Particles.h line 33 · Framework / Particles
- Holds a list of `Particle`

## ParticleSystem
`class ParticleSystem : ListItem`  
Particles.h line 41 · Framework / Particles
- Contains [[Canvases/Physics#Forces]], `Particles`
- References [[Canvases/Not In Project#Integrator]]
- Uses `Vertex`
- 6 derived classes

## ParticleSystems
`class ParticleSystems : LinkedList`  
Particles.h line 168 · Framework / Particles
- Holds a list of `ParticleSystem`

## Cartesians (in 3D)
Defined in [[Canvases/3D#Cartesians]] (Cartesian.h line 565).

## Crayons (in Data and Color)
Defined in [[Canvases/Data and Color#Crayons]] (Crayon.h line 839).

## Euler (in 3D)
Defined in [[Canvases/3D#Euler]] (Matrix16.h line 25).

## FBOColor (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColor]] (FBO.h line 1036).

## FBOColorDepth (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColorDepth]] (FBO.h line 1115).

## Film (in 2D)
Defined in [[Canvases/2D#Film]] (Film.h line 34).

## Forces (in Physics)
Defined in [[Canvases/Physics#Forces]] (Force.h line 33).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## GPUMultiLight2d (in Shaders)
Defined in [[Canvases/Shaders#GPUMultiLight2d]] (Shadows2DShader.h line 79).

## GPUNoColorMultiLight2d (in Shaders)
Defined in [[Canvases/Shaders#GPUNoColorMultiLight2d]] (Shadows2DShader.h line 344).

## GPUNoRadiusMultiLight2d (in Shaders)
Defined in [[Canvases/Shaders#GPUNoRadiusMultiLight2d]] (Shadows2DShader.h line 202).

## GPUPulsingMultiLight2d (in Shaders)
Defined in [[Canvases/Shaders#GPUPulsingMultiLight2d]] (Shadows2DShader.h line 469).

## Image2Model (in 2D)
Defined in [[Canvases/2D#Image2Model]] (Image2Model.h line 46).

## ImmediateModel (in 3D)
Defined in [[Canvases/3D#ImmediateModel]] (Model.h line 74).

## Integrator (in Not In Project)
Defined in [[Canvases/Not In Project#Integrator]] (Integrator.h line 17).

## LimitedWrappingProce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#LimitedWrappingProce55Viewer2d]] (LimitedWrappingProce55Viewer2d.h line 20).

## Line (in Physics)
Defined in [[Canvases/Physics#Line]] (Trigger.h line 224).

## LookAtPerspective (in 3D)
Defined in [[Canvases/3D#LookAtPerspective]] (LookAtPerspective.h line 38).

## Numbers (in Data and Color)
Defined in [[Canvases/Data and Color#Numbers]] (Numbers.h line 442).

## Polygons (in 3D)
Defined in [[Canvases/3D#Polygons]] (Polygon.h line 544).

## Postprocessor (in Core and Platform)
Defined in [[Canvases/Core and Platform#Postprocessor]] (Postprocessing.h line 28).

## Proce55Controller (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55Controller]] (Proce55Controller.h line 21).

## Spring (in Physics)
Defined in [[Canvases/Physics#Spring]] (Spring.h line 24).

## t (in Data and Color)
Defined in [[Canvases/Data and Color#t]] (LinkedList.h line 313).

## ts (in Data and Color)
Defined in [[Canvases/Data and Color#ts]] (LinkedList.h line 309).

## VBOStaticV (in OpenGL)
Defined in [[Canvases/OpenGL#VBOStaticV]] (VBO_V.h line 25).

## VBOStaticVC (in OpenGL)
Defined in [[Canvases/OpenGL#VBOStaticVC]] (VBO_VC.h line 27).
