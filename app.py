import os
import base64
import streamlit as st
from config import AVAILABLE_MODELS
from memory import ChatMemory
from llm_client import generate_reply
from audio_engine import transcribe_audio, synthesize_speech

st.set_page_config(page_title="Modular Multimodal Harness", page_icon="🤖", layout="centered")

# Initialize persistent state
if "memory" not in st.session_state:
    st.session_state.memory = ChatMemory()
if "last_audio_bytes" not in st.session_state:
    st.session_state.last_audio_bytes = None

# Sidebar Controls
with st.sidebar:
    st.header("⚙️ Harness Controls")
    selected_model = st.selectbox("Local Model", AVAILABLE_MODELS)
    enable_tts = st.toggle("🔊 Speak AI Replies", value=True)

    if st.button("🗑️ Clear Chat Memory", use_container_width=True):
        st.session_state.memory.clear()
        st.rerun()

    st.divider()
    st.subheader("📎 Multimodal Inputs")
    uploaded_image = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])
    audio_input = st.audio_input("🎙️ Speak Prompt")

# Render Chat History
st.title("🤖 Local Multimodal Harness")
for msg in st.session_state.memory.messages:
    if msg["role"] == "system":
        continue
    with st.chat_message(msg["role"]):
        if msg.get("image_preview"):
            st.image(msg["image_preview"], width=250)
        st.markdown(msg["content"])

# Capture Text or New Voice Input
user_prompt = st.chat_input("Type a message or use the sidebar mic...")

if audio_input is not None:
    current_audio = audio_input.getvalue()
    if current_audio != st.session_state.last_audio_bytes:
        st.session_state.last_audio_bytes = current_audio
        with st.spinner("Transcribing..."):
            transcribed = transcribe_audio(current_audio)
        if transcribed:
            user_prompt = transcribed
        else:
            st.warning("No speech detected.")

# Execute Conversation Turn
if user_prompt:
    img_bytes = uploaded_image.getvalue() if uploaded_image else None
    img_b64 = base64.b64encode(img_bytes).decode("utf-8") if img_bytes else None

    st.session_state.memory.add_user_message(user_prompt, img_b64, img_bytes)
    with st.chat_message("user"):
        if img_bytes:
            st.image(img_bytes, width=250)
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            context = st.session_state.memory.get_context_payload()
            reply = generate_reply(selected_model, context)
        st.markdown(reply)

        if enable_tts and reply and not reply.startswith("⚠️"):
            with st.spinner("Speaking..."):
                wav_path = synthesize_speech(reply)
                st.audio(wav_path, format="audio/wav", autoplay=True)
                os.remove(wav_path)

    st.session_state.memory.add_assistant_message(reply)
