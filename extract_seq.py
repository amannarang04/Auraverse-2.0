from moviepy.editor import VideoFileClip
import os

video_path = r"c:/Users/OMEN/OneDrive/Desktop/auraverse 2.0/backend/output/captioned_aman.mp4"
output_base = r"C:/Users/OMEN/.gemini/antigravity/brain/4ee1e618-bc83-40b1-a60d-beed561dc909/verification_seq_polish"

try:
    if not os.path.exists(video_path):
        print(f"Video not found at {video_path}")
    else:
        clip = VideoFileClip(video_path)
        # Extract frames at different times to show progression/position
        times = [2.0, 2.3, 2.6]
        for t in times:
            filename = f"{output_base}_{int(t*10)}.png"
            clip.save_frame(filename, t=t)
            print(f"Screenshot saved to {filename}")
except Exception as e:
    print(f"Error: {e}")
