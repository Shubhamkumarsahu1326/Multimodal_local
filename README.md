#  Local Multimodal AI Harness

A lightweight, completely offline multimodal AI assistant built with Python and Streamlit. It combines **Vision + Text LLM reasoning**, **Speech-to-Text (STT)**, and **Text-to-Speech (TTS)** in a clean, modular architecture engineered to run smoothly on low-resource hardware (**6GB VRAM + 6GB free system RAM**).

---

## What it does
* **Runs offline:** Everything runs locally on your machine with no API keys or external servers.
* **Text, voice, and images:** Type a message, talk into your mic, or upload an image to ask questions about it.
* **Voice replies:** Reads the AI's responses out loud using your system's built-in speech engine.
* **Short-term chat memory:** Keeps track of the last few messages so you can ask follow-up questions without running out of VRAM.
* **Easy to tweak:** Split into simple modules so you can swap out the LLM or audio tools later without touching the UI.


---

##  Project Structure

```text
multiai/
├── config.py          # Model names, VRAM limits, API URLs, and system prompt
├── memory.py          # Conversation history & sliding-window context trimming
├── llm_client.py      # Swappable Ollama API communication layer
├── audio_engine.py    # CPU-based Faster-Whisper (STT) & pyttsx3 (TTS)
├── app.py             # Clean Streamlit UI & state orchestrator
└── README.md          # Project documentation
```

---

##  Resource Allocation Strategy
To avoid exceeding **6GB VRAM** and **6GB RAM**, workloads are split intentionally between the GPU and CPU:

| Component | Tool / Model | Hardware | Est. Memory |
| :--- | :--- | :--- | :--- |
| **Vision + LLM** | Ollama (`qwen2.5vl:3b` or `moondream`) | **GPU** | ~1.7 GB – 3.5 GB VRAM |
| **Speech-to-Text** | `faster-whisper` (`tiny`, `int8`) | **CPU** | ~150 MB RAM |
| **Text-to-Speech** | `pyttsx3` (OS native speech engine) | **CPU** | ~50 MB RAM |
| **Web Interface** | Streamlit (`@st.cache_resource`) | **CPU** | ~200 MB RAM |

---

##  Installation & Setup

### 1. Install Ollama & Pull Models
Download and install [Ollama](https://ollama.com), ensure it is running in the background, and pull the lightweight vision-language models:

```bash
ollama pull qwen2.5vl:3b
ollama pull moondream
```

### 2. Create a Conda Environment
Isolate your Python dependencies inside a dedicated Conda environment:

```bash
conda create -n multiai python=3.11 -y
conda activate multiai
```

### 3. Install Dependencies
Install `ffmpeg` via Conda-Forge (required for decoding browser audio) and the Python packages via `pip`:

```bash
conda install -c conda-forge ffmpeg -y
pip install streamlit requests faster-whisper pyttsx3
```
*(Linux users: install `espeak` via `sudo apt install espeak` for `pyttsx3` support.)*

---

##  Running the App

1. Navigate to your project directory:
   ```bash
   cd path/to/multiai
   ```
2. Launch the Streamlit interface:
   ```bash
   streamlit run app.py
   ```
3. Open `http://localhost:8501` in your browser.

---

## Customizing & Swapping Models
* **Change Models or Context Limits:** Edit `AVAILABLE_MODELS`, `DEFAULT_MODEL`, or `NUM_CTX` in `config.py`.
* **Adjust Memory Window:** Change `MAX_HISTORY_MESSAGES` in `config.py` (default is `6` messages to protect VRAM).
* **Swap LLM Backend:** Modify `generate_reply()` inside `llm_client.py` to connect to `llama.cpp`, LM Studio, or Hugging Face pipelines without changing `app.py`.
