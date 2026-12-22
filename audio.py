import os
import tempfile
import sounddevice as sd
import soundfile as sf
import numpy as np
from faster_whisper import WhisperModel

_model = None

def get_model():
    global _model
    if _model is None:
        name = os.getenv("WHISPER_MODEL", "tiny.en")
        print(f"Loading local speech model: {name} (first run may download it)...")
        _model = WhisperModel(name, device="cpu", compute_type="int8")
    return _model

def listen_and_transcribe(seconds=5, sample_rate=16000):
    print(f"\nListening for {seconds} seconds... speak now.")
    audio = sd.rec(int(seconds * sample_rate), samplerate=sample_rate,
                   channels=1, dtype="float32")
    sd.wait()
    audio = np.squeeze(audio)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        path = f.name
    try:
        sf.write(path, audio, sample_rate)
        model = get_model()
        segments, _ = model.transcribe(path, language="en", vad_filter=True)
        return " ".join(segment.text.strip() for segment in segments).strip()
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass
