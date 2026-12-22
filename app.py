import os
from pathlib import Path
from dotenv import load_dotenv
from .audio import listen_and_transcribe
from .speech import speak
from .actions import handle_command
from .brain import ask_local_llm

def main():
    load_dotenv()
    root = Path(__file__).resolve().parent.parent
    workspace = root / os.getenv("WORKSPACE_DIR", "workspace")
    workspace.mkdir(parents=True, exist_ok=True)
    seconds = int(os.getenv("RECORD_SECONDS", "5"))
    rate = int(os.getenv("SAMPLE_RATE", "16000"))

    speak("Local Mac assistant is ready. Press Enter to speak, or type q to quit.")
    while True:
        choice = input("\nPress Enter to record, or q to quit: ").strip().lower()
        if choice == "q":
            speak("Goodbye.")
            break
        try:
            text = listen_and_transcribe(seconds=seconds, sample_rate=rate)
        except Exception as exc:
            speak("I could not access the microphone or speech model. Check microphone permission and setup.")
            print(f"Diagnostic: {type(exc).__name__}: {exc}")
            continue

        if not text:
            speak("I did not hear anything. Please try again.")
            continue

        print(f"You: {text}")
        result = handle_command(text, workspace)
        if result == "EXIT":
            speak("Goodbye.")
            break
        if result:
            speak(result)
            continue

        answer = ask_local_llm(text)
        if answer:
            speak(answer)
        else:
            speak("I can handle approved Mac commands, or answer general questions when Ollama is running. Try saying open Safari or what time is it.")
