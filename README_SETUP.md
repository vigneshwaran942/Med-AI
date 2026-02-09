Local model runtime setup (llama.cpp) — quick guide

This project ships a demo fallback when no local model runtime is available. To get real replies you need:

- a compiled `llama.cpp` executable for your OS (the project expects `./llama.cpp/main` on Unix or `main.exe` on Windows), and
- one or more model files (gguf) placed in `app/models/` or pointed to via environment variables.

This guide covers two recommended approaches for Windows users: use WSL (recommended) or build natively with Visual Studio build tools.

1) Quick check (after starting the server)

  # from PowerShell
  Invoke-WebRequest http://127.0.0.1:8000/admin/model-status -UseBasicParsing

  The endpoint returns JSON with keys: `llama_binary_exists`, `phi_model_exists`, `llava_model_exists`, `demo_mode`.

2) WSL build (recommended)

  # Open WSL (Ubuntu) and run:
  sudo apt update
  sudo apt install -y build-essential cmake git
  git clone https://github.com/ggerganov/llama.cpp.git
  cd llama.cpp
  make

  # copy the produced binary to your Windows project (example path)
  cp main /mnt/c/Users/hp/Desktop/medical/llama.cpp/main

  # In PowerShell set env vars and start the app (edit paths as needed):
  $env:LLAMA_BINARY = 'C:\Users\hp\Desktop\medical\llama.cpp\main'
  $env:PHI_MODEL_PATH = 'C:\Users\hp\Desktop\medical\app\models\phi3-mini-q4.gguf'
  $env:LLAVA_MODEL_PATH = 'C:\Users\hp\Desktop\medical\app\models\llava-mistral-q4.gguf'
  python -m uvicorn app.main:app --port 8000

3) Native Windows build (MSVC)

  # Install prerequisites:
  - Visual Studio / Build Tools with "Desktop C++" workload
  - CMake
  - Git

  # In "x64 Native Tools Command Prompt for VS" or Developer PowerShell:
  git clone https://github.com/ggerganov/llama.cpp.git
  cd llama.cpp
  mkdir build && cd build
  cmake .. -A x64
  cmake --build . --config Release

  # Copy resulting exe to project (example):
  copy build\Release\main.exe C:\Users\hp\Desktop\medical\llama.cpp\main.exe

  # Set env vars and start app (PowerShell):
  $env:LLAMA_BINARY = 'C:\Users\hp\Desktop\medical\llama.cpp\main.exe'
  $env:PHI_MODEL_PATH = 'C:\Users\hp\Desktop\medical\app\models\phi3-mini-q4.gguf'
  $env:LLAVA_MODEL_PATH = 'C:\Users\hp\Desktop\medical\app\models\llava-mistral-q4.gguf'
  python -m uvicorn app.main:app --port 8000

4) Downloading models

  - Models are large. You can run the repository's downloader (it uses HTTP streaming) but be patient.
    From PowerShell:
      python -c "from models.download import ensure_models; ensure_models()"

  - Or manually download gguf files and place them under `app/models/`.

5) Troubleshooting

  - If you see `WinError 193` or `not a valid Win32 application` the binary you are calling is not a Windows exe (likely an ELF Linux binary). Use WSL or build a native Windows exe.
  - If `admin/model-status` still shows demo_mode=true, confirm the env vars are set in the same shell you use to start uvicorn.

6) Automation scripts

  - `scripts/start_with_models.ps1` — example PowerShell script that sets env vars and launches uvicorn. Edit it with your paths.
  - `scripts/build_wsl.sh` — example WSL script (added in repo) to build and copy the binary.
  - `scripts/build_windows.ps1` — example PowerShell CMake build steps (for use in Developer PowerShell).
  - `scripts/check_model_status.ps1` — quick status check wrapper.

If you'd like, I can:
- Add an OpenAI/HF hosted fallback so you get real replies immediately (requires API key), or
- Try to run the downloader now (note: large downloads). Tell me which.

OpenAI fallback
----------------
If you prefer not to host a local runtime, the app supports an OpenAI fallback. Set the following environment variables and restart the server:

- OPENAI_API_KEY: your OpenAI API key (required for fallback)
- OPENAI_MODEL: optional, defaults to `gpt-3.5-turbo`. You can set `gpt-4` if available to you.

Example (PowerShell):
```powershell
$env:OPENAI_API_KEY = 'sk-...'
$env:OPENAI_MODEL = 'gpt-3.5-turbo'
python -m uvicorn app.main:app --port 8000
```

When OpenAI key is present and local model binary or files are missing, the server will call OpenAI and return the assistant reply automatically.
