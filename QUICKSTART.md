# QUICK START - Advanced Medical Assistant

## 🚀 Get Running in 30 Seconds

### Step 1: Open PowerShell and navigate to project
```powershell
cd c:\Users\hp\Desktop\medical
```

### Step 2: (Optional) Set your OpenAI API key for real responses
```powershell
$env:OPENAI_API_KEY = "sk-YOUR-API-KEY-HERE"
```

### Step 3: Start the server
```powershell
python run_server.py
```

You should see:
```
Medical Assistant Server - Advanced Mode
============================================================
Starting server at http://127.0.0.1:8000
Press Ctrl+C to stop

INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

### Step 4: Open browser
Visit: **http://127.0.0.1:8000**

### Step 5: Register or Login
- Create a new account, or login with existing credentials
- Start chatting!

## 🧪 Verify Everything Works

While server is running, open a **NEW PowerShell window** and run:

```powershell
cd c:\Users\hp\Desktop\medical
python verify_system.py
```

This will test all endpoints and show you a report.

## 🎯 Key Features

✅ **Modern UI** - Beautiful gradient design with animations  
✅ **Instant Responses** - Uses OpenAI for fast medical answers  
✅ **Fallback Modes** - Works even without OpenAI (demo mode)  
✅ **Admin Dashboard** - Check model status at `/admin`  
✅ **File Upload** - Upload images/PDFs for analysis  
✅ **Secure Auth** - Basic authentication with password hashing  

## 🔧 Troubleshooting

### "Connection refused" error
- Server crashed. Check error message above
- Try: `python run_server.py` again
- Look at `app/logs/model.log` for details

### "Max retries exceeded"
- Server not running. Start it in another terminal
- Wait 2-3 seconds after starting before running tests

### Slow responses (>10 seconds)
- If no OpenAI key set, it uses demo mode (instant)
- If using OpenAI, check your internet connection
- Check API key is correct

### Chat returns error
- Try anonymous login (no credentials)
- Check OPENAI_API_KEY is set correctly
- Run `verify_system.py` to check all endpoints

## 📚 Learn More

See documentation:
- `ADVANCED_SETUP.md` - Full setup guide
- `README_SETUP.md` - Building local models
- `app/model_config.json` - Configuration file

## 💡 Pro Tips

### Get instant demo responses (no API key needed)
Chat will return instant demo replies when no model available

### Switch to local model
1. Download phi3 model (see README_SETUP.md)
2. Build llama.cpp binary
3. Edit `app/model_config.json` to set mode to "local"

### Customize system prompt
Edit `models/interface.py`, search for "You are an expert medical assistant"

### Check model status
Visit: http://127.0.0.1:8000/admin/model-status

### View server logs
Check: `app/logs/model.log`

---

**Happy chatting! 🏥**

For issues, check the logs in `app/logs/model.log`
