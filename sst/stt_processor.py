import numpy as np
import whisper
import torch
import sys

SAMPLE_RATE = 16000
MIN_DURATION = 0.3

class STTProcessor:
    def __init__(self, model_name="turbo"):
        print("CUDA available:", torch.cuda.is_available(), file=sys.stderr)

        if torch.cuda.is_available():
            print("GPU:", torch.cuda.get_device_name(0), file=sys.stderr)
        device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = whisper.load_model(model_name,device)
    
    def transcribe(self, audio:np.float32) -> str:
        if audio is None or len(audio) <SAMPLE_RATE * MIN_DURATION:
            return ""
        print(f"Audio length: {len(audio)}", file=sys.stderr)
        result = self.model.transcribe(audio, language='en')
        return result["text"].strip()

