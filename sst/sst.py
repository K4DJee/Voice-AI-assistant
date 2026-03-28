import whisper
import torch
import warnings
import sys


warnings.filterwarnings("ignore")
device = "cuda" if torch.cuda.is_available() else "cpu"
model = whisper.load_model("turbo",device)
filename=""
if len(sys.argv) > 1:
    filename = sys.argv[1]
else:
    print("filename is empty")
    sys.exit(1)
path = f"C:/Users/Dima/Desktop/en_path/golang/ai-assistant/input/{filename}"
result = model.transcribe(path)
print(result["text"], flush=True)