#!/usr/bin/env bash
# Build llama.cpp in WSL and copy binary to Windows project folder.
# Edit the WINDOWS_PROJECT_PATH variable if your Windows path differs.

set -euo pipefail
WINDOWS_PROJECT_PATH="/mnt/c/Users/hp/Desktop/medical"

echo "Installing build deps..."
sudo apt update
sudo apt install -y build-essential cmake git

if [ ! -d llama.cpp ]; then
  git clone https://github.com/ggerganov/llama.cpp.git
fi
cd llama.cpp
echo "Building llama.cpp..."
make

echo "Copying binary to Windows project: $WINDOWS_PROJECT_PATH/llama.cpp/main"
mkdir -p "$WINDOWS_PROJECT_PATH/llama.cpp"
cp main "$WINDOWS_PROJECT_PATH/llama.cpp/main"
echo "Done. Edit $WINDOWS_PROJECT_PATH/scripts/start_with_models.ps1 to set paths and start the server."
