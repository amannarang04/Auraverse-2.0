import os
import sys
import subprocess
import imageio_ffmpeg
from pathlib import Path

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
print(f"ImageIO FFmpeg Exe: {ffmpeg_exe}")
ffmpeg_dir = str(Path(ffmpeg_exe).parent)
print(f"Directory: {ffmpeg_dir}")

os.environ["PATH"] += os.pathsep + ffmpeg_dir
print(f"Updated PATH: {os.environ['PATH']}")

print("Attempting to run ffmpeg via subprocess...")
try:
    # Try running 'ffmpeg -version'
    subprocess.check_call(["ffmpeg", "-version"])
    print("SUCCESS: ffmpeg found via PATH")
except Exception as e:
    print(f"FAILURE via PATH: {e}")
    # Try running via full path
    try:
        subprocess.check_call([ffmpeg_exe, "-version"])
        print("SUCCESS: ffmpeg found via Full Path")
    except Exception as e2:
        print(f"FAILURE via Full Path: {e2}")

# Check Whisper's likely call
print("Simulating Whisper call...")
try:
    subprocess.check_call(["ffmpeg", "-version"])
except FileNotFoundError:
    print("Whisper would fail here.")
