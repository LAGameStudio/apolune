---
title: Physics diagrams
tags: [class-map, mermaid]
---

# Physics: class diagrams

Mermaid class diagrams for the Physics subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Physics|Open the canvas]] · [[Home|Subsystem map]]

## Physics
15 classes from Box2DTest.h, BoxCollision2d.h, FDP2d.h.

```mermaid
classDiagram
  direction LR
  namespace file_Box2DTest_h {
    class ApplyForce
    class ApplyForceTest
    class Box2DTest
    class Chain
    class ChainTest
    class Pyramid
  }
  namespace file_BoxCollision2d_h {
    class Box2df
    class Box2di
    class BoxCollision2df
    class BoxCollision2di
  }
  namespace file_FDP2d_h {
    class FDP2d
    class FDPNode
    class FDPNodes
    class FDPVector2D
    class FDPVector2Ds
  }
  class PhysicsToy
  style PhysicsToy fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TouchableBox2dWorld
  style TouchableBox2dWorld fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2Body
  style b2Body fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Box2df
  <<ListItem>> Box2di
  <<LinkedList>> BoxCollision2df
  <<LinkedList>> BoxCollision2di
  <<ListItem>> FDP2d
  <<ListItem>> FDPNode
  <<LinkedList>> FDPNodes
  <<ListItem>> FDPVector2D
  <<LinkedList>> FDPVector2Ds
  ApplyForce o-- b2Body
  ApplyForceTest *-- ApplyForce
  Box2DTest *-- Pyramid
  BoxCollision2df "1" *-- "many" Box2df : list
  BoxCollision2di "1" *-- "many" Box2di : list
  Chain o-- b2Body
  ChainTest *-- Chain
  FDP2d *-- FDPNodes
  FDPNode *-- FDPVector2D
  FDPNodes "1" *-- "many" FDPNode : list
  FDPVector2Ds "1" *-- "many" FDPVector2D : list
  PhysicsToy <|-- ApplyForceTest
  PhysicsToy <|-- Box2DTest
  PhysicsToy <|-- ChainTest
  TouchableBox2dWorld <|-- ApplyForce
  TouchableBox2dWorld <|-- Chain
  TouchableBox2dWorld <|-- Pyramid
```

## Physics / Box2D (part 1 of 2)
70 classes from b2BlockAllocator.h, b2Body.h, b2BroadPhase.h, b2CircleContact.h, b2CircleShape.h, b2Collision.h, b2Contact.h, b2ContactManager.h, b2ContactSolver.h, b2Distance.h, b2DistanceJoint.h, b2DynamicTree.h, b2Fixture.h, b2FrictionJoint.h, b2GearJoint.h, b2Island.h, b2Joint.h, b2LineJoint.h, b2Math.h, b2MouseJoint.h, b2PolygonAndCircleContact.h, b2PolygonContact.h, b2PolygonShape.h, b2PrismaticJoint.h, b2PulleyJoint.h, b2RevoluteJoint.h, b2Settings.h, b2Shape.h, b2StackAllocator.h, b2TimeOfImpact.h.

```mermaid
classDiagram
  direction LR
  class b2BlockAllocator
  namespace file_b2Body_h {
    class b2Body
    class b2BodyDef
  }
  namespace file_b2BroadPhase_h {
    class b2BroadPhase
    class b2Pair
  }
  class b2CircleContact
  class b2CircleShape
  namespace file_b2Collision_h {
    class Features
    class b2AABB
    class b2ClipVertex
    class b2Manifold
    class b2ManifoldPoint
    class b2RayCastInput
    class b2RayCastOutput
    class b2WorldManifold
  }
  namespace file_b2Contact_h {
    class b2Contact
    class b2ContactEdge
    class b2ContactRegister
  }
  class b2ContactManager
  namespace file_b2ContactSolver_h {
    class b2ContactConstraint
    class b2ContactConstraintPoint
    class b2ContactSolver
  }
  namespace file_b2Distance_h {
    class b2DistanceInput
    class b2DistanceOutput
    class b2DistanceProxy
    class b2SimplexCache
  }
  namespace file_b2DistanceJoint_h {
    class b2DistanceJoint
    class b2DistanceJointDef
  }
  namespace file_b2DynamicTree_h {
    class b2DynamicTree
    class b2DynamicTreeNode
  }
  namespace file_b2Fixture_h {
    class b2Filter
    class b2Fixture
    class b2FixtureDef
  }
  namespace file_b2FrictionJoint_h {
    class b2FrictionJoint
    class b2FrictionJointDef
  }
  namespace file_b2GearJoint_h {
    class b2GearJoint
    class b2GearJointDef
  }
  namespace file_b2Island_h {
    class b2Island
    class b2Position
    class b2Velocity
  }
  namespace file_b2Joint_h {
    class b2Jacobian
    class b2Joint
    class b2JointDef
    class b2JointEdge
  }
  namespace file_b2LineJoint_h {
    class b2LineJoint
    class b2LineJointDef
  }
  namespace file_b2Math_h {
    class b2Mat22
    class b2Mat33
    class b2Sweep
    class b2Transform
    class b2Vec2
    class b2Vec3
  }
  namespace file_b2MouseJoint_h {
    class b2MouseJoint
    class b2MouseJointDef
  }
  class b2PolygonAndCircleContact
  class b2PolygonContact
  class b2PolygonShape
  namespace file_b2PrismaticJoint_h {
    class b2PrismaticJoint
    class b2PrismaticJointDef
  }
  namespace file_b2PulleyJoint_h {
    class b2PulleyJoint
    class b2PulleyJointDef
  }
  namespace file_b2RevoluteJoint_h {
    class b2RevoluteJoint
    class b2RevoluteJointDef
  }
  class b2Version
  namespace file_b2Shape_h {
    class b2MassData
    class b2Shape
  }
  namespace file_b2StackAllocator_h {
    class b2StackAllocator
    class b2StackEntry
  }
  namespace file_b2TimeOfImpact_h {
    class b2TOIInput
    class b2TOIOutput
  }
  class b2ContactFilter
  style b2ContactFilter fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2ContactListener
  style b2ContactListener fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2World
  style b2World fill:#e6e6e6,stroke:#9a9a9a,color:#555
  b2Body *-- b2Sweep
  b2Body *-- b2Transform
  b2Body o-- b2ContactEdge
  b2Body o-- b2Fixture
  b2Body o-- b2JointEdge
  b2Body o-- b2World
  b2BroadPhase *-- b2DynamicTree
  b2BroadPhase o-- b2Pair
  b2Contact *-- b2ContactEdge
  b2Contact *-- b2ContactRegister
  b2Contact *-- b2Manifold
  b2Contact <|-- b2CircleContact
  b2Contact <|-- b2PolygonAndCircleContact
  b2Contact <|-- b2PolygonContact
  b2Contact o-- b2Fixture
  b2ContactConstraint *-- b2ContactConstraintPoint
  b2ContactConstraint *-- b2Manifold
  b2ContactConstraint *-- b2Mat22
  b2ContactConstraint o-- b2Body
  b2ContactEdge o-- b2Body
  b2ContactEdge o-- b2Contact
  b2ContactManager *-- b2BroadPhase
  b2ContactManager o-- b2BlockAllocator
  b2ContactManager o-- b2Contact
  b2ContactManager o-- b2ContactFilter
  b2ContactManager o-- b2ContactListener
  b2ContactSolver o-- b2ContactConstraint
  b2ContactSolver o-- b2StackAllocator
  b2DistanceInput *-- b2DistanceProxy
  b2DistanceInput *-- b2Transform
  b2DynamicTree o-- b2DynamicTreeNode
  b2DynamicTreeNode *-- b2AABB
  b2Fixture *-- b2AABB
  b2Fixture *-- b2Filter
  b2Fixture o-- b2Body
  b2Fixture o-- b2Shape
  b2FixtureDef *-- b2Filter
  b2FixtureDef o-- b2Shape
  b2FrictionJoint *-- b2Mat22
  b2GearJoint *-- b2Jacobian
  b2GearJoint o-- b2Body
  b2GearJoint o-- b2PrismaticJoint
  b2GearJoint o-- b2RevoluteJoint
  b2GearJointDef o-- b2Joint
  b2Island o-- b2Body
  b2Island o-- b2Contact
  b2Island o-- b2ContactListener
  b2Island o-- b2Joint
  b2Island o-- b2Position
  b2Island o-- b2StackAllocator
  b2Island o-- b2Velocity
  b2Joint *-- b2JointEdge
  b2Joint <|-- b2DistanceJoint
  b2Joint <|-- b2FrictionJoint
  b2Joint <|-- b2GearJoint
  b2Joint <|-- b2LineJoint
  b2Joint <|-- b2MouseJoint
  b2Joint <|-- b2PrismaticJoint
  b2Joint <|-- b2PulleyJoint
  b2Joint <|-- b2RevoluteJoint
  b2Joint o-- b2Body
  b2JointDef <|-- b2DistanceJointDef
  b2JointDef <|-- b2FrictionJointDef
  b2JointDef <|-- b2GearJointDef
  b2JointDef <|-- b2LineJointDef
  b2JointDef <|-- b2MouseJointDef
  b2JointDef <|-- b2PrismaticJointDef
  b2JointDef <|-- b2PulleyJointDef
  b2JointDef <|-- b2RevoluteJointDef
  b2JointDef o-- b2Body
  b2JointEdge o-- b2Body
  b2JointEdge o-- b2Joint
  b2LineJoint *-- b2Mat22
  b2Manifold *-- b2ManifoldPoint
  b2Mat33 *-- b2Vec3
  b2MouseJoint *-- b2Mat22
  b2PrismaticJoint *-- b2Mat33
  b2PrismaticJoint *-- b2Vec3
  b2RevoluteJoint *-- b2Mat33
  b2RevoluteJoint *-- b2Vec3
  b2Shape <|-- b2CircleShape
  b2Shape <|-- b2PolygonShape
  b2StackAllocator *-- b2StackEntry
  b2TOIInput *-- b2DistanceProxy
  b2TOIInput *-- b2Sweep
  b2Transform *-- b2Mat22
```

## Physics / Box2D (part 2 of 2)
31 classes from Box2D.h, b2TOISolver.h, b2TimeStep.h, b2WeldJoint.h, b2World.h, b2WorldCallbacks.h.

```mermaid
classDiagram
  direction LR
  namespace file_Box2D_h {
    class Box2dExtents
    class ContactPoint
    class DestructionListener
    class PhysicsToy
    class QueryCallback
    class TouchableBox2dWorld
    class b2BodiesGroup
    class b2BodiesGroups
    class b2BodyHandle
    class b2BodyList
    class b2Cantilever
    class b2Chain
    class b2GearSet
    class b2Lever
    class b2Lines
    class b2Pile
    class b2Pulleys
    class b2Tightrope
  }
  class b2TOISolver
  class b2TimeStep
  namespace file_b2WeldJoint_h {
    class b2WeldJoint
    class b2WeldJointDef
  }
  class b2World
  namespace file_b2WorldCallbacks_h {
    class b2Color
    class b2ContactFilter
    class b2ContactImpulse
    class b2ContactListener
    class b2DebugDraw
    class b2DestructionListener
    class b2QueryCallback
    class b2RayCastCallback
  }
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ZIndexed
  style ZIndexed fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2AABB
  style b2AABB fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2BlockAllocator
  style b2BlockAllocator fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2Body
  style b2Body fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2ContactManager
  style b2ContactManager fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2Fixture
  style b2Fixture fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2Joint
  style b2Joint fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2JointDef
  style b2JointDef fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2Mat33
  style b2Mat33 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2MouseJoint
  style b2MouseJoint fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2StackAllocator
  style b2StackAllocator fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class b2Vec3
  style b2Vec3 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> b2BodiesGroup
  <<LinkedList>> b2BodiesGroups
  <<Handle>> b2BodyHandle
  <<LinkedList>> b2BodyList
  <<ListItem>> b2Cantilever
  <<ListItem>> b2Chain
  <<ListItem>> b2GearSet
  <<ListItem>> b2Lever
  <<ListItem>> b2Lines
  <<ListItem>> b2Pile
  <<ListItem>> b2Pulleys
  <<ListItem>> b2Tightrope
  Box2dExtents o-- GLWindow
  ContactPoint o-- b2Fixture
  DestructionListener o-- TouchableBox2dWorld
  GLWindow <|-- PhysicsToy
  PhysicsToy o-- TouchableBox2dWorld
  QueryCallback o-- b2Fixture
  TouchableBox2dWorld *-- Box2dExtents
  TouchableBox2dWorld *-- DestructionListener
  TouchableBox2dWorld *-- ZIndexed
  TouchableBox2dWorld *-- b2AABB
  TouchableBox2dWorld *-- b2BodiesGroups
  TouchableBox2dWorld *-- b2BodyList
  TouchableBox2dWorld o-- b2Body
  TouchableBox2dWorld o-- b2MouseJoint
  TouchableBox2dWorld o-- b2World
  b2BodiesGroup *-- ZIndexed
  b2BodiesGroup <|-- b2Cantilever
  b2BodiesGroup <|-- b2Chain
  b2BodiesGroup <|-- b2GearSet
  b2BodiesGroup <|-- b2Lever
  b2BodiesGroup <|-- b2Lines
  b2BodiesGroup <|-- b2Pile
  b2BodiesGroup <|-- b2Pulleys
  b2BodiesGroup <|-- b2Tightrope
  b2BodiesGroups "1" *-- "many" b2BodiesGroup : list
  b2BodyHandle o-- b2Body
  b2BodyHandle o-- b2Fixture
  b2BodyList "1" *-- "many" b2BodyHandle : list
  b2Chain o-- b2Body
  b2ContactListener <|-- TouchableBox2dWorld
  b2DestructionListener <|-- DestructionListener
  b2Joint <|-- b2WeldJoint
  b2JointDef <|-- b2WeldJointDef
  b2Lever o-- b2Body
  b2Lever o-- b2Joint
  b2QueryCallback <|-- QueryCallback
  b2TOISolver o-- b2Body
  b2TOISolver o-- b2StackAllocator
  b2Tightrope o-- b2Body
  b2WeldJoint *-- b2Mat33
  b2WeldJoint *-- b2Vec3
  b2World *-- b2BlockAllocator
  b2World *-- b2ContactManager
  b2World *-- b2StackAllocator
  b2World o-- b2Body
  b2World o-- b2DebugDraw
  b2World o-- b2DestructionListener
  b2World o-- b2Joint
```

## Physics / Collision
12 classes from CollisionTests.h, Trigger.h.

```mermaid
classDiagram
  direction LR
  class CollisionTests
  namespace file_Trigger_h {
    class Box
    class BoxCollisionResults
    class Boxes
    class Circle
    class CircleHandle
    class CircleHandles
    class Circles
    class CoplanarLinesResult
    class CoplanarLinesResults
    class Line
    class Lines
  }
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Slope
  style Slope fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Vertices
  style Vertices fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Box
  <<LinkedList>> Boxes
  <<ListItem>> Circle
  <<Handle>> CircleHandle
  <<LinkedList>> CircleHandles
  <<LinkedList>> Circles
  <<ListItem>> CoplanarLinesResult
  <<LinkedList>> CoplanarLinesResults
  <<ListItem>> Line
  <<LinkedList>> Lines
  Box *-- Lines
  Box o-- Line
  BoxCollisionResults *-- CoplanarLinesResults
  BoxCollisionResults o-- Line
  Boxes "1" *-- "many" Box : list
  Circle *-- Lines
  CircleHandle o-- Circle
  CircleHandles "1" *-- "many" CircleHandle : list
  Circles "1" *-- "many" Circle : list
  CollisionTests *-- Box
  CollisionTests *-- BoxCollisionResults
  CollisionTests *-- Circle
  CollisionTests *-- CoplanarLinesResults
  CollisionTests *-- Line
  CollisionTests *-- Lines
  CollisionTests *-- Vertices
  CoplanarLinesResult *-- Line
  CoplanarLinesResults "1" *-- "many" CoplanarLinesResult : list
  CoplanarLinesResults o-- Line
  GLWindow <|-- CollisionTests
  Line *-- Slope
  Lines "1" *-- "many" Line : list
  Lines *-- Box
```

## Physics / Traer
7 classes from Attraction.h, EulerIntegrator.h, Force.h, ModifiedEulerIntegrator.h, RungeKuttaIntegrator.h, Spring.h.

```mermaid
classDiagram
  direction LR
  class Attraction
  class EulerIntegrator
  namespace file_Force_h {
    class Force
    class Forces
  }
  class ModifiedEulerIntegrator
  class RungeKuttaIntegrator
  class Spring
  class Integrator
  style Integrator fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Particle
  style Particle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ParticleSystem
  style ParticleSystem fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Vertices
  style Vertices fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Attraction
  <<ListItem>> Force
  <<LinkedList>> Forces
  <<ListItem>> Spring
  Attraction o-- Particle
  EulerIntegrator o-- ParticleSystem
  Force <|-- Attraction
  Force <|-- Spring
  Forces "1" *-- "many" Force : list
  Integrator <|-- EulerIntegrator
  Integrator <|-- ModifiedEulerIntegrator
  Integrator <|-- RungeKuttaIntegrator
  ModifiedEulerIntegrator o-- ParticleSystem
  RungeKuttaIntegrator *-- Vertices
  RungeKuttaIntegrator o-- ParticleSystem
  Spring o-- Particle
```
