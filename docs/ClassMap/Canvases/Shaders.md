---
title: Shaders
color: '#58a6ff'
tags: [class-map, canvas]
---

**Shaders**: 328 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Shaders|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## ASCIIProfile
`class ASCIIProfile : ListItem`  
ASCIIShader.h line 23 · Framework / Shaders
- Uses `Cartesiand`, `GLImage`

## ASCIIProfileHandle
`class ASCIIProfileHandle : ListItem`  
ASCIIShader.h line 36 · Framework / Shaders
- References `ASCIIProfile`

## ASCIIProfileHandles
`class ASCIIProfileHandles : LinkedList`  
ASCIIShader.h line 36 · Framework / Shaders
- Holds a list of `ASCIIProfileHandle`

## ASCIIProfiles
`class ASCIIProfiles : LinkedList`  
ASCIIShader.h line 36 · Framework / Shaders
- Holds a list of `ASCIIProfile`

## ASCIIShader
`class ASCIIShader : GLSLShader`  
ASCIIShader.h line 41 · Framework / Shaders
- Uses `Cartesiand`

## P2xProfile
`class P2xProfile : ListItem`  
ASCIIShader.h line 134 · Framework / Shaders
- Uses `Cartesiand`, `GLImage`

## P2xProfileHandle
`class P2xProfileHandle : ListItem`  
ASCIIShader.h line 150 · Framework / Shaders
- References `P2xProfile`

## P2xProfileHandles
`class P2xProfileHandles : LinkedList`  
ASCIIShader.h line 150 · Framework / Shaders
- Holds a list of `P2xProfileHandle`

## P2xProfiles
`class P2xProfiles : LinkedList`  
ASCIIShader.h line 150 · Framework / Shaders
- Holds a list of `P2xProfile`

## P2xShader
`class P2xShader : GLSLShader`  
ASCIIShader.h line 155 · Framework / Shaders
- Uses `Cartesiand`

## BendBRShader
`class BendBRShader : GLSLShader`  
BendShader.h line 469 · Framework / Shaders

## BendBShader
`class BendBShader : GLSLShader`  
BendShader.h line 250 · Framework / Shaders

## BendGBShader
`class BendGBShader : GLSLShader`  
BendShader.h line 396 · Framework / Shaders

## BendGShader
`class BendGShader : GLSLShader`  
BendShader.h line 177 · Framework / Shaders

## BendRGShader
`class BendRGShader : GLSLShader`  
BendShader.h line 323 · Framework / Shaders

## BendRShader
`class BendRShader : GLSLShader`  
BendShader.h line 104 · Framework / Shaders

## BendShader
`class BendShader : GLSLShader`  
BendShader.h line 31 · Framework / Shaders

## AlphaAvgShader
`class AlphaAvgShader : GLSLShader`  
BlendShader.h line 1117 · Framework / Shaders

## AlphaAvgThresholdShader
`class AlphaAvgThresholdShader : GLSLShader`  
BlendShader.h line 1175 · Framework / Shaders
- Uses `Crayon`

## Blend2WayShader
`class Blend2WayShader : GLSLShader`  
BlendShader.h line 1605 · Framework / Shaders

## Blend3AddShader
`class Blend3AddShader : GLSLShader`  
BlendShader.h line 954 · Framework / Shaders

## Blend3AvgShader
`class Blend3AvgShader : GLSLShader`  
BlendShader.h line 1035 · Framework / Shaders

## Blend3WayShader
`class Blend3WayShader : GLSLShader`  
BlendShader.h line 1692 · Framework / Shaders

## Blend4WayShader
`class Blend4WayShader : GLSLShader`  
BlendShader.h line 1788 · Framework / Shaders

## Blend5WayShader
`class Blend5WayShader : GLSLShader`  
BlendShader.h line 1892 · Framework / Shaders

## Blend6WayShader
`class Blend6WayShader : GLSLShader`  
BlendShader.h line 2005 · Framework / Shaders

## Blend7WayShader
`class Blend7WayShader : GLSLShader`  
BlendShader.h line 2125 · Framework / Shaders

## Blend8WayShader
`class Blend8WayShader : GLSLShader`  
BlendShader.h line 2253 · Framework / Shaders

## BlendAlpha0Shader
`class BlendAlpha0Shader : GLSLShader`  
BlendShader.h line 1530 · Framework / Shaders

## BlendAlphaInvShader
`class BlendAlphaInvShader : GLSLShader`  
BlendShader.h line 1459 · Framework / Shaders

## BlendAlphaMultShader
`class BlendAlphaMultShader : GLSLShader`  
BlendShader.h line 1388 · Framework / Shaders

## BlendAlphaShader
`class BlendAlphaShader : GLSLShader`  
BlendShader.h line 1317 · Framework / Shaders

## BlendMultiplyAlphaShader
`class BlendMultiplyAlphaShader : GLSLShader`  
BlendShader.h line 1246 · Framework / Shaders

## BlendTransparentFactorShader
`class BlendTransparentFactorShader : GLSLShader`  
BlendShader.h line 375 · Framework / Shaders

## BlendTransparentShader
`class BlendTransparentShader : GLSLShader`  
BlendShader.h line 451 · Framework / Shaders

## ColorAboveBelowShader
`class ColorAboveBelowShader : GLSLShader`  
BlendShader.h line 876 · Framework / Shaders
- Uses `Crayon`

## ColorAboveBShader
`class ColorAboveBShader : GLSLShader`  
BlendShader.h line 591 · Framework / Shaders

## ColorAboveShader
`class ColorAboveShader : GLSLShader`  
BlendShader.h line 513 · Framework / Shaders
- Uses `Crayon`

## ColorBelowABShader
`class ColorBelowABShader : GLSLShader`  
BlendShader.h line 796 · Framework / Shaders

## ColorBelowBShader
`class ColorBelowBShader : GLSLShader`  
BlendShader.h line 732 · Framework / Shaders

## ColorBelowShader
`class ColorBelowShader : GLSLShader`  
BlendShader.h line 654 · Framework / Shaders
- Uses `Crayon`

## FBOBlendTransparentFactorBlackEtchShader
`class FBOBlendTransparentFactorBlackEtchShader : GLSLShader`  
BlendShader.h line 65 · Framework / Shaders

## FBOBlendTransparentFactorShader
`class FBOBlendTransparentFactorShader : GLSLShader`  
BlendShader.h line 297 · Framework / Shaders

## FBOBlendTransparentFactorWhiteClearShader
`class FBOBlendTransparentFactorWhiteClearShader : GLSLShader`  
BlendShader.h line 143 · Framework / Shaders

## FBOBlendTransparentShader
`class FBOBlendTransparentShader : GLSLShader`  
BlendShader.h line 223 · Framework / Shaders

## BloomShader
`class BloomShader : GLSLShader`  
BloomShader.h line 26 · Framework / Shaders

## ClodShader
`class ClodShader : GLSLShader`  
ClodShader.h line 23 · Framework / Shaders

## Color2dShader
`class Color2dShader : GLSLShader`  
ColorShader.h line 24 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## EdgeDetectShader
`class EdgeDetectShader : GLSLShader`  
ConvolverShader.h line 390 · Framework / Shaders

## EmbossConvolveAShader
`class EmbossConvolveAShader : GLSLShader`  
ConvolverShader.h line 105 · Framework / Shaders

## EmbossPreserveAShader
`class EmbossPreserveAShader : GLSLShader`  
ConvolverShader.h line 176 · Framework / Shaders

## EmbossShader
`class EmbossShader : GLSLShader`  
ConvolverShader.h line 34 · Framework / Shaders

## GaussianBlurShader
`class GaussianBlurShader : GLSLShader`  
ConvolverShader.h line 319 · Framework / Shaders

## LaplacianEdgeShader
`class LaplacianEdgeShader : GLSLShader`  
ConvolverShader.h line 1275 · Framework / Shaders

## NormalMap3dShader
`class NormalMap3dShader : GLSLShader`  
ConvolverShader.h line 1678 · Framework / Shaders

## NormalMapHeightShader
`class NormalMapHeightShader : GLSLShader`  
ConvolverShader.h line 1594 · Framework / Shaders

## NormalMapShader
`class NormalMapShader : GLSLShader`  
ConvolverShader.h line 1502 · Framework / Shaders

## PrewittEdgeShader
`class PrewittEdgeShader : GLSLShader`  
ConvolverShader.h line 1346 · Framework / Shaders

## SharpnessShader
`class SharpnessShader : GLSLShader`  
ConvolverShader.h line 248 · Framework / Shaders

## SigmaH5GaussianShader
`class SigmaH5GaussianShader : GLSLShader`  
ConvolverShader.h line 964 · Framework / Shaders

## SigmaH7GaussianShader
`class SigmaH7GaussianShader : GLSLShader`  
ConvolverShader.h line 766 · Framework / Shaders

## SigmaH9GaussianShader
`class SigmaH9GaussianShader : GLSLShader`  
ConvolverShader.h line 569 · Framework / Shaders

## SigmaHGaussianShader
`class SigmaHGaussianShader : GLSLShader`  
ConvolverShader.h line 1169 · Framework / Shaders

## SigmaV5GaussianShader
`class SigmaV5GaussianShader : GLSLShader`  
ConvolverShader.h line 865 · Framework / Shaders

## SigmaV7GaussianShader
`class SigmaV7GaussianShader : GLSLShader`  
ConvolverShader.h line 668 · Framework / Shaders

## SigmaV9GaussianShader
`class SigmaV9GaussianShader : GLSLShader`  
ConvolverShader.h line 470 · Framework / Shaders

## SigmaVGaussianShader
`class SigmaVGaussianShader : GLSLShader`  
ConvolverShader.h line 1063 · Framework / Shaders

## SobelEdgeShader
`class SobelEdgeShader : GLSLShader`  
ConvolverShader.h line 1430 · Framework / Shaders

## CrosshatchShader
`class CrosshatchShader : GLSLShader`  
CrosshatchShader.h line 23 · Framework / Shaders
- Uses `Crayon`

## DeformerShader
`class DeformerShader : GLSLShader`  
DeformerShader.h line 23 · Framework / Shaders

## DreamBlurRGBShader
`class DreamBlurRGBShader : GLSLShader`  
DreamBlurShader.h line 109 · Framework / Shaders

## DreamBlurShader
`class DreamBlurShader : GLSLShader`  
DreamBlurShader.h line 24 · Framework / Shaders
- Uses `Crayon`

## FBMCheapShadowShader
`class FBMCheapShadowShader : GLSLShader`  
FBMShader.h line 250 · Framework / Shaders

## FBMShader
`class FBMShader : GLSLShader`  
FBMShader.h line 26 · Framework / Shaders

## FBMShadedLayer
`class FBMShadedLayer : ListItem`  
FBMShaderTest.h line 29 · Framework / Shaders
- References [[Canvases/OpenGL#FBOColor]]
- Uses `Blends`, `Crayon`

## FBMShadedLayers
`class FBMShadedLayers : LinkedList`  
FBMShaderTest.h line 116 · Framework / Shaders

## FBMShaderTest
`class FBMShaderTest : GLWindow`  
FBMShaderTest.h line 126 · Framework / Shaders
- Contains [[Canvases/Data and Color#ColorGear]], `FBMShadedLayers`, [[Canvases/OpenGL#ForeverWrappingQuadLayers]]
- Uses `Crayon`, `GLImage`

## FlyingShader
`class FlyingShader : GLSLShader`  
FlyingShader.h line 23 · Framework / Shaders

## Frosted2Shader
`class Frosted2Shader : GLSLShader`  
Frosted2Shader.h line 23 · Framework / Shaders

## FrostedShader
`class FrostedShader : GLSLShader`  
FrostedShader.h line 24 · Framework / Shaders

## SimpleFrostShader
`class SimpleFrostShader : GLSLShader`  
FrostedShader.h line 167 · Framework / Shaders

## GammaShader
`class GammaShader : GLSLShader`  
GammaShader.h line 24 · Framework / Shaders

## GlasscaveShader
`class GlasscaveShader : GLSLShader`  
GlasscaveShader.h line 23 · Framework / Shaders

## ImplodeShader
`class ImplodeShader : GLSLShader`  
ImplodeShader.h line 23 · Framework / Shaders

## LayerCombiner
`class LayerCombiner : GLSLShader`  
LayerCombiner.h line 25 · Framework / Shaders
- Uses `Crayon`

## LayerCombinerProfile
`class LayerCombinerProfile : ListItem`  
LayerCombinerProfile.h line 230 · Framework / Shaders
- Uses `Crayon`, `GLImage`

## LayerCombinerTest
`class LayerCombinerTest : GLWindow`  
LayerCombinerProfile.h line 26 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## LuxShader
`class LuxShader : GLSLShader`  
LuxShader.h line 23 · Framework / Shaders

## MetaFractalShader
`class MetaFractalShader`  
MetaFractalShader.h line 21 · Framework / Shaders

## MonjoriShader
`class MonjoriShader : GLSLShader`  
MonjoriShader.h line 23 · Framework / Shaders

## MotionShader
`class MotionShader : GLSLShader`  
MotionShader.h line 23 · Framework / Shaders

## NautilusShader
`class NautilusShader : GLSLShader`  
NautilusShader.h line 28 · Framework / Shaders

## Nebula4LightShader
`class Nebula4LightShader : GLSLShader`  
Nebula4LightShader.h line 24 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## NightvisionShader
`class NightvisionShader : GLSLShader`  
NightvisionShader.h line 23 · Framework / Shaders
- Uses `Crayon`

## BlobbyCloudShader
`class BlobbyCloudShader : GLSLShader`  
OrangeShader.h line 1187 · Framework / Shaders

## BubblesShader
`class BubblesShader : GLSLShader`  
OrangeShader.h line 1054 · Framework / Shaders

## EnvMapShader
`class EnvMapShader : GLSLShader`  
OrangeShader.h line 49 · Framework / Shaders
- Uses `Crayon`, `Vertex`

## ErodedShader
`class ErodedShader : GLSLShader`  
OrangeShader.h line 272 · Framework / Shaders
- Uses `Vertex`

## FireShader
`class FireShader`  
OrangeShader.h line 534 · Framework / Shaders

## GlassShader
`class GlassShader : GLSLShader`  
OrangeShader.h line 663 · Framework / Shaders
- Uses `Crayon`, `Vertex`

## GlyphBombShader
`class GlyphBombShader : GLSLShader`  
OrangeShader.h line 1473 · Framework / Shaders

## GoochShader
`class GoochShader : GLSLShader`  
OrangeShader.h line 326 · Framework / Shaders
- Uses `Crayon`, `Vertex`

## Granite2Shader
`class Granite2Shader`  
OrangeShader.h line 1894 · Framework / Shaders

## GraniteShader
`class GraniteShader`  
OrangeShader.h line 601 · Framework / Shaders

## GraynoiseShader
`class GraynoiseShader`  
OrangeShader.h line 2003 · Framework / Shaders

## HatchShaderH
`class HatchShaderH : GLSLShader`  
OrangeShader.h line 834 · Framework / Shaders

## HeatHaze
`class HeatHaze : GLSLShader`  
OrangeShader.h line 400 · Framework / Shaders

## InfernoShader
`class InfernoShader : GLSLShader`  
OrangeShader.h line 484 · Framework / Shaders

## Marble
`class Marble`  
OrangeShader.h line 774 · Framework / Shaders

## ParticleFountainShader
`class ParticleFountainShader : GLSLShader`  
OrangeShader.h line 1378 · Framework / Shaders

## ParticleSimpleShader
`class ParticleSimpleShader : GLSLShader`  
OrangeShader.h line 1347 · Framework / Shaders

## ParticleWave
`class ParticleWave : GLSLShader`  
OrangeShader.h line 1311 · Framework / Shaders

## SphereMorphShader
`class SphereMorphShader : GLSLShader`  
OrangeShader.h line 1265 · Framework / Shaders

## StarBomb
`class StarBomb`  
OrangeShader.h line 1642 · Framework / Shaders

## SwellShader
`class SwellShader`  
OrangeShader.h line 1963 · Framework / Shaders

## TextureBombShader
`class TextureBombShader : GLSLShader`  
OrangeShader.h line 1562 · Framework / Shaders

## ToonShader
`class ToonShader : GLSLShader`  
OrangeShader.h line 125 · Framework / Shaders
- Uses `Crayon`

## WobbleShader
`class WobbleShader : GLSLShader`  
OrangeShader.h line 179 · Framework / Shaders
- Uses `Vertex`

## Wood1Shader
`class Wood1Shader : GLSLShader`  
OrangeShader.h line 906 · Framework / Shaders
- Uses `Crayon`, `Vertex`

## Wood2Shader
`class Wood2Shader`  
OrangeShader.h line 988 · Framework / Shaders
- Contains `BlobbyCloudShader`, `GlyphBombShader`, `ParticleFountainShader`, `ParticleSimpleShader`, `ParticleWave`, `SphereMorphShader`, `TextureBombShader`

## Wood3Shader
`class Wood3Shader`  
OrangeShader.h line 1792 · Framework / Shaders

## BasicTextureShader
`class BasicTextureShader : GLSLShader`  
ParallaxShader.h line 343 · Framework / Shaders
- Contains [[Canvases/3D#GLMCamera]]
- References [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- Uses `Vertex`

## NormalMapping3LightShader
`class NormalMapping3LightShader : GLSLShader`  
ParallaxShader.h line 869 · Framework / Shaders
- Contains [[Canvases/3D#GLMCamera]]
- References [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- Uses `Crayon`, `Vertex`

## NormalMappingAlpha3LightALMShader
`class NormalMappingAlpha3LightALMShader : GLSLShader`  
ParallaxShader.h line 1306 · Framework / Shaders
- Contains [[Canvases/3D#GLMCamera]]
- References [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- Uses `Crayon`, `Vertex`

## NormalMappingAlpha3LightShader
`class NormalMappingAlpha3LightShader : GLSLShader`  
ParallaxShader.h line 1087 · Framework / Shaders
- Contains [[Canvases/3D#GLMCamera]]
- References [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- Uses `Crayon`, `Vertex`

## NormalMappingAlphaShader
`class NormalMappingAlphaShader : GLSLShader`  
ParallaxShader.h line 568 · Framework / Shaders
- Contains [[Canvases/3D#GLMCamera]]
- References [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- Uses `Crayon`, `Vertex`

## NormalMappingShader
`class NormalMappingShader : GLSLShader`  
ParallaxShader.h line 414 · Framework / Shaders
- Contains [[Canvases/3D#GLMCamera]]
- References [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- Uses `Crayon`, `Vertex`

## NormalMappingShadowProjectionShader
`class NormalMappingShadowProjectionShader : GLSLShader`  
ParallaxShader.h line 720 · Framework / Shaders
- Contains [[Canvases/3D#GLMCamera]]
- References [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- Uses `Crayon`, `Vertex`

## ParallaxPointShader
`class ParallaxPointShader : GLSLShader`  
ParallaxShader.h line 150 · Framework / Shaders

## PhongShader
`class PhongShader : GLSLShader`  
ParallaxShader.h line 25 · Framework / Shaders
- Contains [[Canvases/3D#GLMCamera]]
- References [[Canvases/OpenGL#VBOStaticVNTTanBi]]
- Uses `Crayon`, `Vertex`

## SteepParallaxShader
`class SteepParallaxShader : GLSLShader`  
ParallaxShader.h line 249 · Framework / Shaders

## PatchworkNormalShader
`class PatchworkNormalShader : GLSLShader`  
PatchworkShader.h line 55 · Framework / Shaders

## PatchworkShader
`class PatchworkShader : GLSLShader`  
PatchworkShader.h line 49 · Framework / Shaders

## PatchworkSystem
`class PatchworkSystem`  
PatchworkSystem.h line 17 · Framework / Shaders

## CoverageProfile
`class CoverageProfile : ListItem`  
PixelateShader.h line 108 · Framework / Shaders
- Uses `GLImage`

## CoverageProfileHandle
`class CoverageProfileHandle : ListItem`  
PixelateShader.h line 125 · Framework / Shaders
- References `CoverageProfile`

## CoverageProfileHandles
`class CoverageProfileHandles : LinkedList`  
PixelateShader.h line 125 · Framework / Shaders
- Holds a list of `CoverageProfileHandle`

## CoverageProfiles
`class CoverageProfiles : LinkedList`  
PixelateShader.h line 125 · Framework / Shaders
- Holds a list of `CoverageProfile`

## CoverageShader
`class CoverageShader : GLSLShader`  
PixelateShader.h line 130 · Framework / Shaders

## HQ4XProfile
`class HQ4XProfile : ListItem`  
PixelateShader.h line 246 · Framework / Shaders
- Uses `Cartesiand`, `GLImage`

## HQ4XProfileHandle
`class HQ4XProfileHandle : ListItem`  
PixelateShader.h line 259 · Framework / Shaders
- References `HQ4XProfile`

## HQ4XProfileHandles
`class HQ4XProfileHandles : LinkedList`  
PixelateShader.h line 259 · Framework / Shaders
- Holds a list of `HQ4XProfileHandle`

## HQ4XProfiles
`class HQ4XProfiles : LinkedList`  
PixelateShader.h line 259 · Framework / Shaders
- Holds a list of `HQ4XProfile`

## HQ4XShader
`class HQ4XShader : GLSLShader`  
PixelateShader.h line 351 · Framework / Shaders
- Uses `Cartesiand`

## PixelateShader
`class PixelateShader : GLSLShader`  
PixelateShader.h line 32 · Framework / Shaders

## PixelDoubler
`class PixelDoubler`  
PixelDoubler.h line 44 · Framework / Shaders
- Contains `OldTVProfile`
- References [[Canvases/OpenGL#FBOColor]]

## PlasmaShader
`class PlasmaShader : GLSLShader`  
PlasmaShader.h line 23 · Framework / Shaders

## ParallaxGlossProtoShader
`class ParallaxGlossProtoShader : GLSLShader`  
ProtoShader.h line 225 · Framework / Shaders
- Contains [[Canvases/3D#gCamera]], [[Canvases/3D#GLMaterial]], [[Canvases/3D#ImmediateLight]], [[Canvases/3D#Matrix3]], [[Canvases/3D#Matrix4]], [[Canvases/3D#Quaternionf]], [[Canvases/3D#Vector3]]

## ParallaxProtoShader
`class ParallaxProtoShader : GLSLShader`  
ProtoShader.h line 26 · Framework / Shaders
- Contains [[Canvases/3D#gCamera]], [[Canvases/3D#GLMaterial]], [[Canvases/3D#ImmediateLight]], [[Canvases/3D#Matrix3]], [[Canvases/3D#Matrix4]], [[Canvases/3D#Quaternionf]], [[Canvases/3D#Vector3]]

## ProtoShader
`class ProtoShader : GLSLShader`  
ProtoShader.h line 22 · Framework / Shaders

## PulseShader
`class PulseShader : GLSLShader`  
PulseShader.h line 23 · Framework / Shaders

## RadialShader
`class RadialShader : GLSLShader`  
RadialShader.h line 23 · Framework / Shaders

## RippleShader
`class RippleShader : GLSLShader`  
RippleShader.h line 23 · Framework / Shaders

## GPULights2dSnapshot
`class GPULights2dSnapshot : ListItem`  
Shadows2DShader.h line 92 · Framework / Shaders
- Contains `GPUMultiLight2d`

## GPULights2dUniformSet
`struct GPULights2dUniformSet`  
Shadows2DShader.h line 98 · Framework / Shaders

## GPUMultiLight2d
`struct GPUMultiLight2d`  
Shadows2DShader.h line 79 · Framework / Shaders
- Uses `Crayon`

## GPUNoColorLights2dSnapshot
`class GPUNoColorLights2dSnapshot : ListItem`  
Shadows2DShader.h line 353 · Framework / Shaders
- Contains `GPUMultiLight2d`

## GPUNoColorLights2dUniformSet
`struct GPUNoColorLights2dUniformSet`  
Shadows2DShader.h line 359 · Framework / Shaders

## GPUNoColorMultiLight2d
`struct GPUNoColorMultiLight2d`  
Shadows2DShader.h line 344 · Framework / Shaders

## GPUNoRadiusLights2dSnapshot
`class GPUNoRadiusLights2dSnapshot : ListItem`  
Shadows2DShader.h line 213 · Framework / Shaders
- Contains `GPUMultiLight2d`

## GPUNoRadiusLights2dUniformSet
`struct GPUNoRadiusLights2dUniformSet`  
Shadows2DShader.h line 219 · Framework / Shaders

## GPUNoRadiusMultiLight2d
`struct GPUNoRadiusMultiLight2d`  
Shadows2DShader.h line 202 · Framework / Shaders
- Uses `Crayon`

## GPUPulsingLights2dSnapshot
`class GPUPulsingLights2dSnapshot : ListItem`  
Shadows2DShader.h line 481 · Framework / Shaders
- Contains `GPUPulsingMultiLight2d`

## GPUPulsingLights2dUniformSet
`struct GPUPulsingLights2dUniformSet`  
Shadows2DShader.h line 487 · Framework / Shaders

## GPUPulsingMultiLight2d
`struct GPUPulsingMultiLight2d`  
Shadows2DShader.h line 469 · Framework / Shaders
- Uses `Crayon`

## Light2DShader
`class Light2DShader : GLSLShader`  
Shadows2DShader.h line 21 · Framework / Shaders
- Uses `Crayon`

## Lights2DShader
`class Lights2DShader : GLSLShader`  
Shadows2DShader.h line 106 · Framework / Shaders
- Contains `GPULights2dUniformSet`
- References `GPUMultiLight2d`

## LightsNoColor2DShader
`class LightsNoColor2DShader : GLSLShader`  
Shadows2DShader.h line 367 · Framework / Shaders
- Contains `GPULights2dUniformSet`
- References `GPUNoColorMultiLight2d`

## LightsNoRadius2DShader
`class LightsNoRadius2DShader : GLSLShader`  
Shadows2DShader.h line 227 · Framework / Shaders
- Contains `GPULights2dUniformSet`
- References `GPUNoRadiusMultiLight2d`

## LightsPulsing2DShader
`class LightsPulsing2DShader : GLSLShader`  
Shadows2DShader.h line 495 · Framework / Shaders
- Contains `GPUPulsingLights2dUniformSet`
- References `GPUPulsingMultiLight2d`

## MultiShadow2DProfile
`class MultiShadow2DProfile : ListItem`  
Shadows2DShader.h line 876 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## MultiShadow2DProfileHandle
`class MultiShadow2DProfileHandle : ListItem`  
Shadows2DShader.h line 940 · Framework / Shaders
- References `MultiShadow2DProfile`

## MultiShadow2DProfileHandles
`class MultiShadow2DProfileHandles : LinkedList`  
Shadows2DShader.h line 940 · Framework / Shaders
- Holds a list of `MultiShadow2DProfileHandle`

## MultiShadow2DProfiles
`class MultiShadow2DProfiles : LinkedList`  
Shadows2DShader.h line 940 · Framework / Shaders
- Holds a list of `MultiShadow2DProfile`

## MultiShadow2DShader
`class MultiShadow2DShader : GLSLShader`  
Shadows2DShader.h line 945 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## Shadow2DProfile
`class Shadow2DProfile : ListItem`  
Shadows2DShader.h line 725 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## Shadow2DProfileHandle
`class Shadow2DProfileHandle : ListItem`  
Shadows2DShader.h line 749 · Framework / Shaders
- References `Shadow2DProfile`

## Shadow2DProfileHandles
`class Shadow2DProfileHandles : LinkedList`  
Shadows2DShader.h line 749 · Framework / Shaders
- Holds a list of `Shadow2DProfileHandle`

## Shadow2DProfiles
`class Shadow2DProfiles : LinkedList`  
Shadows2DShader.h line 749 · Framework / Shaders
- Holds a list of `Shadow2DProfile`

## Shadow2DShader
`class Shadow2DShader : GLSLShader`  
Shadows2DShader.h line 754 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## Shadows2DShader
`class Shadows2DShader : GLSLShader`  
Shadows2DShader.h line 621 · Framework / Shaders
- Uses `Crayon`

## ShockwaveShader
`class ShockwaveShader : GLSLShader`  
ShockwaveShader.h line 23 · Framework / Shaders

## SmoothShadows2dShader
`class SmoothShadows2dShader : GLSLShader`  
SmoothShadows2dShader.h line 21 · Framework / Shaders

## SniperLensShader
`class SniperLensShader : GLSLShader`  
SniperLensShader.h line 23 · Framework / Shaders

## AccretionProfile
`class AccretionProfile : ListItem`  
SpaceShaders.h line 1157 · Framework / Shaders
- Uses `Cartesiand`, `GLImage`

## AccretionProfileHandle
`class AccretionProfileHandle : ListItem`  
SpaceShaders.h line 1197 · Framework / Shaders
- References `AccretionProfile`

## AccretionProfileHandles
`class AccretionProfileHandles : LinkedList`  
SpaceShaders.h line 1197 · Framework / Shaders
- Holds a list of `AccretionProfileHandle`

## AccretionProfiles
`class AccretionProfiles : LinkedList`  
SpaceShaders.h line 1197 · Framework / Shaders
- Holds a list of `AccretionProfile`

## AccretionShader
`class AccretionShader : GLSLShader`  
SpaceShaders.h line 1203 · Framework / Shaders
- Uses `Cartesiand`

## AtmosphericPlanetProfile
`class AtmosphericPlanetProfile : ListItem`  
SpaceShaders.h line 1609 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## AtmosphericPlanetProfileHandle
`class AtmosphericPlanetProfileHandle : ListItem`  
SpaceShaders.h line 1706 · Framework / Shaders
- References `AtmosphericPlanetProfile`

## AtmosphericPlanetProfileHandles
`class AtmosphericPlanetProfileHandles : LinkedList`  
SpaceShaders.h line 1706 · Framework / Shaders
- Holds a list of `AtmosphericPlanetProfileHandle`

## AtmosphericPlanetProfiles
`class AtmosphericPlanetProfiles : LinkedList`  
SpaceShaders.h line 1706 · Framework / Shaders
- Holds a list of `AtmosphericPlanetProfile`

## AtmosphericPlanetShader
`class AtmosphericPlanetShader : GLSLShader`  
SpaceShaders.h line 1711 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## BlackHoleProfile
`class BlackHoleProfile : ListItem`  
SpaceShaders.h line 1260 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## BlackHoleProfileHandle
`class BlackHoleProfileHandle : ListItem`  
SpaceShaders.h line 1311 · Framework / Shaders
- References `BlackHoleProfile`

## BlackHoleProfileHandles
`class BlackHoleProfileHandles : LinkedList`  
SpaceShaders.h line 1311 · Framework / Shaders
- Holds a list of `BlackHoleProfileHandle`

## BlackHoleProfiles
`class BlackHoleProfiles : LinkedList`  
SpaceShaders.h line 1311 · Framework / Shaders
- Holds a list of `BlackHoleProfile`

## BlackHoleShader
`class BlackHoleShader : GLSLShader`  
SpaceShaders.h line 1317 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## ClassicPlanetProfile
`class ClassicPlanetProfile : ListItem`  
SpaceShaders.h line 2932 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## ClassicPlanetProfileHandle
`class ClassicPlanetProfileHandle : ListItem`  
SpaceShaders.h line 3050 · Framework / Shaders
- References `ClassicPlanetProfile`

## ClassicPlanetProfileHandles
`class ClassicPlanetProfileHandles : LinkedList`  
SpaceShaders.h line 3050 · Framework / Shaders
- Holds a list of `ClassicPlanetProfileHandle`

## ClassicPlanetProfiles
`class ClassicPlanetProfiles : LinkedList`  
SpaceShaders.h line 3050 · Framework / Shaders
- Holds a list of `ClassicPlanetProfile`

## ClassicPlanetShader
`class ClassicPlanetShader : GLSLShader`  
SpaceShaders.h line 3056 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## Earthlike2Profile
`class Earthlike2Profile : ListItem`  
SpaceShaders.h line 1801 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## Earthlike2ProfileHandle
`class Earthlike2ProfileHandle : ListItem`  
SpaceShaders.h line 1960 · Framework / Shaders
- References `Earthlike2Profile`

## Earthlike2ProfileHandles
`class Earthlike2ProfileHandles : LinkedList`  
SpaceShaders.h line 1960 · Framework / Shaders
- Holds a list of `Earthlike2ProfileHandle`

## Earthlike2Profiles
`class Earthlike2Profiles : LinkedList`  
SpaceShaders.h line 1960 · Framework / Shaders
- Holds a list of `Earthlike2Profile`

## Earthlike2Shader
`class Earthlike2Shader : GLSLShader`  
SpaceShaders.h line 1966 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## EarthlikeProfile
`class EarthlikeProfile : ListItem`  
SpaceShaders.h line 970 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## EarthlikeProfileHandle
`class EarthlikeProfileHandle : ListItem`  
SpaceShaders.h line 1066 · Framework / Shaders
- References `EarthlikeProfile`

## EarthlikeProfileHandles
`class EarthlikeProfileHandles : LinkedList`  
SpaceShaders.h line 1066 · Framework / Shaders
- Holds a list of `EarthlikeProfileHandle`

## EarthlikeProfiles
`class EarthlikeProfiles : LinkedList`  
SpaceShaders.h line 1066 · Framework / Shaders
- Holds a list of `EarthlikeProfile`

## EarthlikeShader
`class EarthlikeShader : GLSLShader`  
SpaceShaders.h line 1072 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## ElectroCloudsProfile
`class ElectroCloudsProfile : ListItem`  
SpaceShaders.h line 318 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## ElectroCloudsProfileHandle
`class ElectroCloudsProfileHandle : ListItem`  
SpaceShaders.h line 371 · Framework / Shaders
- References `ElectroCloudsProfile`

## ElectroCloudsProfileHandles
`class ElectroCloudsProfileHandles : LinkedList`  
SpaceShaders.h line 371 · Framework / Shaders
- Holds a list of `ElectroCloudsProfileHandle`

## ElectroCloudsProfiles
`class ElectroCloudsProfiles : LinkedList`  
SpaceShaders.h line 371 · Framework / Shaders
- Holds a list of `ElectroCloudsProfile`

## ElectroCloudsShader
`class ElectroCloudsShader : GLSLShader`  
SpaceShaders.h line 377 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## ElectronCloudsProfile
`class ElectronCloudsProfile : ListItem`  
SpaceShaders.h line 2708 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## ElectronCloudsProfileHandle
`class ElectronCloudsProfileHandle : ListItem`  
SpaceShaders.h line 2836 · Framework / Shaders
- References `ElectronCloudsProfile`

## ElectronCloudsProfileHandles
`class ElectronCloudsProfileHandles : LinkedList`  
SpaceShaders.h line 2836 · Framework / Shaders
- Holds a list of `ElectronCloudsProfileHandle`

## ElectronCloudsProfiles
`class ElectronCloudsProfiles : LinkedList`  
SpaceShaders.h line 2836 · Framework / Shaders
- Holds a list of `ElectronCloudsProfile`

## ElectronCloudsShader
`class ElectronCloudsShader : GLSLShader`  
SpaceShaders.h line 2841 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## ElectroPlanetProfile
`class ElectroPlanetProfile : ListItem`  
SpaceShaders.h line 1494 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## ElectroPlanetProfileHandle
`class ElectroPlanetProfileHandle : ListItem`  
SpaceShaders.h line 1542 · Framework / Shaders
- References `ElectroPlanetProfile`

## ElectroPlanetProfileHandles
`class ElectroPlanetProfileHandles : LinkedList`  
SpaceShaders.h line 1542 · Framework / Shaders
- Holds a list of `ElectroPlanetProfileHandle`

## ElectroPlanetProfiles
`class ElectroPlanetProfiles : LinkedList`  
SpaceShaders.h line 1542 · Framework / Shaders
- Holds a list of `ElectroPlanetProfile`

## ElectroPlanetShader
`class ElectroPlanetShader : GLSLShader`  
SpaceShaders.h line 1547 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## EmissionCloudsProfile
`class EmissionCloudsProfile : ListItem`  
SpaceShaders.h line 220 · Framework / Shaders
- Uses `Cartesiand`, `GLImage`

## EmissionCloudsProfileHandle
`class EmissionCloudsProfileHandle : ListItem`  
SpaceShaders.h line 251 · Framework / Shaders
- References `EmissionCloudsProfile`

## EmissionCloudsProfileHandles
`class EmissionCloudsProfileHandles : LinkedList`  
SpaceShaders.h line 251 · Framework / Shaders
- Holds a list of `EmissionCloudsProfileHandle`

## EmissionCloudsProfiles
`class EmissionCloudsProfiles : LinkedList`  
SpaceShaders.h line 251 · Framework / Shaders
- Holds a list of `EmissionCloudsProfile`

## EmissionCloudsShader
`class EmissionCloudsShader : GLSLShader`  
SpaceShaders.h line 257 · Framework / Shaders
- Uses `Cartesiand`

## FlaringStarProfile
`class FlaringStarProfile : ListItem`  
SpaceShaders.h line 2475 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## FlaringStarProfileHandle
`class FlaringStarProfileHandle : ListItem`  
SpaceShaders.h line 2603 · Framework / Shaders
- References `FlaringStarProfile`

## FlaringStarProfileHandles
`class FlaringStarProfileHandles : LinkedList`  
SpaceShaders.h line 2603 · Framework / Shaders
- Holds a list of `FlaringStarProfileHandle`

## FlaringStarProfiles
`class FlaringStarProfiles : LinkedList`  
SpaceShaders.h line 2603 · Framework / Shaders
- Holds a list of `FlaringStarProfile`

## FlaringStarShader
`class FlaringStarShader : GLSLShader`  
SpaceShaders.h line 2609 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## LunarPlanetProfile
`class LunarPlanetProfile : ListItem`  
SpaceShaders.h line 2287 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## LunarPlanetProfileHandle
`class LunarPlanetProfileHandle : ListItem`  
SpaceShaders.h line 2383 · Framework / Shaders
- References `LunarPlanetProfile`

## LunarPlanetProfileHandles
`class LunarPlanetProfileHandles : LinkedList`  
SpaceShaders.h line 2383 · Framework / Shaders
- Holds a list of `LunarPlanetProfileHandle`

## LunarPlanetProfiles
`class LunarPlanetProfiles : LinkedList`  
SpaceShaders.h line 2383 · Framework / Shaders
- Holds a list of `LunarPlanetProfile`

## LunarPlanetShader
`class LunarPlanetShader : GLSLShader`  
SpaceShaders.h line 2389 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## NebulazProfile
`class NebulazProfile : ListItem`  
SpaceShaders.h line 435 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## NebulazProfileHandle
`class NebulazProfileHandle : ListItem`  
SpaceShaders.h line 510 · Framework / Shaders
- References `NebulazProfile`

## NebulazProfileHandles
`class NebulazProfileHandles : LinkedList`  
SpaceShaders.h line 510 · Framework / Shaders
- Holds a list of `NebulazProfileHandle`

## NebulazProfiles
`class NebulazProfiles : LinkedList`  
SpaceShaders.h line 510 · Framework / Shaders
- Holds a list of `NebulazProfile`

## NebulazShader
`class NebulazShader : GLSLShader`  
SpaceShaders.h line 516 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## RingedJovian2Profile
`class RingedJovian2Profile : ListItem`  
SpaceShaders.h line 2070 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## RingedJovian2ProfileHandle
`class RingedJovian2ProfileHandle : ListItem`  
SpaceShaders.h line 2184 · Framework / Shaders
- References `RingedJovian2Profile`

## RingedJovian2ProfileHandles
`class RingedJovian2ProfileHandles : LinkedList`  
SpaceShaders.h line 2184 · Framework / Shaders
- Holds a list of `RingedJovian2ProfileHandle`

## RingedJovian2Profiles
`class RingedJovian2Profiles : LinkedList`  
SpaceShaders.h line 2184 · Framework / Shaders
- Holds a list of `RingedJovian2Profile`

## RingedJovian2Shader
`class RingedJovian2Shader : GLSLShader`  
SpaceShaders.h line 2190 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## RingedJovianProfile
`class RingedJovianProfile : ListItem`  
SpaceShaders.h line 1382 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## RingedJovianProfileHandle
`class RingedJovianProfileHandle : ListItem`  
SpaceShaders.h line 1432 · Framework / Shaders
- References `RingedJovianProfile`

## RingedJovianProfileHandles
`class RingedJovianProfileHandles : LinkedList`  
SpaceShaders.h line 1432 · Framework / Shaders
- Holds a list of `RingedJovianProfileHandle`

## RingedJovianProfiles
`class RingedJovianProfiles : LinkedList`  
SpaceShaders.h line 1432 · Framework / Shaders
- Holds a list of `RingedJovianProfile`

## RingedJovianShader
`class RingedJovianShader : GLSLShader`  
SpaceShaders.h line 1438 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## TexturedPlanetProfile
`class TexturedPlanetProfile : ListItem`  
SpaceShaders.h line 825 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## TexturedPlanetProfileHandle
`class TexturedPlanetProfileHandle : ListItem`  
SpaceShaders.h line 892 · Framework / Shaders
- References `TexturedPlanetProfile`

## TexturedPlanetProfileHandles
`class TexturedPlanetProfileHandles : LinkedList`  
SpaceShaders.h line 892 · Framework / Shaders
- Holds a list of `TexturedPlanetProfileHandle`

## TexturedPlanetProfiles
`class TexturedPlanetProfiles : LinkedList`  
SpaceShaders.h line 892 · Framework / Shaders
- Holds a list of `TexturedPlanetProfile`

## TexturedPlanetShader
`class TexturedPlanetShader : GLSLShader`  
SpaceShaders.h line 898 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## ToonTroidProfile
`class ToonTroidProfile : ListItem`  
SpaceShaders.h line 598 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## ToonTroidProfileHandle
`class ToonTroidProfileHandle : ListItem`  
SpaceShaders.h line 721 · Framework / Shaders
- References `ToonTroidProfile`

## ToonTroidProfileHandles
`class ToonTroidProfileHandles : LinkedList`  
SpaceShaders.h line 721 · Framework / Shaders
- Holds a list of `ToonTroidProfileHandle`

## ToonTroidProfiles
`class ToonTroidProfiles : LinkedList`  
SpaceShaders.h line 721 · Framework / Shaders
- Holds a list of `ToonTroidProfile`

## ToonTroidShader
`class ToonTroidShader : GLSLShader`  
SpaceShaders.h line 727 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## WaterAndGroundProfile
`class WaterAndGroundProfile : ListItem`  
SpaceShaders.h line 44 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`, `GLImage`

## WaterAndGroundProfileHandle
`class WaterAndGroundProfileHandle : ListItem`  
SpaceShaders.h line 118 · Framework / Shaders
- References `WaterAndGroundProfile`

## WaterAndGroundProfileHandles
`class WaterAndGroundProfileHandles : LinkedList`  
SpaceShaders.h line 118 · Framework / Shaders
- Holds a list of `WaterAndGroundProfileHandle`

## WaterAndGroundProfiles
`class WaterAndGroundProfiles : LinkedList`  
SpaceShaders.h line 118 · Framework / Shaders
- Holds a list of `WaterAndGroundProfile`

## WaterAndGroundShader
`class WaterAndGroundShader : GLSLShader`  
SpaceShaders.h line 124 · Framework / Shaders
- Uses `Cartesiand`, `Crayon`

## SpherizeShader
`class SpherizeShader : GLSLShader`  
SpherizeShader.h line 24 · Framework / Shaders

## SpherizeShader2
`class SpherizeShader2 : GLSLShader`  
SpherizeShader.h line 200 · Framework / Shaders

## SpherizeShader2Test
`class SpherizeShader2Test : GLWindow`  
SpherizeShaderTest.h line 21 · Framework / Shaders
- Uses `GLImage`

## StarNest2Shader
`class StarNest2Shader : GLSLShader`  
StarNestShader.h line 72 · Framework / Shaders
- Uses `Vertex`

## StarNestShader
`class StarNestShader : GLSLShader`  
StarNestShader.h line 30 · Framework / Shaders
- Uses `Vertex`

## StarNestSimple2Shader
`class StarNestSimple2Shader : GLSLShader`  
StarNestShader.h line 150 · Framework / Shaders
- Uses `Vertex`

## StarNestSimpleShader
`class StarNestSimpleShader : GLSLShader`  
StarNestShader.h line 114 · Framework / Shaders
- Uses `Vertex`

## Stencil2Shader
`class Stencil2Shader : GLSLShader`  
StencilShader.h line 106 · Framework / Shaders

## Stencil3Shader
`class Stencil3Shader : GLSLShader`  
StencilShader.h line 189 · Framework / Shaders

## Stencil4Shader
`class Stencil4Shader : GLSLShader`  
StencilShader.h line 277 · Framework / Shaders

## StencilAdd2Shader
`class StencilAdd2Shader : GLSLShader`  
StencilShader.h line 457 · Framework / Shaders
- Uses `Crayon`

## StencilAdd3Shader
`class StencilAdd3Shader : GLSLShader`  
StencilShader.h line 546 · Framework / Shaders
- Uses `Crayon`

## StencilAdd4Shader
`class StencilAdd4Shader : GLSLShader`  
StencilShader.h line 640 · Framework / Shaders
- Uses `Crayon`

## StencilAddShader
`class StencilAddShader : GLSLShader`  
StencilShader.h line 373 · Framework / Shaders
- Uses `Crayon`

## StencilAvg2Shader
`class StencilAvg2Shader : GLSLShader`  
StencilShader.h line 741 · Framework / Shaders
- Uses `Crayon`

## StencilAvg3Shader
`class StencilAvg3Shader : GLSLShader`  
StencilShader.h line 831 · Framework / Shaders
- Uses `Crayon`

## StencilAvg4Shader
`class StencilAvg4Shader : GLSLShader`  
StencilShader.h line 926 · Framework / Shaders
- Uses `Crayon`

## StencilMult2AlphaShader
`class StencilMult2AlphaShader : GLSLShader`  
StencilShader.h line 1313 · Framework / Shaders

## StencilMult2Shader
`class StencilMult2Shader : GLSLShader`  
StencilShader.h line 1027 · Framework / Shaders
- Uses `Crayon`

## StencilMult3Shader
`class StencilMult3Shader : GLSLShader`  
StencilShader.h line 1116 · Framework / Shaders
- Uses `Crayon`

## StencilMult4Shader
`class StencilMult4Shader : GLSLShader`  
StencilShader.h line 1211 · Framework / Shaders
- Uses `Crayon`

## StencilShader
`class StencilShader : GLSLShader`  
StencilShader.h line 28 · Framework / Shaders

## BumpShader
`class BumpShader`  
SurfaceShader.h line 421 · Framework / Shaders

## DiffuseNormalShader
`class DiffuseNormalShader`  
SurfaceShader.h line 886 · Framework / Shaders

## DiffuseSpecularNormalShader
`class DiffuseSpecularNormalShader : GLSLShader`  
SurfaceShader.h line 969 · Framework / Shaders

## DynamicParallaxOcclusion
`class DynamicParallaxOcclusion`  
SurfaceShader.h line 597 · Framework / Shaders

## NonGDam
`class NonGDam`  
SurfaceShader.h line 545 · Framework / Shaders

## NormalHeightShader
`class NormalHeightShader`  
SurfaceShader.h line 809 · Framework / Shaders

## NormalTangent
`class NormalTangent`  
SurfaceShader.h line 849 · Framework / Shaders

## PlasmaPixelShader
`class PlasmaPixelShader`  
SurfaceShader.h line 24 · Framework / Shaders

## SwirlShader
`class SwirlShader : GLSLShader`  
SwirlShader.h line 23 · Framework / Shaders

## TermShader
`class TermShader : GLSLShader`  
TermShader.h line 21 · Framework / Shaders

## TexShader
`class TexShader : GLSLShader`  
TexShader.h line 23 · Framework / Shaders

## TexTCShader
`class TexTCShader : GLSLShader`  
TexShader.h line 260 · Framework / Shaders
- Uses `Cartesiand`

## V2Shader
`class V2Shader : GLSLShader`  
TexShader.h line 116 · Framework / Shaders

## V3Shader
`class V3Shader : GLSLShader`  
TexShader.h line 161 · Framework / Shaders

## VCShader
`class VCShader : GLSLShader`  
TexShader.h line 206 · Framework / Shaders

## ThermalShader
`class ThermalShader : GLSLShader`  
ThermalShader.h line 23 · Framework / Shaders

## TileShader
`class TileShader : GLSLShader`  
TileShader.h line 23 · Framework / Shaders

## Tunnel2Shader
`class Tunnel2Shader : GLSLShader`  
Tunnel2Shader.h line 23 · Framework / Shaders

## TunnelShader
`class TunnelShader : GLSLShader`  
TunnelShader.h line 24 · Framework / Shaders

## OldTVProfile
`class OldTVProfile : ListItem`  
TVShader.h line 75 · Framework / Shaders

## OldTVProfileHandle
`class OldTVProfileHandle : ListItem`  
TVShader.h line 101 · Framework / Shaders
- References `OldTVProfile`

## OldTVProfileHandles
`class OldTVProfileHandles : LinkedList`  
TVShader.h line 101 · Framework / Shaders
- Holds a list of `OldTVProfileHandle`

## OldTVProfiles
`class OldTVProfiles : LinkedList`  
TVShader.h line 101 · Framework / Shaders
- Holds a list of `OldTVProfile`

## OldTVShader
`class OldTVShader : GLSLShader`  
TVShader.h line 106 · Framework / Shaders

## TVShader
`class TVShader : GLSLShader`  
TVShader.h line 27 · Framework / Shaders

## TweenBeam
`class TweenBeam : GLSLShader`  
TweenBeam.h line 25 · Framework / Shaders
- Uses `Crayon`

## TemperatureTestTest
`class TemperatureTestTest : GLWindow`  
TweenBeamProfile.h line 651 · Framework / Shaders
- Contains `TweenBeamProfile`

## TweenBeamProfile
`class TweenBeamProfile : ListItem`  
TweenBeamProfile.h line 263 · Framework / Shaders
- Uses `Crayon`, `GLImage`

## TweenBeamTest
`class TweenBeamTest : GLWindow`  
TweenBeamProfile.h line 25 · Framework / Shaders
- Uses `Crayon`, `GLImage`

## VortexShader
`class VortexShader : GLSLShader`  
VortexShader.h line 23 · Framework / Shaders

## WireframeShader
`class WireframeShader : GLSLShader`  
WireframeShader.h line 24 · Framework / Shaders
- Uses `Crayon`

## WorldShader
`class WorldShader : Material`  
WorldShader.h line 53 · Framework / Shaders
- Uses `Crayon`, `GLImage`, `Vertex`

## ColorGear (in Data and Color)
Defined in [[Canvases/Data and Color#ColorGear]] (ColorNetwork.h line 183).

## FBOColor (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColor]] (FBO.h line 1036).

## ForeverWrappingQuadLayers (in OpenGL)
Defined in [[Canvases/OpenGL#ForeverWrappingQuadLayers]] (ForeverWrappingQuadLayers.h line 67).

## gCamera (in 3D)
Defined in [[Canvases/3D#gCamera]] (Camera.h line 30).

## GLMaterial (in 3D)
Defined in [[Canvases/3D#GLMaterial]] (LookAtPerspective.h line 252).

## GLMCamera (in 3D)
Defined in [[Canvases/3D#GLMCamera]] (GLMCamera.h line 27).

## GLSLShader (in OpenGL)
Defined in [[Canvases/OpenGL#GLSLShader]] (GLSL2Shader.h line 27).

## GLWindow (in Core and Platform)
Defined in [[Canvases/Core and Platform#GLWindow]] (GLWindow.h line 48).

## ImmediateLight (in 3D)
Defined in [[Canvases/3D#ImmediateLight]] (LookAtPerspective.h line 193).

## Material (in 3D)
Defined in [[Canvases/3D#Material]] (Material.h line 83).

## Matrix3 (in 3D)
Defined in [[Canvases/3D#Matrix3]] (dhpowareMath.h line 769).

## Matrix4 (in 3D)
Defined in [[Canvases/3D#Matrix4]] (dhpowareMath.h line 1070).

## Quaternionf (in 3D)
Defined in [[Canvases/3D#Quaternionf]] (dhpowareMath.h line 1437).

## VBOStaticVNTTanBi (in OpenGL)
Defined in [[Canvases/OpenGL#VBOStaticVNTTanBi]] (VBO_VNTTanBi.h line 27).

## Vector3 (in 3D)
Defined in [[Canvases/3D#Vector3]] (dhpowareMath.h line 377).
