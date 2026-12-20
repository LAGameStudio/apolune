# 64-bit dependencies

The x64 configurations of `Apolune.vcxproj` search `libdeps\x64\include` and `libdeps\x64\lib` before the shared `libdeps\include`. The DLLs the 64-bit `Apolune.exe` needs at run time are in `DLLs\64-bit`; copy them beside the executable (or put that folder on `PATH`).

Built on 19 December 2026 with vcpkg (triplet `x64-windows`, MSVC v145):

```
vcpkg install openal-soft libsndfile freetype pthreads --triplet x64-windows
```

| Library | Version | Replaces (32-bit) | Files here |
| --- | --- | --- | --- |
| OpenAL Soft | 1.25.2 | `OpenAL32.lib` | `lib/OpenAL32.lib`; headers come from `libdeps/include` (OpenAL 1.1 API) |
| libsndfile | 1.2.2 (with FLAC, Ogg, Vorbis, Opus, mpg123, LAME) | `libsndfile-1.lib` | `include/sndfile.h(h)`, `lib/sndfile.lib` |
| FreeType | 2.15.0 (with zlib, bzip2, libpng, Brotli) | `freetype6.lib` | `include/freetype`, `include/ft2build.h`, `lib/freetype.lib` |
| pthreads4w | 3.0.0 | `pthreadVC2.lib` | `include/pthread.h`, `sched.h`, `semaphore.h`, `_ptw32.h`, `lib/pthreadVC3.lib` |
| Steamworks | (from `libdeps/lib`) | `steam_api.lib` | `lib/steam_api64.lib` |

Not needed for x64:

* **ALURE** has no 64-bit build. `Apolune/ALURE64.h` provides the ALURE calls `Audio.h` uses, on libsndfile and OpenAL.
* **FFmpeg 0.8** (`avcodec-53`) has no 64-bit build. `VideoStream.cpp` and `VideoTexture.cpp` use its API and are excluded from x64 builds; nothing in the engine calls them.
* **XInput**: x64 links the Windows SDK's `xinput.lib` (XInput 1.4, part of Windows 8 and later).

The licence of each library is in `licenses/`.
