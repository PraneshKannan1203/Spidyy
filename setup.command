#!/bin/zsh
set -e
cd "$(dirname "$0")"
echo "Checking Python 3.12..."
if ! command -v python3.12 >/dev/null 2>&1; then
  echo "Python 3.12 was not found. Install it with: brew install python@3.12"
  exit 1
fi
echo "Checking PortAudio..."
if ! brew list portaudio >/dev/null 2>&1; then
  brew install portaudio
fi
echo "Creating virtual environment..."
uv venv --python 3.12 .venv
source .venv/bin/activate
echo "Installing Python packages..."
uv pip install -r requirements.txt
if [ ! -f .env ]; then
  cp .env.example .env
fi
mkdir -p workspace
touch workspace/.gitkeep
echo
echo "Setup complete. Start with: source .venv/bin/activate && python -m assistant"
