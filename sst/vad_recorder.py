import sounddevice as sd
import uuid
import numpy as np
import wave
import os
import webrtcvad
import collections
import sys

SAMPLE_RATE = 16000
FRAME_SIZE= 480 #30 ms
SILENCE_LIMIT = 90   # +-3s

class VoiceRecorder:
    def __init__(self, aggressiveness=1):
        self.vad = webrtcvad.Vad(aggressiveness)
        self.buffer = collections.deque()
        self.is_recording=False
        self.silence_counter=0
        self.stream = None

    def callback(self, indata, frames, time, status):
        if status:
            print(status, file=sys.stderr)

        is_speech = self.vad.is_speech(indata.tobytes(), SAMPLE_RATE)

        if is_speech:
            if not self.is_recording:
                self.is_recording = True
                self.silence_counter = 0
                self._log("Speech found, record is starting")

            self.buffer.append(indata.copy())
            self.silence_counter = 0
        else:
            if self.is_recording:
                self.silence_counter+=1
                if self.silence_counter > SILENCE_LIMIT:
                    self.is_recording = False
                    self._log("Speech is processed")    

    def is_ready(self):
        return not self.is_recording and len(self.buffer) > 0

    def start(self):
        self._log("Say in a microphone")
        self.stream = sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype='int16',
                                     blocksize=FRAME_SIZE, callback=self.callback)
        self.stream.start()
    
    def stop(self):
        if self.stream:
            self.stream.stop()
            self.stream.close()
            self.stream = None
            self._log("A threat has stopped")

    def get_audio(self): #Функция, которая возвращает готовое audio, float32
        if not self.buffer:
            return None
        full_audio = np.concatenate(list(self.buffer), axis=0).flatten()

        self.buffer.clear()
        self.silence_counter = 0
        return self.to_float32_array(full_audio)
    
    def _log(self, message: str):
        print(f"[RECORDER] {message}", file=sys.stderr, flush=True)
    
    @staticmethod
    def to_float32_array(audio_int16):
        return audio_int16.astype(np.float32) / 32768.0