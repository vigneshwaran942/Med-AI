# AI-Based Lab Record Generator (Prototype)

This is a minimal prototype web app that lets students upload images (handwritten notes, code, outputs) and an audio voice note. It extracts text from images using Tesseract OCR, transcribes audio using Whisper (or SpeechRecognition fallback), and assembles a simple PDF lab record.

Quick start

1. Install system requirements:

 - Install Tesseract OCR (OS-specific): https://github.com/tesseract-ocr/tesseract

2. Create a Python environment and install Python packages:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r lab_record_app\requirements.txt
```

3. Run the app:

```powershell
python lab_record_app\app.py
```

4. Open http://127.0.0.1:5001/ in your browser, upload images and optionally an audio file, and download the generated PDF.

Notes & alternatives

- Whisper models download and run locally and may require GPU for speed. If you prefer, adapt `lab_record_app/utils.py` to call an online speech-to-text API.
- The app can optionally use OpenAI for transcription and organization. To enable, set the environment variable `OPENAI_API_KEY` with your API key. When available, the app will use OpenAI's speech transcription and a chat model to better organize notes into sections.
- If you enable OpenAI, ensure network access and that your usage complies with OpenAI's terms and quota.

Setting `OPENAI_API_KEY`

Option A — create a `.env` file (recommended for local development):

1. Copy the example file:

```powershell
copy lab_record_app\.env.example lab_record_app\.env
```

2. Edit `lab_record_app\.env` and replace `your_openai_api_key_here` with your API key.

Option B — set the environment variable in PowerShell for the current session:

```powershell
$env:OPENAI_API_KEY = 'sk-...'
```

Option C — set it in Command Prompt (CMD) for the current session:

```cmd
set OPENAI_API_KEY=sk-...
```

After setting the key, run the app normally. The application will load the `.env` file automatically when present.

Docker (optional)

You can run the app in Docker. The provided `Dockerfile` installs system packages (Tesseract, FFmpeg) required for OCR and audio conversion. To run with Docker Compose:

1. Copy your API key into `lab_record_app\.env` (or set `OPENAI_API_KEY` in your environment).

2. Build and start with compose:

```powershell
docker-compose up --build
```

This maps port `5001` on the host to the container and mounts `lab_record_app/uploads` so generated PDFs persist.

Or run a container directly (recommended to pass API key at runtime):

```powershell
docker build -t lab-record-app lab_record_app
docker run -e OPENAI_API_KEY="sk-..." -p 5001:5001 -v %CD%\lab_record_app\uploads:/app/uploads lab-record-app
```

Note: Building the image will install Python packages and system packages. If you need GPU acceleration for local whisper models, Dockerfile will need adjustments and a GPU-enabled base image.
- The prototype uses heuristics to classify detected text into "code" vs "notes"; it demonstrates alignment but is not production-grade.
