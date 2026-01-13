from moviepy import VideoFileClip
import os

# directory where your videos are stored
DIR_PATH_VIDEO = "video"   # 🔁 change if needed
DIR_PATH_AUDIO = "audio"

for file in os.listdir(DIR_PATH_VIDEO):
    if file.lower().endswith(".mp4"):
        video_path = os.path.join(DIR_PATH_VIDEO, file)
        mp3_path = os.path.join(DIR_PATH_AUDIO, file.replace(".mp4", ".mp3"))

        print(f"Converting: {file}")

        video = VideoFileClip(video_path)
        audio = video.audio
        audio.write_audiofile(mp3_path, bitrate="192k")

        audio.close()
        video.close()

print("✅ All videos converted successfully")