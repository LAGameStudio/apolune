/***********************************************************************************************
 * ALURE64: the subset of the ALURE 1.2 streaming API that Audio.h uses, rebuilt on libsndfile *
 * and OpenAL so that 64-bit builds do not need ALURE32.dll (ALURE 1.x was never released for *
 * x64 and is no longer maintained).                                                           *
 ***********************************************************************************************
 * This file is distributed under the Revised BSD License, also known as the "New" BSD License *
 * See the text of the "New BSD License" for rules about using this file in your project.      *
 ***********************************************************************************************
 * Copyright (c) 2026 Herbert Elwood Gilliland III ; All rights reserved.                      *
 ***********************************************************************************************/
// Only the functions Audio.h calls are provided, with ALURE 1.2's signatures and behaviour:
//  alureCreateStreamFromFile, alureBufferDataFromStream, alureRewindStream, alureDestroyStream,
//  alurePlaySourceStream, alureUpdate, alureStopSource, alurePauseSource, alureResumeSource,
//  alureGetErrorString, alureShutdownDevice.
// Streams decode with libsndfile (WAV, AIFF, FLAC, Ogg/Vorbis, Opus, MP3 with libsndfile 1.1+)
// into 16-bit PCM.  As in ALURE, alureUpdate() must be called regularly (ALSoundManager does
// so every frame) to refill the buffers of playing streams.
#pragma once

#include <al.h>
#include <alc.h>
#include <sndfile.h>
#include <vector>
#include <string.h>
#include <string>

#define ALURE64 1

struct alureStream {
 SNDFILE *file;
 SF_INFO info;
 ALenum format;
 ALsizei chunkFrames;       // frames decoded into each buffer
 std::vector<short> pcm;    // decode scratch space
 alureStream() { file=NULL; memset(&info,0,sizeof(info)); format=0; chunkFrames=0; }
};

// One playing stream started by alurePlaySourceStream.
struct alure64Player {
 ALuint source;
 alureStream *stream;
 std::vector<ALuint> buffers;
 ALsizei loopsLeft;         // -1 loops forever, as in ALURE
 bool finished;             // the decoder has reached the end (with no loops left)
 void (*eos_callback)(void *userdata, ALuint source);
 void *userdata;
};

inline std::string &alure64Error() { static std::string e("No error"); return e; }
inline std::vector<alure64Player> &alure64Players() { static std::vector<alure64Player> p; return p; }

inline const ALchar *alureGetErrorString(void) { return alure64Error().c_str(); }

// Decodes the next chunk into buffer b.  Returns false at the end of the stream.
inline bool alure64Fill( alureStream *s, ALuint b ) {
 if ( !s || !s->file ) return false;
 size_t want=(size_t)s->chunkFrames*(size_t)s->info.channels;
 if ( s->pcm.size() < want ) s->pcm.resize(want);
 sf_count_t got=sf_readf_short(s->file,s->pcm.data(),(sf_count_t)s->chunkFrames);
 if ( got <= 0 ) return false;
 alBufferData(b,s->format,s->pcm.data(),(ALsizei)(got*s->info.channels*(sf_count_t)sizeof(short)),(ALsizei)s->info.samplerate);
 return true;
}

inline ALsizei alureBufferDataFromStream( alureStream *stream, ALsizei numBufs, ALuint *bufs ) {
 if ( !stream || !bufs ) { alure64Error()="Invalid stream or buffer pointer"; return -1; }
 ALsizei filled=0;
 for ( ALsizei i=0; i<numBufs; i++ ) { if ( !alure64Fill(stream,bufs[i]) ) break; filled++; }
 return filled;
}

inline alureStream *alureCreateStreamFromFile( const ALchar *fname, ALsizei chunkLength, ALsizei numBufs, ALuint *bufs ) {
 alureStream *s=new alureStream;
 s->file=sf_open((const char *)fname,SFM_READ,&s->info);
 if ( !s->file ) { alure64Error()=std::string("Could not open ")+(const char *)fname+": "+sf_strerror(NULL); delete s; return NULL; }
 if ( s->info.channels == 1 ) s->format=AL_FORMAT_MONO16;
 else if ( s->info.channels == 2 ) s->format=AL_FORMAT_STEREO16;
 else { alure64Error()=std::string("Unsupported channel count in ")+(const char *)fname; sf_close(s->file); delete s; return NULL; }
 int frameBytes=s->info.channels*(int)sizeof(short);
 s->chunkFrames=(chunkLength > frameBytes ? chunkLength : 16384)/frameBytes; // chunkLength is in bytes, as in ALURE
 if ( numBufs > 0 && bufs ) {
  alGenBuffers(numBufs,bufs);
  if ( alureBufferDataFromStream(s,numBufs,bufs) < 1 ) { alure64Error()="Stream contains no data"; alDeleteBuffers(numBufs,bufs); sf_close(s->file); delete s; return NULL; }
 }
 return s;
}

inline ALboolean alureRewindStream( alureStream *stream ) {
 if ( !stream || !stream->file ) return AL_FALSE;
 return sf_seek(stream->file,0,SEEK_SET) >= 0 ? AL_TRUE : AL_FALSE;
}

// Removes and frees the player for a source.  Returns false if the source was not streaming.
inline bool alure64Release( ALuint source, bool runCallback ) {
 std::vector<alure64Player> &players=alure64Players();
 for ( size_t i=0; i<players.size(); i++ ) if ( players[i].source == source ) {
  alure64Player p=players[i];
  players.erase(players.begin()+i);
  alSourceStop(p.source);
  alSourcei(p.source,AL_BUFFER,0); // unqueues everything
  if ( p.buffers.size() > 0 ) alDeleteBuffers((ALsizei)p.buffers.size(),p.buffers.data());
  if ( runCallback && p.eos_callback ) p.eos_callback(p.userdata,p.source);
  return true;
 }
 return false;
}

inline ALboolean alureDestroyStream( alureStream *stream, ALsizei numBufs, ALuint *bufs ) {
 if ( !stream ) return AL_FALSE;
 std::vector<alure64Player> &players=alure64Players();
 for ( size_t i=0; i<players.size(); i++ ) if ( players[i].stream == stream ) { alure64Release(players[i].source,false); i=(size_t)-1; }
 if ( numBufs > 0 && bufs ) alDeleteBuffers(numBufs,bufs);
 if ( stream->file ) sf_close(stream->file);
 delete stream;
 return AL_TRUE;
}

inline ALboolean alurePlaySourceStream( ALuint source, alureStream *stream, ALsizei numBufs, ALsizei loopcount, void (*eos_callback)(void *userdata, ALuint source), void *userdata ) {
 if ( !stream || numBufs < 2 ) { alure64Error()="Invalid stream or too few buffers"; return AL_FALSE; }
 alure64Release(source,false);
 alure64Player p;
 p.source=source; p.stream=stream; p.loopsLeft=loopcount; p.finished=false;
 p.eos_callback=eos_callback; p.userdata=userdata;
 p.buffers.resize((size_t)numBufs);
 alGenBuffers(numBufs,p.buffers.data());
 ALsizei queued=0;
 for ( ALsizei i=0; i<numBufs; i++ ) {
  bool ok=alure64Fill(stream,p.buffers[i]);
  if ( !ok && p.loopsLeft != 0 ) { if ( p.loopsLeft > 0 ) p.loopsLeft--; alureRewindStream(stream); ok=alure64Fill(stream,p.buffers[i]); }
  if ( !ok ) { p.finished=true; break; }
  queued++;
 }
 if ( queued == 0 ) { alDeleteBuffers(numBufs,p.buffers.data()); alure64Error()="Stream contains no data"; return AL_FALSE; }
 alSourcei(source,AL_BUFFER,0);
 alSourcei(source,AL_LOOPING,AL_FALSE);
 alSourceQueueBuffers(source,queued,p.buffers.data());
 alSourcePlay(source);
 alure64Players().push_back(p);
 return AL_TRUE;
}

inline void alureUpdate(void) {
 std::vector<alure64Player> &players=alure64Players();
 for ( size_t i=0; i<players.size(); i++ ) {
  alure64Player &p=players[i];
  ALint processed=0, queued=0, state=0;
  alGetSourcei(p.source,AL_BUFFERS_PROCESSED,&processed);
  while ( processed-- > 0 ) {
   ALuint b=0;
   alSourceUnqueueBuffers(p.source,1,&b);
   if ( p.finished ) continue;
   bool ok=alure64Fill(p.stream,b);
   if ( !ok && p.loopsLeft != 0 ) { if ( p.loopsLeft > 0 ) p.loopsLeft--; alureRewindStream(p.stream); ok=alure64Fill(p.stream,b); }
   if ( ok ) alSourceQueueBuffers(p.source,1,&b); else p.finished=true;
  }
  alGetSourcei(p.source,AL_BUFFERS_QUEUED,&queued);
  alGetSourcei(p.source,AL_SOURCE_STATE,&state);
  if ( queued == 0 ) { alure64Release(p.source,true); i--; continue; } // end of stream
  if ( state == AL_STOPPED ) alSourcePlay(p.source); // starved between updates: carry on
 }
}

inline ALboolean alureStopSource( ALuint source, ALboolean run_callback ) {
 if ( !alure64Release(source,run_callback == AL_TRUE) ) alSourceStop(source);
 return AL_TRUE;
}

inline ALboolean alurePauseSource( ALuint source ) { alSourcePause(source); return AL_TRUE; }
inline ALboolean alureResumeSource( ALuint source ) { alSourcePlay(source); return AL_TRUE; }

// As in ALURE: stops streams, then destroys the current context and closes its device.
inline ALboolean alureShutdownDevice(void) {
 std::vector<alure64Player> &players=alure64Players();
 while ( players.size() > 0 ) alure64Release(players[0].source,false);
 ALCcontext *ctx=alcGetCurrentContext();
 if ( !ctx ) { alure64Error()="No current context"; return AL_FALSE; }
 ALCdevice *dev=alcGetContextsDevice(ctx);
 alcMakeContextCurrent(NULL);
 alcDestroyContext(ctx);
 if ( dev ) alcCloseDevice(dev);
 return AL_TRUE;
}
