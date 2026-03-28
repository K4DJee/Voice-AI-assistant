import sounddevice as sd
import uuid
import numpy as np
import wave
import os

SAMPLE_RATE = 16000
DURATION = 10

def record_chunk(filepath):
    directory = os.path.dirname(filepath)
    if directory:
        os.makedirs(directory, exist_ok=True)

    audio = sd.rec(int(DURATION * SAMPLE_RATE), 
                   samplerate=SAMPLE_RATE, 
                   channels=1, dtype='int16')
    sd.wait()

    with wave.open(filepath, 'wb') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SAMPLE_RATE)
        f.writeframes(audio.tobytes())

if __name__ == "__main__":
    filename = str(uuid.uuid4()) + ".wav"
    filepath = os.path.join("input", filename)
    record_chunk(filepath)
    print(filename)
