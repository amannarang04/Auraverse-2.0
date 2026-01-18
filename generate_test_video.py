from moviepy.editor import ColorClip, TextClip, CompositeVideoClip, AudioFileClip, AudioClip
import numpy as np
import os

# Create a 3-second video
duration = 3

# Visual: Blue background with "Test Video" text
# Note: TextClip might fail if ImageMagick is tricky, let's use simple ColorClip if possible, 
# or just ColorClip to be safe from ImageMagick issues for the BASE video.
# renderer.py uses TextClip, so if that fails, we know we have an ImageMagick issue too.
# Let's try to be robust for the INPUT video.
clip = ColorClip(size=(640, 360), color=(0, 0, 100), duration=duration)

# Audio: Synth tone (beep) so Whisper has something to hear (or maybe silence? Whisper works best with speech)
# Let's generate a sine wave audio (speech-like is hard without TTS, but Whisper might hallucinate or just give empty. 
# We need SPEECH for captioning.
# I will assume the user wants to test the PIPELINE.
# If I just use a tone, Whisper returns nothing.
# I should try to make it minimal.
# Let's assume for now we just want to see it run without crashing.
# If I can't generate speech, I will create a video with silent audio or noise.
# A better approach: Create a video that just exists.
make_frame = lambda t: 2*[ np.sin(440 * 2 * np.pi * t) ]
audio = AudioClip(make_frame, duration=duration, fps=44100)
clip = clip.set_audio(audio)

# Save
output_path = "backend/input/test_video.mp4"
clip.write_videofile(output_path, fps=24, codec="libx264", audio_codec="aac")

print(f"Created {output_path}")
