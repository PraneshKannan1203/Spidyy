# Mac Voice Assistant (Local)

A starter voice assistant for macOS, designed for Apple Silicon and modest memory.
It uses:
- `faster-whisper` for local English speech-to-text (model downloads on first run)
- macOS `say` for local text-to-speech
- `sounddevice` for microphone capture
- Optional Ollama for local LLM responses
- A small allowlist of safe Mac actions and workspace file operations

It does **not** run arbitrary shell commands, send messages, make purchases, delete files, or control websites.
Review any action before expanding permissions.

## Requirements
- macOS
- Python 3.12
- Homebrew
- Microphone permission for Terminal / Antigravity
- Optional: Ollama for local conversational responses

## Setup
1. Extract this folder somewhere under `~/Developer/Automation/`.
2. Open Antigravity.
3. Choose **Open Folder** and select `MacVoiceAssistant-Antigravity`.
4. Open Antigravity's integrated terminal and run:

```bash
chmod +x setup.command run.command
./setup.command
```

5. Start the assistant:

```bash
source .venv/bin/activate
python -m assistant
```

The first run downloads the `tiny.en` Whisper model. Internet is needed for this one-time download; transcription after download runs locally.

## Microphone permissions
If macOS asks, allow microphone access for Antigravity or Terminal:
System Settings → Privacy & Security → Microphone.
If access was denied, enable it there and restart the app.

## Optional local LLM (Ollama)
For a Mac with 8 GB RAM, start with a small model and avoid running it alongside other memory-heavy apps.

Install Ollama from https://ollama.com/download/mac, then in Terminal:

```bash
ollama pull qwen2.5:1.5b
ollama serve
```

Keep `ollama serve` running in another terminal. The assistant will use `http://localhost:11434` if available. If Ollama is not running, basic built-in commands still work.

## Supported voice commands
- "Open Safari"
- "Open Visual Studio Code"
- "Open Antigravity"
- "Open Terminal"
- "Create a file called notes.txt"
- "List my files"
- "What time is it?"
- "Stop listening"

Files are created only inside the assistant's `workspace/` folder.
The app asks for confirmation before opening applications or creating files.

## Configuration
Edit `.env`:
- `WHISPER_MODEL=tiny.en`
- `RECORD_SECONDS=5`
- `WORKSPACE_DIR=workspace`
- `OLLAMA_MODEL=qwen2.5:1.5b`
- `USE_OLLAMA=true`

## Safety
This is a deliberately limited starter. It does not provide unrestricted computer control.
Do not add arbitrary shell execution or broad file deletion. Add capabilities one at a time and require explicit confirmation for consequential actions.
