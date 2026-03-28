from vad_recorder import VoiceRecorder
from stt_processor import STTProcessor
import time
import sys

def main():
    recorder = VoiceRecorder()
    recorder.start()
    sst = STTProcessor()

    try:
        while True:
            if recorder.is_ready():
                audio = recorder.get_audio()
                if audio is not None:
                    text = sst.transcribe(audio)
                    print(text, flush=True)
                    break 
                else:
                    pass
            time.sleep(0.05)
        
        # if recorder.is_ready():
        #         audio = recorder.get_audio()
        #         text = sst.transcribe(audio)
        #         print(text, flush=True)

    except KeyboardInterrupt:
        recorder.stop()
        sys.exit(130)

    except Exception as e:
        print(f"Ошибка: {type(e).__name__}: {e}", file=sys.stderr)
        recorder.stop()
        sys.exit(1)


if __name__ == '__main__':
    main()