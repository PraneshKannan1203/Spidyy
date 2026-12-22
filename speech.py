import subprocess
import platform

def speak(text: str):
    print(f"Assistant: {text}")
    if platform.system() == "Darwin":
        subprocess.run(["say", text[:1000]], check=False)
