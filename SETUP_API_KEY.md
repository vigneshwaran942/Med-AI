# 🔑 Setting Up Your OpenAI API Key

## Step 1: Get Your API Key
1. Go to: **https://platform.openai.com/account/api-keys**
2. Sign in with your OpenAI account (create one if needed)
3. Click **"Create new secret key"**
4. Copy the key (it will start with `sk-`)

## Step 2: Update .env File
Replace the placeholder in `.env` with your actual key:

**BEFORE:**
```
OPENAI_API_KEY=sk-test-key-for-development
OPENAI_MODEL=gpt-4
```

**AFTER:**
```
OPENAI_API_KEY=sk-your-actual-key-here
OPENAI_MODEL=gpt-4
```

## Step 3: Restart the Server
Stop the current server and restart it:
```powershell
# Stop current server (Ctrl+C in terminal)
# Then restart:
python run_server.py
```

## Step 4: Test the Chatbot
1. Open: http://127.0.0.1:8000
2. Click "Chat"
3. Ask a medical question
4. You should get live AI responses!

## ⚠️ Important Notes
- **API costs**: Your OpenAI account must have credits/payment method
- **Free tier**: Free trial credits expire after 3 months
- **No demo mode**: This chatbot is now purely online (no hardcoded responses)
- **Every question costs**: Costs depend on model (GPT-4 is more expensive than GPT-3.5)

## Troubleshooting
If the chatbot still doesn't reply:

1. **Check API key is valid**
   - Verify no spaces or typos in the key
   - Key must start with `sk-`
   - Check it's copied completely

2. **Check account has credits**
   - Go to: https://platform.openai.com/account/usage/overview
   - If no credits, add payment method

3. **Check server is running**
   - Look for: `Uvicorn running on http://127.0.0.1:8000`
   - If not, run: `python run_server.py`

4. **Check internet connection**
   - Ping google.com to verify connectivity
   - Check if OpenAI API is accessible

## Current Status
✅ Server is running on http://127.0.0.1:8000
❌ API key is placeholder (needs real key)
⏳ Waiting for your OpenAI API key to activate responses
