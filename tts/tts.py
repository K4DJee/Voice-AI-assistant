import torch
import uuid
import sys
import os
from TTS.api import TTS
import warnings
import contextlib

warnings.filterwarnings("ignore")
device = "cuda" if torch.cuda.is_available() else "cpu"
# model_name = "tts_models/multilingual/multi-dataset/xtts_v2"
model_name = "tts_models/en/ljspeech/tacotron2-DDC"
text=""
if len(sys.argv) > 1:
    text = sys.argv[1]
else:
    print("TTS is not be complete")
    sys.exit(1)
    
output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)

filename = str(uuid.uuid4()) + ".wav"
path = f"C:/Users/Dima/Desktop/en_path/golang/ai-assistant/outputs/{filename}"
with open(os.devnull, "w") as f, contextlib.redirect_stdout(f), contextlib.redirect_stderr(f):
    tts = TTS(model_name, progress_bar=False).to(device)
    tts.tts_to_file(text=text, file_path=path)

print(path, flush=True)