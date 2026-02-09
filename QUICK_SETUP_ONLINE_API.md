# ⚡ Quick Start - Online API Configuration

## 🎯 What Changed
- ✅ Text responses now come from **OpenAI ChatGPT** (online)
- ✅ Image analysis uses **OpenAI Vision API** (online, computer vision)
- ✅ Image processing uses **OpenCV** (cv2 library)
- ✅ NO more local language models
- ✅ More accurate, always current, AI-powered responses

---

## 📋 3-Step Setup

### Step 1: Get OpenAI API Key (2 minutes)
1. Go to: https://platform.openai.com/signup
2. Create account (free)
3. Go to API keys: https://platform.openai.com/account/api-keys
4. Click "Create new secret key"
5. Copy the key (looks like: `sk-...`)

### Step 2: Set Environment Variable (1 minute)

**Windows PowerShell:**
```powershell
$env:OPENAI_API_KEY = "sk-your-key-here"
```

**Or Make it Permanent:**
```powershell
[Environment]::SetEnvironmentVariable("OPENAI_API_KEY", "sk-your-key-here", "User")
```

### Step 3: Restart Server (1 minute)
```powershell
cd c:\Users\hp\Desktop\medical
python run_server.py
```

---

## ✅ Verify Setup

### Test Text Chat
1. Open: http://127.0.0.1:8000/chat
2. Type: "What is hypertension?"
3. Should get ChatGPT response ✅

### Test Image Upload
1. Click Upload button
2. Select an image
3. Should use OpenCV to process
4. Should get Vision API analysis ✅

---

## 🎨 What's Being Used Now

| Feature | Technology | Status |
|---------|-----------|--------|
| Text Chat | OpenAI ChatGPT API | 🟢 Online |
| Image Analysis | OpenAI Vision API | 🟢 Online |
| Image Processing | OpenCV (cv2) | 🟢 Active |
| PDF Processing | pdf2image + OpenCV | 🟢 Active |
| Local Models | ❌ REMOVED | 🔴 Disabled |
| Knowledge Base | ❌ REMOVED | 🔴 Disabled |

---

## 💻 Check Status

### Verify API Key Set
```powershell
$env:OPENAI_API_KEY
# Should show: sk-... (your key)
```

### Verify Server Running
```
Open: http://127.0.0.1:8000
Should see: Medical Assistant login page
```

### Verify OpenCV Installed
```powershell
python -c "import cv2; print(f'OpenCV {cv2.__version__}')"
# Should show: OpenCV 4.11.0.86 (or similar)
```

---

## 🚨 Common Issues

### Issue: "OPENAI_API_KEY not configured"
**Solution:** Set environment variable and restart server
```powershell
$env:OPENAI_API_KEY = "sk-your-key-here"
python run_server.py
```

### Issue: "OpenAI API Error"
**Possible Causes:**
- Invalid API key (copy carefully)
- No internet connection
- API rate limited (free tier: 3 req/min)
- Insufficient credits (add payment method)

**Solution:** Check key at https://platform.openai.com/account/api-keys

### Issue: "Could not read image with OpenCV"
**Possible Causes:**
- Corrupted image file
- Unsupported format
- File too large (max 50MB)

**Solution:** Try a different image (JPG, PNG recommended)

---

## 📊 API Pricing

### Free Tier
- First $5 credit
- 3 requests/minute
- Good for testing

### Paid Plans
- **Pay as you go** (recommended)
- Text chat: $0.50-1.50 per 1M tokens
- Vision: ~$0.01-0.05 per image
- **Average cost:** 0.5-2 cents per question

**Add Payment:** https://platform.openai.com/account/billing/overview

---

## 🎓 Example Responses

### Text Chat Example
```
Question: "What is diabetes?"

OpenAI Response:
Diabetes is a metabolic disorder affecting blood sugar regulation...
Type 1 requires insulin, Type 2 is often preventable...
[Detailed, accurate, current information]
```

### Image Analysis Example
```
Question: [Upload X-ray image]

OpenAI Vision Response:
This appears to be a chest X-ray showing...
The findings suggest...
Recommend consulting with radiologist for...
[Detailed medical image interpretation]
```

---

## 📱 Full Architecture

```
User Question
    ↓
Medical Assistant Chat Interface
    ↓
FastAPI Server (app/main.py)
    ↓
models/interface.py
    ↓
OpenAI API (Online)
    ↓
ChatGPT / Vision Model
    ↓
Response
    ↓
Display in Chat
```

---

## 🔑 API Key Best Practices

✅ **DO:**
- Store in environment variables
- Use .env file for development only
- Rotate key periodically
- Monitor usage

❌ **DON'T:**
- Commit key to git
- Share key with others
- Expose in logs
- Hard-code in files

---

## 📞 Support

### If API Key Issues:
1. Visit: https://platform.openai.com/account/api-keys
2. Generate new key if needed
3. Copy carefully (no spaces)
4. Update environment variable
5. Restart server

### If Technical Issues:
1. Check console logs
2. Verify internet connection
3. Check API key format (starts with `sk-`)
4. Verify Python environment
5. Reinstall requirements: `pip install -r requirements_clean.txt`

---

## ✨ Features Now Available

✅ **Always Current:** Real ChatGPT knowledge (not outdated data)
✅ **Computer Vision:** Medical image analysis with OpenCV
✅ **Natural Language:** Understand medical terminology
✅ **Contextual Answers:** Different answers for different contexts
✅ **Professional Quality:** Healthcare-grade AI responses
✅ **Scalable:** Cloud-based OpenAI infrastructure

---

**Setup Complete! You're now using Online AI + OpenCV** 🚀
