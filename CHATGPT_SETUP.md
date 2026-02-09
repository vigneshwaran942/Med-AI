# Quick Start Guide - ChatGPT Integration

## Prerequisites
- Python 3.8+
- OpenAI API Key

## Setup (One-time)

### 1. Install Dependencies
```powershell
pip install -r requirements_clean.txt
```

### 2. Get OpenAI API Key
1. Go to: https://platform.openai.com/api-keys
2. Create a new API key
3. Copy the key (starts with `sk-`)

### 3. Set API Key in PowerShell
```powershell
$env:OPENAI_API_KEY = "sk-your-actual-key-here"
```

Or create a `.env` file in the project folder:
```
OPENAI_API_KEY=sk-your-key-here
```

## Run the Server

### Option 1 - Simple Start (Recommended)
```powershell
python start_chatgpt.py
```

### Option 2 - With Setup
```powershell
python setup_and_run.py
```

### Option 3 - Manual
```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Access the Website
Once running, open your browser:
- **Main Page**: http://127.0.0.1:8000
- **Chat**: http://127.0.0.1:8000/chat
- **Admin**: http://127.0.0.1:8000/admin

## Features
✓ ChatGPT-powered responses (via OpenAI API)
✓ Fast responses (gpt-3.5-turbo model)
✓ Hidden typing indicator (no working dots)
✓ Medical chat interface
✓ Image/PDF upload support

## Troubleshooting

### Server won't start
- Check Python is installed: `python --version`
- Check dependencies: `pip install -r requirements_clean.txt`
- Check port 8000 is not in use

### ChatGPT not responding
- Verify API key is set correctly
- Check your OpenAI account has credits
- Check internet connection
- Try admin page at http://127.0.0.1:8000/admin to see status

### "API key not found" error
Set the environment variable:
```powershell
$env:OPENAI_API_KEY = "sk-your-key"
```

## Help
- OpenAI Docs: https://platform.openai.com/docs
- Check logs in: `app/logs/model.log`
