# Start the FastAPI app with environment variables pointing to local llama.cpp binary and model files
# Edit the paths below to match your system before running.

$env:LLAMA_BINARY = 'C:\path\to\llama.cpp\main.exe'
$env:PHI_MODEL_PATH = 'C:\Users\hp\Desktop\medical\app\models\phi3-mini-q4.gguf'
$env:LLAVA_MODEL_PATH = 'C:\Users\hp\Desktop\medical\app\models\llava-mistral-q4.gguf'

# Start uvicorn
python -m uvicorn app.main:app --port 8000
