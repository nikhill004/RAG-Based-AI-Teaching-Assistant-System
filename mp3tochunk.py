import whisper
import json
import os

DIR_PATH_AUD="audio"

model=whisper.load_model("large-v2")

for audio in os.listdir(DIR_PATH_AUD):
  
  audio_path = os.path.join(DIR_PATH_AUD, audio)
 
  result=model.transcribe(audio=audio_path, language="hi", task="translate", word_timestamps=False )

  chunks=[]
  for segment in result["segments"]:
    chunks.append({"number":audio.split("_")[0],
                   "title":audio.split("_")[1],
                  "start":segment["start"],
                  "end":segment["end"],
                  "text":segment["text"]})
  
  with open(f"{audio}.json","w") as f:
    json.dump(chunks,f)