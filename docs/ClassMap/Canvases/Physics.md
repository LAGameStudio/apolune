---
title: Physics
color: '#45c4b0'
tags: [class-map, canvas]
---

**Physics**: 135 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Physics|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## ApplyForce
`class ApplyForce : TouchableBox2dWorld`  
Box2DTest.h line 70 · Framework / Physics
- References `b2Body`

## ApplyForceTest
`class ApplyForceTest : PhysicsToy`  
Box2DTest.h line 441 · Framework / Physics
- Contains `ApplyForce`
- Uses `Cartesian`, `GLImage`

## Box2DTest
`class Box2DTest : PhysicsToy`  
Box2DTest.h line 543 · Framework / Physics
- Contains `Pyramid`

## Chain
`class Chain : TouchableBox2dWorld`  
Box2DTest.h line 226 · Framework / Physics
- References `b2Body`

## ChainTest
`class ChainTest : PhysicsToy`  
Box2DTest.h line 331 · Framework / Physics
- Contains `Chain`
- Uses `Cartesian`, `GLImage`

## Pyramid
`class Pyramid : TouchableBox2dWorld`  
Box2DTest.h line 22 · Framework / Physics

## Box2df
`class Box2df : ListItem`  
BoxCollision2d.h line 21 · Framework / Physics

## Box2di
`class Box2di : ListItem`  
BoxCollision2d.h line 60 · Framework / Physics

## BoxCollision2df
`class BoxCollision2df : LinkedList`  
BoxCollision2d.h line 37 · Framework / Physics
- Holds a list of `Box2df`

## BoxCollision2di
`class BoxCollision2di : LinkedList`  
BoxCollision2d.h line 76 · Framework / Physics
- Holds a list of `Box2di`

## FDP2d
`class FDP2d : ListItem`  
FDP2d.h line 155 · Framework / Physics
- Contains `FDPNodes`

## FDPNode
`class FDPNode : ListItem`  
FDP2d.h line 106 · Framework / Physics
- Contains `FDPVector2D`
- Uses `Crayon`

## FDPNodes
`class FDPNodes : LinkedList`  
FDP2d.h line 145 · Framework / Physics
- Holds a list of `FDPNode`

## FDPVector2D
`class FDPVector2D : ListItem`  
FDP2d.h line 29 · Framework / Physics

## FDPVector2Ds
`class FDPVector2Ds : LinkedList`  
FDP2d.h line 104 · Framework / Physics
- Holds a list of `FDPVector2D`

## b2BlockAllocator
`class b2BlockAllocator`  
b2BlockAllocator.h line 35 · Framework / Physics / Box2D

## b2Body
`class b2Body`  
b2Body.h line 123 · Framework / Physics / Box2D
- Contains `b2Sweep`, `b2Transform`
- References `b2ContactEdge`, `b2Fixture`, `b2JointEdge`, `b2World`
- Uses `b2Vec2`

## b2BodyDef
`struct b2BodyDef`  
b2Body.h line 48 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2BroadPhase
`class b2BroadPhase`  
b2BroadPhase.h line 37 · Framework / Physics / Box2D
- Contains `b2DynamicTree`
- References `b2Pair`

## b2Pair
`struct b2Pair`  
b2BroadPhase.h line 27 · Framework / Physics / Box2D

## b2CircleContact
`class b2CircleContact : b2Contact`  
b2CircleContact.h line 26 · Framework / Physics / Box2D

## b2CircleShape
`class b2CircleShape : b2Shape`  
b2CircleShape.h line 25 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2AABB
`struct b2AABB`  
b2Collision.h line 151 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2ClipVertex
`struct b2ClipVertex`  
b2Collision.h line 129 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2Manifold
`struct b2Manifold`  
b2Collision.h line 83 · Framework / Physics / Box2D
- Contains `b2ManifoldPoint`
- Uses `b2Vec2`

## b2ManifoldPoint
`struct b2ManifoldPoint`  
b2Collision.h line 59 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2RayCastInput
`struct b2RayCastInput`  
b2Collision.h line 136 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2RayCastOutput
`struct b2RayCastOutput`  
b2Collision.h line 144 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2WorldManifold
`struct b2WorldManifold`  
b2Collision.h line 100 · Framework / Physics / Box2D
- Uses `b2Vec2`

## Features
`struct Features`  
b2Collision.h line 39 · Framework / Physics / Box2D

## b2Contact
`class b2Contact`  
b2Contact.h line 69 · Framework / Physics / Box2D
- Contains `b2ContactEdge`, `b2ContactRegister`, `b2Manifold`
- References `b2Fixture`
- 3 derived classes

## b2ContactEdge
`struct b2ContactEdge`  
b2Contact.h line 52 · Framework / Physics / Box2D
- References `b2Body`, `b2Contact`

## b2ContactRegister
`struct b2ContactRegister`  
b2Contact.h line 40 · Framework / Physics / Box2D

## b2ContactManager
`class b2ContactManager`  
b2ContactManager.h line 30 · Framework / Physics / Box2D
- Contains `b2BroadPhase`
- References `b2BlockAllocator`, `b2Contact`, `b2ContactFilter`, `b2ContactListener`

## b2ContactConstraint
`struct b2ContactConstraint`  
b2ContactSolver.h line 42 · Framework / Physics / Box2D
- Contains `b2ContactConstraintPoint`, `b2Manifold`, `b2Mat22`
- References `b2Body`
- Uses `b2Vec2`

## b2ContactConstraintPoint
`struct b2ContactConstraintPoint`  
b2ContactSolver.h line 30 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2ContactSolver
`class b2ContactSolver`  
b2ContactSolver.h line 59 · Framework / Physics / Box2D
- References `b2ContactConstraint`, `b2StackAllocator`

## b2DistanceInput
`struct b2DistanceInput`  
b2Distance.h line 68 · Framework / Physics / Box2D
- Contains `b2DistanceProxy`, `b2Transform`

## b2DistanceOutput
`struct b2DistanceOutput`  
b2Distance.h line 78 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2DistanceProxy
`struct b2DistanceProxy`  
b2Distance.h line 30 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2SimplexCache
`struct b2SimplexCache`  
b2Distance.h line 57 · Framework / Physics / Box2D

## b2DistanceJoint
`class b2DistanceJoint : b2Joint`  
b2DistanceJoint.h line 66 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2DistanceJointDef
`struct b2DistanceJointDef : b2JointDef`  
b2DistanceJoint.h line 30 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2DynamicTree
`class b2DynamicTree`  
b2DynamicTree.h line 59 · Framework / Physics / Box2D
- References `b2DynamicTreeNode`

## b2DynamicTreeNode
`struct b2DynamicTreeNode`  
b2DynamicTree.h line 29 · Framework / Physics / Box2D
- Contains `b2AABB`

## b2Filter
`struct b2Filter`  
b2Fixture.h line 31 · Framework / Physics / Box2D

## b2Fixture
`class b2Fixture`  
b2Fixture.h line 96 · Framework / Physics / Box2D
- Contains `b2AABB`, `b2Filter`
- References `b2Body`, `b2Shape`

## b2FixtureDef
`struct b2FixtureDef`  
b2Fixture.h line 48 · Framework / Physics / Box2D
- Contains `b2Filter`
- References `b2Shape`

## b2FrictionJoint
`class b2FrictionJoint : b2Joint`  
b2FrictionJoint.h line 55 · Framework / Physics / Box2D
- Contains `b2Mat22`
- Uses `b2Vec2`

## b2FrictionJointDef
`struct b2FrictionJointDef : b2JointDef`  
b2FrictionJoint.h line 25 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2GearJoint
`class b2GearJoint : b2Joint`  
b2GearJoint.h line 60 · Framework / Physics / Box2D
- Contains `b2Jacobian`
- References `b2Body`, `b2PrismaticJoint`, `b2RevoluteJoint`
- Uses `b2Vec2`

## b2GearJointDef
`struct b2GearJointDef : b2JointDef`  
b2GearJoint.h line 30 · Framework / Physics / Box2D
- References `b2Joint`

## b2Island
`class b2Island`  
b2Island.h line 47 · Framework / Physics / Box2D
- References `b2Body`, `b2Contact`, `b2ContactListener`, `b2Joint`, `b2Position`, `b2StackAllocator`, `b2Velocity`

## b2Position
`struct b2Position`  
b2Island.h line 33 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2Velocity
`struct b2Velocity`  
b2Island.h line 40 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2Jacobian
`struct b2Jacobian`  
b2Joint.h line 51 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2Joint
`class b2Joint`  
b2Joint.h line 106 · Framework / Physics / Box2D
- Contains `b2JointEdge`
- References `b2Body`
- Uses `b2Vec2`
- 9 derived classes

## b2JointDef
`struct b2JointDef`  
b2Joint.h line 77 · Framework / Physics / Box2D
- References `b2Body`
- 9 derived classes

## b2JointEdge
`struct b2JointEdge`  
b2Joint.h line 68 · Framework / Physics / Box2D
- References `b2Body`, `b2Joint`

## b2LineJoint
`class b2LineJoint : b2Joint`  
b2LineJoint.h line 82 · Framework / Physics / Box2D
- Contains `b2Mat22`
- Uses `b2Vec2`

## b2LineJointDef
`struct b2LineJointDef : b2JointDef`  
b2LineJoint.h line 30 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2Mat22
`struct b2Mat22`  
b2Math.h line 196 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2Mat33
`struct b2Mat33`  
b2Math.h line 296 · Framework / Physics / Box2D
- Contains `b2Vec3`

## b2Sweep
`struct b2Sweep`  
b2Math.h line 365 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2Transform
`struct b2Transform`  
b2Math.h line 329 · Framework / Physics / Box2D
- Contains `b2Mat22`
- Uses `b2Vec2`

## b2Vec2
`struct b2Vec2`  
b2Math.h line 72 · Framework / Physics / Box2D

## b2Vec3
`struct b2Vec3`  
b2Math.h line 157 · Framework / Physics / Box2D

## b2MouseJoint
`class b2MouseJoint : b2Joint`  
b2MouseJoint.h line 60 · Framework / Physics / Box2D
- Contains `b2Mat22`
- Uses `b2Vec2`

## b2MouseJointDef
`struct b2MouseJointDef : b2JointDef`  
b2MouseJoint.h line 26 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2PolygonAndCircleContact
`class b2PolygonAndCircleContact : b2Contact`  
b2PolygonAndCircleContact.h line 26 · Framework / Physics / Box2D

## b2PolygonContact
`class b2PolygonContact : b2Contact`  
b2PolygonContact.h line 26 · Framework / Physics / Box2D

## b2PolygonShape
`class b2PolygonShape : b2Shape`  
b2PolygonShape.h line 26 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2PrismaticJoint
`class b2PrismaticJoint : b2Joint`  
b2PrismaticJoint.h line 87 · Framework / Physics / Box2D
- Contains `b2Mat33`, `b2Vec3`
- Uses `b2Vec2`

## b2PrismaticJointDef
`struct b2PrismaticJointDef : b2JointDef`  
b2PrismaticJoint.h line 31 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2PulleyJoint
`class b2PulleyJoint : b2Joint`  
b2PulleyJoint.h line 86 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2PulleyJointDef
`struct b2PulleyJointDef : b2JointDef`  
b2PulleyJoint.h line 29 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2RevoluteJoint
`class b2RevoluteJoint : b2Joint`  
b2RevoluteJoint.h line 90 · Framework / Physics / Box2D
- Contains `b2Mat33`, `b2Vec3`
- Uses `b2Vec2`

## b2RevoluteJointDef
`struct b2RevoluteJointDef : b2JointDef`  
b2RevoluteJoint.h line 35 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2Version
`struct b2Version`  
b2Settings.h line 130 · Framework / Physics / Box2D

## b2MassData
`struct b2MassData`  
b2Shape.h line 27 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2Shape
`class b2Shape`  
b2Shape.h line 42 · Framework / Physics / Box2D
- 2 derived classes

## b2StackAllocator
`class b2StackAllocator`  
b2StackAllocator.h line 37 · Framework / Physics / Box2D
- Contains `b2StackEntry`

## b2StackEntry
`struct b2StackEntry`  
b2StackAllocator.h line 27 · Framework / Physics / Box2D

## b2TOIInput
`struct b2TOIInput`  
b2TimeOfImpact.h line 27 · Framework / Physics / Box2D
- Contains `b2DistanceProxy`, `b2Sweep`

## b2TOIOutput
`struct b2TOIOutput`  
b2TimeOfImpact.h line 37 · Framework / Physics / Box2D

## b2TimeStep
`struct b2TimeStep`  
b2TimeStep.h line 25 · Framework / Physics / Box2D

## b2TOISolver
`class b2TOISolver`  
b2TOISolver.h line 31 · Framework / Physics / Box2D
- References `b2Body`, `b2StackAllocator`

## b2WeldJoint
`class b2WeldJoint : b2Joint`  
b2WeldJoint.h line 53 · Framework / Physics / Box2D
- Contains `b2Mat33`, `b2Vec3`
- Uses `b2Vec2`

## b2WeldJointDef
`struct b2WeldJointDef : b2JointDef`  
b2WeldJoint.h line 27 · Framework / Physics / Box2D
- Uses `b2Vec2`

## b2World
`class b2World`  
b2World.h line 39 · Framework / Physics / Box2D
- Contains `b2BlockAllocator`, `b2ContactManager`, `b2StackAllocator`
- References `b2Body`, `b2DebugDraw`, `b2DestructionListener`, `b2Joint`
- Uses `b2Vec2`

## b2Color
`struct b2Color`  
b2WorldCallbacks.h line 156 · Framework / Physics / Box2D

## b2ContactFilter
`class b2ContactFilter`  
b2WorldCallbacks.h line 53 · Framework / Physics / Box2D

## b2ContactImpulse
`struct b2ContactImpulse`  
b2WorldCallbacks.h line 66 · Framework / Physics / Box2D

## b2ContactListener
`class b2ContactListener`  
b2WorldCallbacks.h line 81 · Framework / Physics / Box2D
- 1 derived class

## b2DebugDraw
`class b2DebugDraw`  
b2WorldCallbacks.h line 168 · Framework / Physics / Box2D

## b2DestructionListener
`class b2DestructionListener`  
b2WorldCallbacks.h line 37 · Framework / Physics / Box2D
- 1 derived class

## b2QueryCallback
`class b2QueryCallback`  
b2WorldCallbacks.h line 123 · Framework / Physics / Box2D
- 1 derived class

## b2RayCastCallback
`class b2RayCastCallback`  
b2WorldCallbacks.h line 135 · Framework / Physics / Box2D

## b2BodiesGroup
`class b2BodiesGroup : ListItem`  
Box2D.h line 297 · Framework / Physics / Box2D
- Contains [[Canvases/Data and Color#ZIndexed]]
- 8 derived classes

## b2BodiesGroups
`class b2BodiesGroups : LinkedList`  
Box2D.h line 349 · Framework / Physics / Box2D
- Holds a list of `b2BodiesGroup`

## b2BodyHandle
`class b2BodyHandle : ListItem`  
Box2D.h line 250 · Framework / Physics / Box2D
- References `b2Body`, `b2Fixture`

## b2BodyList
`class b2BodyList : LinkedList`  
Box2D.h line 280 · Framework / Physics / Box2D
- Holds a list of `b2BodyHandle`

## b2Cantilever
`class b2Cantilever : b2BodiesGroup`  
Box2D.h line 345 · Framework / Physics / Box2D

## b2Chain
`class b2Chain : b2BodiesGroup`  
Box2D.h line 308 · Framework / Physics / Box2D
- References `b2Body`

## b2GearSet
`class b2GearSet : b2BodiesGroup`  
Box2D.h line 322 · Framework / Physics / Box2D

## b2Lever
`class b2Lever : b2BodiesGroup`  
Box2D.h line 315 · Framework / Physics / Box2D
- References `b2Body`, `b2Joint`

## b2Lines
`class b2Lines : b2BodiesGroup`  
Box2D.h line 341 · Framework / Physics / Box2D

## b2Pile
`class b2Pile : b2BodiesGroup`  
Box2D.h line 330 · Framework / Physics / Box2D

## b2Pulleys
`class b2Pulleys : b2BodiesGroup`  
Box2D.h line 326 · Framework / Physics / Box2D

## b2Tightrope
`class b2Tightrope : b2BodiesGroup`  
Box2D.h line 334 · Framework / Physics / Box2D
- References `b2Body`

## Box2dExtents
`class Box2dExtents`  
Box2D.h line 76 · Framework / Physics / Box2D
- References [[Canvases/Core and Platform#GLWindow]]
- Uses `Cartesiand`, `b2Vec2`

## ContactPoint
`struct ContactPoint`  
Box2D.h line 204 · Framework / Physics / Box2D
- References `b2Fixture`
- Uses `b2Vec2`

## DestructionListener
`class DestructionListener : b2DestructionListener`  
Box2D.h line 237 · Framework / Physics / Box2D
- References `TouchableBox2dWorld`

## PhysicsToy
`class PhysicsToy : GLWindow`  
Box2D.h line 941 · Framework / Physics / Box2D
- References `TouchableBox2dWorld`
- Uses `Cartesiand`, `Crayon`, `GLImage`
- 3 derived classes

## QueryCallback
`class QueryCallback : b2QueryCallback`  
Box2D.h line 213 · Framework / Physics / Box2D
- References `b2Fixture`
- Uses `b2Vec2`

## TouchableBox2dWorld
`class TouchableBox2dWorld : b2ContactListener`  
Box2D.h line 356 · Framework / Physics / Box2D
- Contains `b2AABB`, `b2BodiesGroups`, `b2BodyList`, `Box2dExtents`, `DestructionListener`, [[Canvases/Data and Color#ZIndexed]]
- References `b2Body`, `b2MouseJoint`, `b2World`
- Uses `Cartesiand`, `b2Vec2`
- 4 derived classes

## CollisionTests
`class CollisionTests : GLWindow`  
CollisionTests.h line 20 · Framework / Physics / Collision
- Contains `Box`, `BoxCollisionResults`, `Circle`, `CoplanarLinesResults`, `Line`, `Lines`, [[Canvases/3D#Vertices]]
- Uses `Vertexd`

## Box
`class Box : ListItem`  
Trigger.h line 557 · Framework / Physics / Collision
- Contains `Lines`
- References `Line`
- Uses `Vertexd`

## BoxCollisionResults
`struct BoxCollisionResults`  
Trigger.h line 537 · Framework / Physics / Collision
- Contains `CoplanarLinesResults`
- References `Line`

## Boxes
`class Boxes : LinkedList`  
Trigger.h line 793 · Framework / Physics / Collision
- Holds a list of `Box`
- Uses `Vertexd`

## Circle
`class Circle : ListItem`  
Trigger.h line 28 · Framework / Physics / Collision
- Contains `Lines`

## CircleHandle
`class CircleHandle : ListItem`  
Trigger.h line 186 · Framework / Physics / Collision
- References `Circle`

## CircleHandles
`class CircleHandles : LinkedList`  
Trigger.h line 186 · Framework / Physics / Collision
- Holds a list of `CircleHandle`

## Circles
`class Circles : LinkedList`  
Trigger.h line 186 · Framework / Physics / Collision
- Holds a list of `Circle`

## CoplanarLinesResult
`class CoplanarLinesResult : ListItem`  
Trigger.h line 476 · Framework / Physics / Collision
- Contains `Line`

## CoplanarLinesResults
`class CoplanarLinesResults : LinkedList`  
Trigger.h line 493 · Framework / Physics / Collision
- Holds a list of `CoplanarLinesResult`
- References `Line`

## Line
`class Line : ListItem`  
Trigger.h line 224 · Framework / Physics / Collision
- Contains [[Canvases/2D#Slope]]
- Uses `Vertexd`

## Lines
`class Lines : LinkedList`  
Trigger.h line 674 · Framework / Physics / Collision
- Holds a list of `Line`
- Contains `Box`
- Uses `Vertexd`

## Attraction
`class Attraction : Force`  
Attraction.h line 20 · Framework / Physics / Traer
- References [[Canvases/Lighting and Particles#Particle]]

## EulerIntegrator
`class EulerIntegrator : Integrator`  
EulerIntegrator.h line 26 · Framework / Physics / Traer
- References [[Canvases/Lighting and Particles#ParticleSystem]]

## Force
`class Force : ListItem`  
Force.h line 21 · Framework / Physics / Traer
- 2 derived classes

## Forces
`class Forces : LinkedList`  
Force.h line 33 · Framework / Physics / Traer
- Holds a list of `Force`

## ModifiedEulerIntegrator
`class ModifiedEulerIntegrator : Integrator`  
ModifiedEulerIntegrator.h line 26 · Framework / Physics / Traer
- References [[Canvases/Lighting and Particles#ParticleSystem]]

## RungeKuttaIntegrator
`class RungeKuttaIntegrator : Integrator`  
RungeKuttaIntegrator.h line 24 · Framework / Physics / Traer
- Contains [[Canvases/3D#Vertices]]
- References [[Canvases/Lighting and Particles#ParticleSystem]]

## Spring
`class Spring : Force`  
Spring.h line 24 · Framework / Physics / Traer
- References [[Canvases/Lighting and Particles#Particle]]

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## Integrator (in Not In Project)
Defined in [[Canvases/Not In Project#Integrator]] (Integrator.h line 17).

## Particle (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#Particle]] (Particle.h line 34).

## ParticleSystem (in Lighting and Particles)
Defined in [[Canvases/Lighting and Particles#ParticleSystem]] (Particles.h line 41).

## Slope (in 2D)
Defined in [[Canvases/2D#Slope]] (MilazzoVisibility.h line 30).

## Vertices (in 3D)
Defined in [[Canvases/3D#Vertices]] (Vertex.h line 943).

## ZIndexed (in Data and Color)
Defined in [[Canvases/Data and Color#ZIndexed]] (ZIndexed.h line 22).
