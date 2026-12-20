---
title: Subsystem Diagram
tags: [class-map, mermaid]
---

# Subsystem diagram

Each arrow means "uses": the number counts inheritance and data-member links from classes in one subsystem to classes in the other. Arrows under 40 links are left out to keep the picture readable; [[Home]] shows every pair of 3 or more on its canvas.

```mermaid
flowchart TB
  subgraph Foundation["Foundation"]
    S0["Core and Platform<br/>251 classes"]
    S1["Data and Color<br/>126 classes"]
  end
  style Foundation fill:none,stroke:#8b949e,stroke-width:2px
  subgraph Rendering["Rendering"]
    S2["OpenGL<br/>137 classes"]
    S3["Shaders<br/>328 classes"]
    S4["Lighting and Particles<br/>87 classes"]
    S5["Fonts<br/>96 classes"]
  end
  style Rendering fill:none,stroke:#58a6ff,stroke-width:2px
  subgraph Worlds_and_simulation["Worlds and simulation"]
    S6["2D<br/>341 classes"]
    S7["3D<br/>273 classes"]
    S8["Physics<br/>135 classes"]
    S9["Proce55 Processes<br/>194 classes"]
  end
  style Worlds_and_simulation fill:none,stroke:#45c4b0,stroke-width:2px
  subgraph Interaction["Interaction"]
    S10["Interface and GUI<br/>100 classes"]
    S11["Audio<br/>54 classes"]
    S12["Language and Scripting<br/>220 classes"]
  end
  style Interaction fill:none,stroke:#da70d6,stroke-width:2px
  subgraph Product["Product"]
    S13["Application and Game<br/>100 classes"]
    S14["Examples and Tests<br/>82 classes"]
  end
  style Product fill:none,stroke:#ffa657,stroke-width:2px
  subgraph Outside_the_build["Outside the build"]
    S15["Lost and Found<br/>37 classes"]
    S16["Not In Project<br/>347 classes"]
  end
  style Outside_the_build fill:none,stroke:#e8604c,stroke-width:2px
  S3 -->|225| S2
  S9 -->|132| S2
  S6 -->|105| S7
  S9 -->|95| S1
  S3 -->|92| S7
  S6 -->|90| S2
  S9 -->|90| S7
  S14 -->|83| S7
  S3 -->|83| S1
  S16 -->|80| S2
  S16 -->|78| S7
  S6 -->|77| S1
  S12 -->|72| S9
  S14 -->|71| S0
  S16 -->|63| S9
  S16 -->|57| S1
  S7 -->|51| S2
  S16 -->|41| S0
```

## Detail

| From | To | Links |
| --- | --- | ---: |
| Shaders | OpenGL | 225 |
| Proce55 Processes | OpenGL | 132 |
| 2D | 3D | 105 |
| Proce55 Processes | Data and Color | 95 |
| Shaders | 3D | 92 |
| 2D | OpenGL | 90 |
| Proce55 Processes | 3D | 90 |
| Examples and Tests | 3D | 83 |
| Shaders | Data and Color | 83 |
| Not In Project | OpenGL | 80 |
| Not In Project | 3D | 78 |
| 2D | Data and Color | 77 |
| Language and Scripting | Proce55 Processes | 72 |
| Examples and Tests | Core and Platform | 71 |
| Not In Project | Proce55 Processes | 63 |
| Not In Project | Data and Color | 57 |
| 3D | OpenGL | 51 |
| Not In Project | Core and Platform | 41 |
| Interface and GUI | 3D | 39 |
| 3D | Data and Color | 36 |
| Examples and Tests | OpenGL | 36 |
| OpenGL | 3D | 34 |
| 2D | Language and Scripting | 31 |
| Lighting and Particles | 3D | 31 |
| Proce55 Processes | Core and Platform | 31 |
| 2D | Core and Platform | 29 |
| Application and Game | Proce55 Processes | 28 |
| Interface and GUI | OpenGL | 28 |
| Application and Game | 3D | 27 |
| Application and Game | OpenGL | 26 |
| Interface and GUI | Core and Platform | 24 |
| 3D | Core and Platform | 23 |
| Fonts | 3D | 23 |
| Examples and Tests | 2D | 23 |
| Proce55 Processes | 2D | 23 |
| Not In Project | 2D | 21 |
| Application and Game | Core and Platform | 18 |
| Language and Scripting | Data and Color | 18 |
| Not In Project | Application and Game | 18 |
| Lighting and Particles | Data and Color | 18 |
| Not In Project | Shaders | 17 |
| Application and Game | Data and Color | 16 |
| Lighting and Particles | OpenGL | 16 |
| Interface and GUI | Data and Color | 15 |
| Application and Game | Shaders | 13 |
| Physics | 3D | 12 |
| Interface and GUI | Fonts | 12 |
| 2D | Proce55 Processes | 11 |
| Interface and GUI | Proce55 Processes | 11 |
| Lighting and Particles | Core and Platform | 11 |
| Core and Platform | Data and Color | 11 |
| OpenGL | Data and Color | 11 |
| Language and Scripting | 3D | 11 |
| Proce55 Processes | Fonts | 11 |
| Examples and Tests | Proce55 Processes | 10 |
| Interface and GUI | 2D | 10 |
| Core and Platform | OpenGL | 10 |
| Language and Scripting | OpenGL | 9 |
| Not In Project | Lighting and Particles | 8 |
| Application and Game | Physics | 8 |
| Lighting and Particles | Shaders | 8 |
| Fonts | OpenGL | 7 |
| OpenGL | 2D | 7 |
| Lighting and Particles | Physics | 7 |
| Core and Platform | 3D | 7 |
| Data and Color | Core and Platform | 6 |
| Lost and Found | Core and Platform | 6 |
| Lost and Found | Proce55 Processes | 6 |
| Core and Platform | Shaders | 6 |
| Shaders | Core and Platform | 5 |
| Fonts | Data and Color | 5 |
| Physics | Lighting and Particles | 5 |
| Lost and Found | Data and Color | 5 |
| Core and Platform | Interface and GUI | 5 |
| Examples and Tests | Data and Color | 5 |
| Application and Game | 2D | 5 |
| 2D | Not In Project | 5 |
| Examples and Tests | Shaders | 5 |
| Fonts | Core and Platform | 4 |
| OpenGL | Core and Platform | 4 |
| 2D | Lighting and Particles | 4 |
| Core and Platform | 2D | 4 |
| Physics | Data and Color | 4 |
| 2D | Physics | 4 |
| Data and Color | 3D | 4 |
| Physics | Core and Platform | 3 |
| Physics | Not In Project | 3 |
| Language and Scripting | Core and Platform | 3 |
| Core and Platform | Proce55 Processes | 3 |
| Not In Project | Interface and GUI | 3 |
| Physics | OpenGL | 3 |
| Examples and Tests | Fonts | 3 |
| OpenGL | Lighting and Particles | 3 |
| Proce55 Processes | Audio | 3 |
| Application and Game | Interface and GUI | 2 |
| Lighting and Particles | Proce55 Processes | 2 |
| 3D | 2D | 2 |
| Not In Project | Fonts | 2 |
| Data and Color | 2D | 2 |
| Data and Color | OpenGL | 2 |
| 2D | Fonts | 2 |
| OpenGL | Proce55 Processes | 2 |
| Lost and Found | OpenGL | 2 |
| Interface and GUI | Not In Project | 2 |
| Proce55 Processes | Physics | 2 |
| Lighting and Particles | 2D | 2 |
| Examples and Tests | Application and Game | 2 |
| Examples and Tests | Lighting and Particles | 2 |
| Language and Scripting | Fonts | 2 |
| Fonts | 2D | 1 |
| Data and Color | Physics | 1 |
| Core and Platform | Audio | 1 |
| Not In Project | Physics | 1 |
| Physics | 2D | 1 |
| 3D | Proce55 Processes | 1 |
| Lighting and Particles | Not In Project | 1 |
| Application and Game | Not In Project | 1 |
| 3D | Lighting and Particles | 1 |
| 3D | Shaders | 1 |
| Examples and Tests | Interface and GUI | 1 |
| Proce55 Processes | Lighting and Particles | 1 |
| OpenGL | Interface and GUI | 1 |