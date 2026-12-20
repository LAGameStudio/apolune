---
title: Shaders diagrams
tags: [class-map, mermaid]
---

# Shaders: class diagrams

Mermaid class diagrams for the Shaders subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Shaders|Open the canvas]] · [[Home|Subsystem map]]

## Shaders (part 1 of 6)
70 classes from ASCIIShader.h, BendShader.h, BlendShader.h, BloomShader.h, ClodShader.h, ColorShader.h, ConvolverShader.h, CrosshatchShader.h, DeformerShader.h.

```mermaid
classDiagram
  direction LR
  namespace file_ASCIIShader_h {
    class ASCIIProfile
    class ASCIIProfileHandle
    class ASCIIProfileHandles
    class ASCIIProfiles
    class ASCIIShader
    class P2xProfile
    class P2xProfileHandle
    class P2xProfileHandles
    class P2xProfiles
    class P2xShader
  }
  namespace file_BendShader_h {
    class BendBRShader
    class BendBShader
    class BendGBShader
    class BendGShader
    class BendRGShader
    class BendRShader
    class BendShader
  }
  namespace file_BlendShader_h {
    class AlphaAvgShader
    class AlphaAvgThresholdShader
    class Blend2WayShader
    class Blend3AddShader
    class Blend3AvgShader
    class Blend3WayShader
    class Blend4WayShader
    class Blend5WayShader
    class Blend6WayShader
    class Blend7WayShader
    class Blend8WayShader
    class BlendAlpha0Shader
    class BlendAlphaInvShader
    class BlendAlphaMultShader
    class BlendAlphaShader
    class BlendMultiplyAlphaShader
    class BlendTransparentFactorShader
    class BlendTransparentShader
    class ColorAboveBShader
    class ColorAboveBelowShader
    class ColorAboveShader
    class ColorBelowABShader
    class ColorBelowBShader
    class ColorBelowShader
    class FBOBlendTransparentFactorBlackEtchShader
    class FBOBlendTransparentFactorShader
    class FBOBlendTransparentFactorWhiteClearShader
    class FBOBlendTransparentShader
  }
  class BloomShader
  class ClodShader
  class Color2dShader
  namespace file_ConvolverShader_h {
    class EdgeDetectShader
    class EmbossConvolveAShader
    class EmbossPreserveAShader
    class EmbossShader
    class GaussianBlurShader
    class LaplacianEdgeShader
    class NormalMap3dShader
    class NormalMapHeightShader
    class NormalMapShader
    class PrewittEdgeShader
    class SharpnessShader
    class SigmaH5GaussianShader
    class SigmaH7GaussianShader
    class SigmaH9GaussianShader
    class SigmaHGaussianShader
    class SigmaV5GaussianShader
    class SigmaV7GaussianShader
    class SigmaV9GaussianShader
    class SigmaVGaussianShader
    class SobelEdgeShader
  }
  class CrosshatchShader
  class DeformerShader
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> ASCIIProfile
  <<Handle>> ASCIIProfileHandle
  <<LinkedList>> ASCIIProfileHandles
  <<LinkedList>> ASCIIProfiles
  <<ListItem>> P2xProfile
  <<Handle>> P2xProfileHandle
  <<LinkedList>> P2xProfileHandles
  <<LinkedList>> P2xProfiles
  ASCIIProfileHandle o-- ASCIIProfile
  ASCIIProfileHandles "1" *-- "many" ASCIIProfileHandle : list
  ASCIIProfiles "1" *-- "many" ASCIIProfile : list
  GLSLShader <|-- ASCIIShader
  GLSLShader <|-- AlphaAvgShader
  GLSLShader <|-- AlphaAvgThresholdShader
  GLSLShader <|-- BendBRShader
  GLSLShader <|-- BendBShader
  GLSLShader <|-- BendGBShader
  GLSLShader <|-- BendGShader
  GLSLShader <|-- BendRGShader
  GLSLShader <|-- BendRShader
  GLSLShader <|-- BendShader
  GLSLShader <|-- Blend2WayShader
  GLSLShader <|-- Blend3AddShader
  GLSLShader <|-- Blend3AvgShader
  GLSLShader <|-- Blend3WayShader
  GLSLShader <|-- Blend4WayShader
  GLSLShader <|-- Blend5WayShader
  GLSLShader <|-- Blend6WayShader
  GLSLShader <|-- Blend7WayShader
  GLSLShader <|-- Blend8WayShader
  GLSLShader <|-- BlendAlpha0Shader
  GLSLShader <|-- BlendAlphaInvShader
  GLSLShader <|-- BlendAlphaMultShader
  GLSLShader <|-- BlendAlphaShader
  GLSLShader <|-- BlendMultiplyAlphaShader
  GLSLShader <|-- BlendTransparentFactorShader
  GLSLShader <|-- BlendTransparentShader
  GLSLShader <|-- BloomShader
  GLSLShader <|-- ClodShader
  GLSLShader <|-- Color2dShader
  GLSLShader <|-- ColorAboveBShader
  GLSLShader <|-- ColorAboveBelowShader
  GLSLShader <|-- ColorAboveShader
  GLSLShader <|-- ColorBelowABShader
  GLSLShader <|-- ColorBelowBShader
  GLSLShader <|-- ColorBelowShader
  GLSLShader <|-- CrosshatchShader
  GLSLShader <|-- DeformerShader
  GLSLShader <|-- EdgeDetectShader
  GLSLShader <|-- EmbossConvolveAShader
  GLSLShader <|-- EmbossPreserveAShader
  GLSLShader <|-- EmbossShader
  GLSLShader <|-- FBOBlendTransparentFactorBlackEtchShader
  GLSLShader <|-- FBOBlendTransparentFactorShader
  GLSLShader <|-- FBOBlendTransparentFactorWhiteClearShader
  GLSLShader <|-- FBOBlendTransparentShader
  GLSLShader <|-- GaussianBlurShader
  GLSLShader <|-- LaplacianEdgeShader
  GLSLShader <|-- NormalMap3dShader
  GLSLShader <|-- NormalMapHeightShader
  GLSLShader <|-- NormalMapShader
  GLSLShader <|-- P2xShader
  GLSLShader <|-- PrewittEdgeShader
  GLSLShader <|-- SharpnessShader
  GLSLShader <|-- SigmaH5GaussianShader
  GLSLShader <|-- SigmaH7GaussianShader
  GLSLShader <|-- SigmaH9GaussianShader
  GLSLShader <|-- SigmaHGaussianShader
  GLSLShader <|-- SigmaV5GaussianShader
  GLSLShader <|-- SigmaV7GaussianShader
  GLSLShader <|-- SigmaV9GaussianShader
  GLSLShader <|-- SigmaVGaussianShader
  GLSLShader <|-- SobelEdgeShader
  P2xProfileHandle o-- P2xProfile
  P2xProfileHandles "1" *-- "many" P2xProfileHandle : list
  P2xProfiles "1" *-- "many" P2xProfile : list
```

## Shaders (part 2 of 6)
64 classes from DreamBlurShader.h, FBMShader.h, FBMShaderTest.h, FlyingShader.h, Frosted2Shader.h, FrostedShader.h, GammaShader.h, GlasscaveShader.h, ImplodeShader.h, LayerCombiner.h, LayerCombinerProfile.h, LuxShader.h, MetaFractalShader.h, MonjoriShader.h, MotionShader.h, NautilusShader.h, Nebula4LightShader.h, NightvisionShader.h, OrangeShader.h, ParallaxShader.h, PatchworkShader.h, PatchworkSystem.h.

```mermaid
classDiagram
  direction LR
  namespace file_DreamBlurShader_h {
    class DreamBlurRGBShader
    class DreamBlurShader
  }
  namespace file_FBMShader_h {
    class FBMCheapShadowShader
    class FBMShader
  }
  namespace file_FBMShaderTest_h {
    class FBMShadedLayer
    class FBMShadedLayers
    class FBMShaderTest
  }
  class FlyingShader
  class Frosted2Shader
  namespace file_FrostedShader_h {
    class FrostedShader
    class SimpleFrostShader
  }
  class GammaShader
  class GlasscaveShader
  class ImplodeShader
  class LayerCombiner
  namespace file_LayerCombinerProfile_h {
    class LayerCombinerProfile
    class LayerCombinerTest
  }
  class LuxShader
  class MetaFractalShader
  class MonjoriShader
  class MotionShader
  class NautilusShader
  class Nebula4LightShader
  class NightvisionShader
  namespace file_OrangeShader_h {
    class BlobbyCloudShader
    class BubblesShader
    class EnvMapShader
    class ErodedShader
    class FireShader
    class GlassShader
    class GlyphBombShader
    class GoochShader
    class Granite2Shader
    class GraniteShader
    class GraynoiseShader
    class HatchShaderH
    class HeatHaze
    class InfernoShader
    class Marble
    class ParticleFountainShader
    class ParticleSimpleShader
    class ParticleWave
    class SphereMorphShader
    class StarBomb
    class SwellShader
    class TextureBombShader
    class ToonShader
    class WobbleShader
    class Wood1Shader
    class Wood2Shader
    class Wood3Shader
  }
  namespace file_ParallaxShader_h {
    class BasicTextureShader
    class NormalMapping3LightShader
    class NormalMappingAlpha3LightALMShader
    class NormalMappingAlpha3LightShader
    class NormalMappingAlphaShader
    class NormalMappingShader
    class NormalMappingShadowProjectionShader
    class ParallaxPointShader
    class PhongShader
    class SteepParallaxShader
  }
  namespace file_PatchworkShader_h {
    class PatchworkNormalShader
    class PatchworkShader
  }
  class PatchworkSystem
  class ColorGear
  style ColorGear fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ForeverWrappingQuadLayers
  style ForeverWrappingQuadLayers fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLMCamera
  style GLMCamera fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class VBOStaticVNTTanBi
  style VBOStaticVNTTanBi fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> FBMShadedLayer
  <<LinkedList>> FBMShadedLayers
  <<ListItem>> LayerCombinerProfile
  BasicTextureShader *-- GLMCamera
  BasicTextureShader o-- VBOStaticVNTTanBi
  FBMShadedLayer o-- FBOColor
  FBMShaderTest *-- ColorGear
  FBMShaderTest *-- FBMShadedLayers
  FBMShaderTest *-- ForeverWrappingQuadLayers
  GLSLShader <|-- BasicTextureShader
  GLSLShader <|-- BlobbyCloudShader
  GLSLShader <|-- BubblesShader
  GLSLShader <|-- DreamBlurRGBShader
  GLSLShader <|-- DreamBlurShader
  GLSLShader <|-- EnvMapShader
  GLSLShader <|-- ErodedShader
  GLSLShader <|-- FBMCheapShadowShader
  GLSLShader <|-- FBMShader
  GLSLShader <|-- FlyingShader
  GLSLShader <|-- Frosted2Shader
  GLSLShader <|-- FrostedShader
  GLSLShader <|-- GammaShader
  GLSLShader <|-- GlassShader
  GLSLShader <|-- GlasscaveShader
  GLSLShader <|-- GlyphBombShader
  GLSLShader <|-- GoochShader
  GLSLShader <|-- HatchShaderH
  GLSLShader <|-- HeatHaze
  GLSLShader <|-- ImplodeShader
  GLSLShader <|-- InfernoShader
  GLSLShader <|-- LayerCombiner
  GLSLShader <|-- LuxShader
  GLSLShader <|-- MonjoriShader
  GLSLShader <|-- MotionShader
  GLSLShader <|-- NautilusShader
  GLSLShader <|-- Nebula4LightShader
  GLSLShader <|-- NightvisionShader
  GLSLShader <|-- NormalMapping3LightShader
  GLSLShader <|-- NormalMappingAlpha3LightALMShader
  GLSLShader <|-- NormalMappingAlpha3LightShader
  GLSLShader <|-- NormalMappingAlphaShader
  GLSLShader <|-- NormalMappingShader
  GLSLShader <|-- NormalMappingShadowProjectionShader
  GLSLShader <|-- ParallaxPointShader
  GLSLShader <|-- ParticleFountainShader
  GLSLShader <|-- ParticleSimpleShader
  GLSLShader <|-- ParticleWave
  GLSLShader <|-- PatchworkNormalShader
  GLSLShader <|-- PatchworkShader
  GLSLShader <|-- PhongShader
  GLSLShader <|-- SimpleFrostShader
  GLSLShader <|-- SphereMorphShader
  GLSLShader <|-- SteepParallaxShader
  GLSLShader <|-- TextureBombShader
  GLSLShader <|-- ToonShader
  GLSLShader <|-- WobbleShader
  GLSLShader <|-- Wood1Shader
  GLWindow <|-- FBMShaderTest
  GLWindow <|-- LayerCombinerTest
  NormalMapping3LightShader *-- GLMCamera
  NormalMapping3LightShader o-- VBOStaticVNTTanBi
  NormalMappingAlpha3LightALMShader *-- GLMCamera
  NormalMappingAlpha3LightALMShader o-- VBOStaticVNTTanBi
  NormalMappingAlpha3LightShader *-- GLMCamera
  NormalMappingAlpha3LightShader o-- VBOStaticVNTTanBi
  NormalMappingAlphaShader *-- GLMCamera
  NormalMappingAlphaShader o-- VBOStaticVNTTanBi
  NormalMappingShader *-- GLMCamera
  NormalMappingShader o-- VBOStaticVNTTanBi
  NormalMappingShadowProjectionShader *-- GLMCamera
  NormalMappingShadowProjectionShader o-- VBOStaticVNTTanBi
  PhongShader *-- GLMCamera
  PhongShader o-- VBOStaticVNTTanBi
  Wood2Shader *-- BlobbyCloudShader
  Wood2Shader *-- GlyphBombShader
  Wood2Shader *-- ParticleFountainShader
  Wood2Shader *-- ParticleSimpleShader
  Wood2Shader *-- ParticleWave
  Wood2Shader *-- SphereMorphShader
  Wood2Shader *-- TextureBombShader
```

## Shaders (part 3 of 6)
50 classes from PixelDoubler.h, PixelateShader.h, PlasmaShader.h, ProtoShader.h, PulseShader.h, RadialShader.h, RippleShader.h, Shadows2DShader.h, ShockwaveShader.h, SmoothShadows2dShader.h, SniperLensShader.h.

```mermaid
classDiagram
  direction LR
  class PixelDoubler
  namespace file_PixelateShader_h {
    class CoverageProfile
    class CoverageProfileHandle
    class CoverageProfileHandles
    class CoverageProfiles
    class CoverageShader
    class HQ4XProfile
    class HQ4XProfileHandle
    class HQ4XProfileHandles
    class HQ4XProfiles
    class HQ4XShader
    class PixelateShader
  }
  class PlasmaShader
  namespace file_ProtoShader_h {
    class ParallaxGlossProtoShader
    class ParallaxProtoShader
    class ProtoShader
  }
  class PulseShader
  class RadialShader
  class RippleShader
  namespace file_Shadows2DShader_h {
    class GPULights2dSnapshot
    class GPULights2dUniformSet
    class GPUMultiLight2d
    class GPUNoColorLights2dSnapshot
    class GPUNoColorLights2dUniformSet
    class GPUNoColorMultiLight2d
    class GPUNoRadiusLights2dSnapshot
    class GPUNoRadiusLights2dUniformSet
    class GPUNoRadiusMultiLight2d
    class GPUPulsingLights2dSnapshot
    class GPUPulsingLights2dUniformSet
    class GPUPulsingMultiLight2d
    class Light2DShader
    class Lights2DShader
    class LightsNoColor2DShader
    class LightsNoRadius2DShader
    class LightsPulsing2DShader
    class MultiShadow2DProfile
    class MultiShadow2DProfileHandle
    class MultiShadow2DProfileHandles
    class MultiShadow2DProfiles
    class MultiShadow2DShader
    class Shadow2DProfile
    class Shadow2DProfileHandle
    class Shadow2DProfileHandles
    class Shadow2DProfiles
    class Shadow2DShader
    class Shadows2DShader
  }
  class ShockwaveShader
  class SmoothShadows2dShader
  class SniperLensShader
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLMaterial
  style GLMaterial fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ImmediateLight
  style ImmediateLight fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Matrix3
  style Matrix3 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Matrix4
  style Matrix4 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class OldTVProfile
  style OldTVProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Quaternionf
  style Quaternionf fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Vector3
  style Vector3 fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class gCamera
  style gCamera fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> CoverageProfile
  <<Handle>> CoverageProfileHandle
  <<LinkedList>> CoverageProfileHandles
  <<LinkedList>> CoverageProfiles
  <<ListItem>> GPULights2dSnapshot
  <<ListItem>> GPUNoColorLights2dSnapshot
  <<ListItem>> GPUNoRadiusLights2dSnapshot
  <<ListItem>> GPUPulsingLights2dSnapshot
  <<ListItem>> HQ4XProfile
  <<Handle>> HQ4XProfileHandle
  <<LinkedList>> HQ4XProfileHandles
  <<LinkedList>> HQ4XProfiles
  <<ListItem>> MultiShadow2DProfile
  <<Handle>> MultiShadow2DProfileHandle
  <<LinkedList>> MultiShadow2DProfileHandles
  <<LinkedList>> MultiShadow2DProfiles
  <<ListItem>> Shadow2DProfile
  <<Handle>> Shadow2DProfileHandle
  <<LinkedList>> Shadow2DProfileHandles
  <<LinkedList>> Shadow2DProfiles
  CoverageProfileHandle o-- CoverageProfile
  CoverageProfileHandles "1" *-- "many" CoverageProfileHandle : list
  CoverageProfiles "1" *-- "many" CoverageProfile : list
  GLSLShader <|-- CoverageShader
  GLSLShader <|-- HQ4XShader
  GLSLShader <|-- Light2DShader
  GLSLShader <|-- Lights2DShader
  GLSLShader <|-- LightsNoColor2DShader
  GLSLShader <|-- LightsNoRadius2DShader
  GLSLShader <|-- LightsPulsing2DShader
  GLSLShader <|-- MultiShadow2DShader
  GLSLShader <|-- ParallaxGlossProtoShader
  GLSLShader <|-- ParallaxProtoShader
  GLSLShader <|-- PixelateShader
  GLSLShader <|-- PlasmaShader
  GLSLShader <|-- ProtoShader
  GLSLShader <|-- PulseShader
  GLSLShader <|-- RadialShader
  GLSLShader <|-- RippleShader
  GLSLShader <|-- Shadow2DShader
  GLSLShader <|-- Shadows2DShader
  GLSLShader <|-- ShockwaveShader
  GLSLShader <|-- SmoothShadows2dShader
  GLSLShader <|-- SniperLensShader
  GPULights2dSnapshot *-- GPUMultiLight2d
  GPUNoColorLights2dSnapshot *-- GPUMultiLight2d
  GPUNoRadiusLights2dSnapshot *-- GPUMultiLight2d
  GPUPulsingLights2dSnapshot *-- GPUPulsingMultiLight2d
  HQ4XProfileHandle o-- HQ4XProfile
  HQ4XProfileHandles "1" *-- "many" HQ4XProfileHandle : list
  HQ4XProfiles "1" *-- "many" HQ4XProfile : list
  Lights2DShader *-- GPULights2dUniformSet
  Lights2DShader o-- GPUMultiLight2d
  LightsNoColor2DShader *-- GPULights2dUniformSet
  LightsNoColor2DShader o-- GPUNoColorMultiLight2d
  LightsNoRadius2DShader *-- GPULights2dUniformSet
  LightsNoRadius2DShader o-- GPUNoRadiusMultiLight2d
  LightsPulsing2DShader *-- GPUPulsingLights2dUniformSet
  LightsPulsing2DShader o-- GPUPulsingMultiLight2d
  MultiShadow2DProfileHandle o-- MultiShadow2DProfile
  MultiShadow2DProfileHandles "1" *-- "many" MultiShadow2DProfileHandle : list
  MultiShadow2DProfiles "1" *-- "many" MultiShadow2DProfile : list
  ParallaxGlossProtoShader *-- GLMaterial
  ParallaxGlossProtoShader *-- ImmediateLight
  ParallaxGlossProtoShader *-- Matrix3
  ParallaxGlossProtoShader *-- Matrix4
  ParallaxGlossProtoShader *-- Quaternionf
  ParallaxGlossProtoShader *-- Vector3
  ParallaxGlossProtoShader *-- gCamera
  ParallaxProtoShader *-- GLMaterial
  ParallaxProtoShader *-- ImmediateLight
  ParallaxProtoShader *-- Matrix3
  ParallaxProtoShader *-- Matrix4
  ParallaxProtoShader *-- Quaternionf
  ParallaxProtoShader *-- Vector3
  ParallaxProtoShader *-- gCamera
  PixelDoubler *-- OldTVProfile
  PixelDoubler o-- FBOColor
  Shadow2DProfileHandle o-- Shadow2DProfile
  Shadow2DProfileHandles "1" *-- "many" Shadow2DProfileHandle : list
  Shadow2DProfiles "1" *-- "many" Shadow2DProfile : list
```

## Shaders (part 4 of 6)
70 classes from SpaceShaders.h.

```mermaid
classDiagram
  direction LR
  namespace file_SpaceShaders_h {
    class AccretionProfile
    class AccretionProfileHandle
    class AccretionProfileHandles
    class AccretionProfiles
    class AccretionShader
    class AtmosphericPlanetProfile
    class AtmosphericPlanetProfileHandle
    class AtmosphericPlanetProfileHandles
    class AtmosphericPlanetProfiles
    class AtmosphericPlanetShader
    class BlackHoleProfile
    class BlackHoleProfileHandle
    class BlackHoleProfileHandles
    class BlackHoleProfiles
    class BlackHoleShader
    class Earthlike2Profile
    class Earthlike2ProfileHandle
    class Earthlike2ProfileHandles
    class Earthlike2Profiles
    class Earthlike2Shader
    class EarthlikeProfile
    class EarthlikeProfileHandle
    class EarthlikeProfileHandles
    class EarthlikeProfiles
    class EarthlikeShader
    class ElectroCloudsProfile
    class ElectroCloudsProfileHandle
    class ElectroCloudsProfileHandles
    class ElectroCloudsProfiles
    class ElectroCloudsShader
    class ElectroPlanetProfile
    class ElectroPlanetProfileHandle
    class ElectroPlanetProfileHandles
    class ElectroPlanetProfiles
    class ElectroPlanetShader
    class EmissionCloudsProfile
    class EmissionCloudsProfileHandle
    class EmissionCloudsProfileHandles
    class EmissionCloudsProfiles
    class EmissionCloudsShader
    class NebulazProfile
    class NebulazProfileHandle
    class NebulazProfileHandles
    class NebulazProfiles
    class NebulazShader
    class RingedJovian2Profile
    class RingedJovian2ProfileHandle
    class RingedJovian2ProfileHandles
    class RingedJovian2Profiles
    class RingedJovian2Shader
    class RingedJovianProfile
    class RingedJovianProfileHandle
    class RingedJovianProfileHandles
    class RingedJovianProfiles
    class RingedJovianShader
    class TexturedPlanetProfile
    class TexturedPlanetProfileHandle
    class TexturedPlanetProfileHandles
    class TexturedPlanetProfiles
    class TexturedPlanetShader
    class ToonTroidProfile
    class ToonTroidProfileHandle
    class ToonTroidProfileHandles
    class ToonTroidProfiles
    class ToonTroidShader
    class WaterAndGroundProfile
    class WaterAndGroundProfileHandle
    class WaterAndGroundProfileHandles
    class WaterAndGroundProfiles
    class WaterAndGroundShader
  }
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> AccretionProfile
  <<Handle>> AccretionProfileHandle
  <<LinkedList>> AccretionProfileHandles
  <<LinkedList>> AccretionProfiles
  <<ListItem>> AtmosphericPlanetProfile
  <<Handle>> AtmosphericPlanetProfileHandle
  <<LinkedList>> AtmosphericPlanetProfileHandles
  <<LinkedList>> AtmosphericPlanetProfiles
  <<ListItem>> BlackHoleProfile
  <<Handle>> BlackHoleProfileHandle
  <<LinkedList>> BlackHoleProfileHandles
  <<LinkedList>> BlackHoleProfiles
  <<ListItem>> Earthlike2Profile
  <<Handle>> Earthlike2ProfileHandle
  <<LinkedList>> Earthlike2ProfileHandles
  <<LinkedList>> Earthlike2Profiles
  <<ListItem>> EarthlikeProfile
  <<Handle>> EarthlikeProfileHandle
  <<LinkedList>> EarthlikeProfileHandles
  <<LinkedList>> EarthlikeProfiles
  <<ListItem>> ElectroCloudsProfile
  <<Handle>> ElectroCloudsProfileHandle
  <<LinkedList>> ElectroCloudsProfileHandles
  <<LinkedList>> ElectroCloudsProfiles
  <<ListItem>> ElectroPlanetProfile
  <<Handle>> ElectroPlanetProfileHandle
  <<LinkedList>> ElectroPlanetProfileHandles
  <<LinkedList>> ElectroPlanetProfiles
  <<ListItem>> EmissionCloudsProfile
  <<Handle>> EmissionCloudsProfileHandle
  <<LinkedList>> EmissionCloudsProfileHandles
  <<LinkedList>> EmissionCloudsProfiles
  <<ListItem>> NebulazProfile
  <<Handle>> NebulazProfileHandle
  <<LinkedList>> NebulazProfileHandles
  <<LinkedList>> NebulazProfiles
  <<ListItem>> RingedJovian2Profile
  <<Handle>> RingedJovian2ProfileHandle
  <<LinkedList>> RingedJovian2ProfileHandles
  <<LinkedList>> RingedJovian2Profiles
  <<ListItem>> RingedJovianProfile
  <<Handle>> RingedJovianProfileHandle
  <<LinkedList>> RingedJovianProfileHandles
  <<LinkedList>> RingedJovianProfiles
  <<ListItem>> TexturedPlanetProfile
  <<Handle>> TexturedPlanetProfileHandle
  <<LinkedList>> TexturedPlanetProfileHandles
  <<LinkedList>> TexturedPlanetProfiles
  <<ListItem>> ToonTroidProfile
  <<Handle>> ToonTroidProfileHandle
  <<LinkedList>> ToonTroidProfileHandles
  <<LinkedList>> ToonTroidProfiles
  <<ListItem>> WaterAndGroundProfile
  <<Handle>> WaterAndGroundProfileHandle
  <<LinkedList>> WaterAndGroundProfileHandles
  <<LinkedList>> WaterAndGroundProfiles
  AccretionProfileHandle o-- AccretionProfile
  AccretionProfileHandles "1" *-- "many" AccretionProfileHandle : list
  AccretionProfiles "1" *-- "many" AccretionProfile : list
  AtmosphericPlanetProfileHandle o-- AtmosphericPlanetProfile
  AtmosphericPlanetProfileHandles "1" *-- "many" AtmosphericPlanetProfileHandle : list
  AtmosphericPlanetProfiles "1" *-- "many" AtmosphericPlanetProfile : list
  BlackHoleProfileHandle o-- BlackHoleProfile
  BlackHoleProfileHandles "1" *-- "many" BlackHoleProfileHandle : list
  BlackHoleProfiles "1" *-- "many" BlackHoleProfile : list
  Earthlike2ProfileHandle o-- Earthlike2Profile
  Earthlike2ProfileHandles "1" *-- "many" Earthlike2ProfileHandle : list
  Earthlike2Profiles "1" *-- "many" Earthlike2Profile : list
  EarthlikeProfileHandle o-- EarthlikeProfile
  EarthlikeProfileHandles "1" *-- "many" EarthlikeProfileHandle : list
  EarthlikeProfiles "1" *-- "many" EarthlikeProfile : list
  ElectroCloudsProfileHandle o-- ElectroCloudsProfile
  ElectroCloudsProfileHandles "1" *-- "many" ElectroCloudsProfileHandle : list
  ElectroCloudsProfiles "1" *-- "many" ElectroCloudsProfile : list
  ElectroPlanetProfileHandle o-- ElectroPlanetProfile
  ElectroPlanetProfileHandles "1" *-- "many" ElectroPlanetProfileHandle : list
  ElectroPlanetProfiles "1" *-- "many" ElectroPlanetProfile : list
  EmissionCloudsProfileHandle o-- EmissionCloudsProfile
  EmissionCloudsProfileHandles "1" *-- "many" EmissionCloudsProfileHandle : list
  EmissionCloudsProfiles "1" *-- "many" EmissionCloudsProfile : list
  GLSLShader <|-- AccretionShader
  GLSLShader <|-- AtmosphericPlanetShader
  GLSLShader <|-- BlackHoleShader
  GLSLShader <|-- Earthlike2Shader
  GLSLShader <|-- EarthlikeShader
  GLSLShader <|-- ElectroCloudsShader
  GLSLShader <|-- ElectroPlanetShader
  GLSLShader <|-- EmissionCloudsShader
  GLSLShader <|-- NebulazShader
  GLSLShader <|-- RingedJovian2Shader
  GLSLShader <|-- RingedJovianShader
  GLSLShader <|-- TexturedPlanetShader
  GLSLShader <|-- ToonTroidShader
  GLSLShader <|-- WaterAndGroundShader
  NebulazProfileHandle o-- NebulazProfile
  NebulazProfileHandles "1" *-- "many" NebulazProfileHandle : list
  NebulazProfiles "1" *-- "many" NebulazProfile : list
  RingedJovian2ProfileHandle o-- RingedJovian2Profile
  RingedJovian2ProfileHandles "1" *-- "many" RingedJovian2ProfileHandle : list
  RingedJovian2Profiles "1" *-- "many" RingedJovian2Profile : list
  RingedJovianProfileHandle o-- RingedJovianProfile
  RingedJovianProfileHandles "1" *-- "many" RingedJovianProfileHandle : list
  RingedJovianProfiles "1" *-- "many" RingedJovianProfile : list
  TexturedPlanetProfileHandle o-- TexturedPlanetProfile
  TexturedPlanetProfileHandles "1" *-- "many" TexturedPlanetProfileHandle : list
  TexturedPlanetProfiles "1" *-- "many" TexturedPlanetProfile : list
  ToonTroidProfileHandle o-- ToonTroidProfile
  ToonTroidProfileHandles "1" *-- "many" ToonTroidProfileHandle : list
  ToonTroidProfiles "1" *-- "many" ToonTroidProfile : list
  WaterAndGroundProfileHandle o-- WaterAndGroundProfile
  WaterAndGroundProfileHandles "1" *-- "many" WaterAndGroundProfileHandle : list
  WaterAndGroundProfiles "1" *-- "many" WaterAndGroundProfile : list
```

## Shaders (part 5 of 6)
68 classes from SpaceShaders.h, SpherizeShader.h, SpherizeShaderTest.h, StarNestShader.h, StencilShader.h, SurfaceShader.h, SwirlShader.h, TVShader.h, TermShader.h, TexShader.h, ThermalShader.h, TileShader.h, Tunnel2Shader.h, TunnelShader.h, TweenBeam.h.

```mermaid
classDiagram
  direction LR
  namespace file_SpaceShaders_h {
    class ClassicPlanetProfile
    class ClassicPlanetProfileHandle
    class ClassicPlanetProfileHandles
    class ClassicPlanetProfiles
    class ClassicPlanetShader
    class ElectronCloudsProfile
    class ElectronCloudsProfileHandle
    class ElectronCloudsProfileHandles
    class ElectronCloudsProfiles
    class ElectronCloudsShader
    class FlaringStarProfile
    class FlaringStarProfileHandle
    class FlaringStarProfileHandles
    class FlaringStarProfiles
    class FlaringStarShader
    class LunarPlanetProfile
    class LunarPlanetProfileHandle
    class LunarPlanetProfileHandles
    class LunarPlanetProfiles
    class LunarPlanetShader
  }
  namespace file_SpherizeShader_h {
    class SpherizeShader
    class SpherizeShader2
  }
  class SpherizeShader2Test
  namespace file_StarNestShader_h {
    class StarNest2Shader
    class StarNestShader
    class StarNestSimple2Shader
    class StarNestSimpleShader
  }
  namespace file_StencilShader_h {
    class Stencil2Shader
    class Stencil3Shader
    class Stencil4Shader
    class StencilAdd2Shader
    class StencilAdd3Shader
    class StencilAdd4Shader
    class StencilAddShader
    class StencilAvg2Shader
    class StencilAvg3Shader
    class StencilAvg4Shader
    class StencilMult2AlphaShader
    class StencilMult2Shader
    class StencilMult3Shader
    class StencilMult4Shader
    class StencilShader
  }
  namespace file_SurfaceShader_h {
    class BumpShader
    class DiffuseNormalShader
    class DiffuseSpecularNormalShader
    class DynamicParallaxOcclusion
    class NonGDam
    class NormalHeightShader
    class NormalTangent
    class PlasmaPixelShader
  }
  class SwirlShader
  namespace file_TVShader_h {
    class OldTVProfile
    class OldTVProfileHandle
    class OldTVProfileHandles
    class OldTVProfiles
    class OldTVShader
    class TVShader
  }
  class TermShader
  namespace file_TexShader_h {
    class TexShader
    class TexTCShader
    class V2Shader
    class V3Shader
    class VCShader
  }
  class ThermalShader
  class TileShader
  class Tunnel2Shader
  class TunnelShader
  class TweenBeam
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> ClassicPlanetProfile
  <<Handle>> ClassicPlanetProfileHandle
  <<LinkedList>> ClassicPlanetProfileHandles
  <<LinkedList>> ClassicPlanetProfiles
  <<ListItem>> ElectronCloudsProfile
  <<Handle>> ElectronCloudsProfileHandle
  <<LinkedList>> ElectronCloudsProfileHandles
  <<LinkedList>> ElectronCloudsProfiles
  <<ListItem>> FlaringStarProfile
  <<Handle>> FlaringStarProfileHandle
  <<LinkedList>> FlaringStarProfileHandles
  <<LinkedList>> FlaringStarProfiles
  <<ListItem>> LunarPlanetProfile
  <<Handle>> LunarPlanetProfileHandle
  <<LinkedList>> LunarPlanetProfileHandles
  <<LinkedList>> LunarPlanetProfiles
  <<ListItem>> OldTVProfile
  <<Handle>> OldTVProfileHandle
  <<LinkedList>> OldTVProfileHandles
  <<LinkedList>> OldTVProfiles
  ClassicPlanetProfileHandle o-- ClassicPlanetProfile
  ClassicPlanetProfileHandles "1" *-- "many" ClassicPlanetProfileHandle : list
  ClassicPlanetProfiles "1" *-- "many" ClassicPlanetProfile : list
  ElectronCloudsProfileHandle o-- ElectronCloudsProfile
  ElectronCloudsProfileHandles "1" *-- "many" ElectronCloudsProfileHandle : list
  ElectronCloudsProfiles "1" *-- "many" ElectronCloudsProfile : list
  FlaringStarProfileHandle o-- FlaringStarProfile
  FlaringStarProfileHandles "1" *-- "many" FlaringStarProfileHandle : list
  FlaringStarProfiles "1" *-- "many" FlaringStarProfile : list
  GLSLShader <|-- ClassicPlanetShader
  GLSLShader <|-- DiffuseSpecularNormalShader
  GLSLShader <|-- ElectronCloudsShader
  GLSLShader <|-- FlaringStarShader
  GLSLShader <|-- LunarPlanetShader
  GLSLShader <|-- OldTVShader
  GLSLShader <|-- SpherizeShader
  GLSLShader <|-- SpherizeShader2
  GLSLShader <|-- StarNest2Shader
  GLSLShader <|-- StarNestShader
  GLSLShader <|-- StarNestSimple2Shader
  GLSLShader <|-- StarNestSimpleShader
  GLSLShader <|-- Stencil2Shader
  GLSLShader <|-- Stencil3Shader
  GLSLShader <|-- Stencil4Shader
  GLSLShader <|-- StencilAdd2Shader
  GLSLShader <|-- StencilAdd3Shader
  GLSLShader <|-- StencilAdd4Shader
  GLSLShader <|-- StencilAddShader
  GLSLShader <|-- StencilAvg2Shader
  GLSLShader <|-- StencilAvg3Shader
  GLSLShader <|-- StencilAvg4Shader
  GLSLShader <|-- StencilMult2AlphaShader
  GLSLShader <|-- StencilMult2Shader
  GLSLShader <|-- StencilMult3Shader
  GLSLShader <|-- StencilMult4Shader
  GLSLShader <|-- StencilShader
  GLSLShader <|-- SwirlShader
  GLSLShader <|-- TVShader
  GLSLShader <|-- TermShader
  GLSLShader <|-- TexShader
  GLSLShader <|-- TexTCShader
  GLSLShader <|-- ThermalShader
  GLSLShader <|-- TileShader
  GLSLShader <|-- Tunnel2Shader
  GLSLShader <|-- TunnelShader
  GLSLShader <|-- TweenBeam
  GLSLShader <|-- V2Shader
  GLSLShader <|-- V3Shader
  GLSLShader <|-- VCShader
  GLWindow <|-- SpherizeShader2Test
  LunarPlanetProfileHandle o-- LunarPlanetProfile
  LunarPlanetProfileHandles "1" *-- "many" LunarPlanetProfileHandle : list
  LunarPlanetProfiles "1" *-- "many" LunarPlanetProfile : list
  OldTVProfileHandle o-- OldTVProfile
  OldTVProfileHandles "1" *-- "many" OldTVProfileHandle : list
  OldTVProfiles "1" *-- "many" OldTVProfile : list
```

## Shaders (part 6 of 6)
6 classes from TweenBeamProfile.h, VortexShader.h, WireframeShader.h, WorldShader.h.

```mermaid
classDiagram
  direction LR
  namespace file_TweenBeamProfile_h {
    class TemperatureTestTest
    class TweenBeamProfile
    class TweenBeamTest
  }
  class VortexShader
  class WireframeShader
  class WorldShader
  class GLSLShader
  style GLSLShader fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Material
  style Material fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> TweenBeamProfile
  <<ListItem>> WorldShader
  GLSLShader <|-- VortexShader
  GLSLShader <|-- WireframeShader
  GLWindow <|-- TemperatureTestTest
  GLWindow <|-- TweenBeamTest
  Material <|-- WorldShader
  TemperatureTestTest *-- TweenBeamProfile
```
