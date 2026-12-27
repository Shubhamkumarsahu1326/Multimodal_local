import os
import tempfile
import pyttsx3
import streamlit as st
from faster_whisper import WhisperModel
from config import WHISPER_MODEL_SIZE

@st.cache_resource
def _get_whisper_model():
    return WhisperModel(WHISPER_MODEL_SIZE, device="cpu", compute_type="int8")

def transcribe_audio(audio_bytes: bytes) -> str:
    model = _get_whisper_model()
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(audio_bytes)
        tmp_path = tmp.name
    try:
        segments, _ = model.transcribe(tmp_path)
        return " ".join([s.text for s in segments]).strip()
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

def synthesize_speech(text: str) -> str:
    """Converts text to a temporary WAV file and returns its file path."""
    engine = pyttsx3.init()
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp_path = tmp.name
    engine.save_to_file(text, tmp_path)
    engine.runAndWait()
    return tmp_path
