# 🔧 Medical Assistant - Troubleshooting Guide

## Problem: "OpenAI and OpenCV doesn't reply clear the error"

This guide helps you diagnose and fix response issues.

---

## ✅ Step 1: Verify OpenAI API Key

### Error: "OPENAI_API_KEY Not Set"

**Cause:** Environment variable not configured

**Fix:**
```powershell
# 1. Get your API key (create if needed):
#    https://platform.openai.com/account/api-keys

# 2. Set environment variable in PowerShell:
$env:OPENAI_API_KEY = "sk-your-actual-key-here"

# 3. Verify it's set:
Write-Output $env:OPENAI_API_KEY

# 4. Start server:
python run_server.py
```

### Error: "Invalid OPENAI_API_KEY format"

**Cause:** Key doesn't start with "sk-"

**Fix:**
1. Check key is copied correctly (no spaces)
2. Key should start with: `sk-`
3. Get correct key from: https://platform.openai.com/account/api-keys

---

## ✅ Step 2: Test OpenAI Connection

### Run Verification Script

```powershell
# Check all system components:
python verify_setup.py

# Expected output:
# ✅ OPENAI_API_KEY is SET
# ✅ OpenCV installed
# ✅ Required packages installed
# ✅ Server is running
# ✅ Connected to OpenAI API successfully
```

### Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| "Authentication Error: Invalid API key" | Wrong or expired key | Get new key from [platform.openai.com](https://platform.openai.com/account/api-keys) |
| "Rate Limited: Too many requests" | Quota exceeded | Wait a few minutes or upgrade plan |
| "Quota Error: Account has no credits" | No payment method | Add payment method in [OpenAI settings](https://platform.openai.com/account/billing/overview) |
| "Connection Error" | No internet or firewall | Check internet, firewall rules |

---

## ✅ Step 3: Test Text Chat

### Test 1: Simple Question

1. Go to: http://localhost:8000
2. Ask: "What is diabetes?"
3. Expected: ChatGPT response about diabetes

### If you get an error:

**Check:**
- ✓ Server running (port 8000)
- ✓ API key set (`$env:OPENAI_API_KEY`)
- ✓ Internet connection working
- ✓ API key starts with "sk-"

**View logs:**
```powershell
# In server terminal, you should see:
# POST /chat/text 200 OK
```

---

## ✅ Step 4: Test Image Upload

### Test 1: Upload Medical Image

1. Go to: http://localhost:8000/chat.html
2. Click "Upload File"
3. Select a medical image (JPG, PNG)
4. Add prompt: "What is this image?"
5. Expected: Vision API analysis

### If image doesn't upload:

**Check:**
- ✓ File format: JPG, PNG, GIF, BMP, WebP
- ✓ File size: Less than 50MB
- ✓ API key set

### If image uploads but no response:

**Likely causes:**
1. API key not set → Set it first
2. API key invalid → Verify key is correct
3. No internet → Check connection
4. Vision API not enabled → Verify account

---

## ✅ Step 5: Test PDF Upload

### Test 1: Upload Medical PDF

1. Go to: http://localhost:8000/chat.html
2. Click "Upload File"
3. Select a medical PDF
4. Add prompt: "Analyze this document"
5. Expected: PDF analysis

### Common PDF Issues:

| Issue | Fix |
|-------|-----|
| "Could not extract text from PDF" | Try different PDF, ensure it's valid |
| "Could not convert PDF to image" | PDF might not have images, text analysis still works |
| No response | Check API key, internet connection |

---

## 🔧 Complete Setup Checklist

Use this to verify everything is configured:

```
ENVIRONMENT:
 [ ] Python 3.8+
 [ ] pip installed
 [ ] OpenAI account created
 [ ] Valid payment method on OpenAI account

PYTHON PACKAGES:
 [ ] fastapi
 [ ] httpx
 [ ] opencv-python
 [ ] numpy
 [ ] pillow
 [ ] pdf2image
 [ ] PyPDF2
 [ ] python-dotenv
 [ ] openai

CONFIGURATION:
 [ ] OPENAI_API_KEY set in PowerShell
 [ ] Key starts with "sk-"
 [ ] Key is not expired
 [ ] No spaces in key

SERVER:
 [ ] Server running on port 8000
 [ ] No error messages in terminal
 [ ] Can access http://localhost:8000

API CONNECTION:
 [ ] Internet connection working
 [ ] No firewall blocking OpenAI
 [ ] API key authenticated successfully
 [ ] Account has available credits
```

---

## 🚀 Quick Start Sequence

If everything is misconfigured, follow this sequence:

### 1. Stop Server
```powershell
# Press Ctrl+C in server terminal
```

### 2. Set API Key
```powershell
$env:OPENAI_API_KEY = "sk-your-key"
Write-Output $env:OPENAI_API_KEY  # Verify it shows
```

### 3. Verify Setup
```powershell
python verify_setup.py
# Should show all ✅ PASS
```

### 4. Start Server
```powershell
python run_server.py
```

### 5. Test
```
Visit: http://localhost:8000
Ask: "Hello, what is your name?"
Expected: ChatGPT response
```

---

## 📞 Getting Help

If you're still stuck:

1. **Check logs:**
   - Server terminal shows request details
   - Look for error messages

2. **Verify API key:**
   ```powershell
   Write-Output $env:OPENAI_API_KEY
   # Should show: sk-... (not empty)
   ```

3. **Test connection:**
   ```powershell
   python verify_setup.py
   # All checks should pass
   ```

4. **Check OpenAI status:**
   - Visit: https://status.openai.com
   - Ensure API is operational

5. **Review API account:**
   - Verify: https://platform.openai.com/account/api-keys
   - Check billing: https://platform.openai.com/account/billing/overview

---

## 📋 Error Message Reference

### Text Chat Errors

```
"OPENAI_API_KEY Not Set!" 
→ Set: $env:OPENAI_API_KEY = "sk-..."

"Invalid OPENAI_API_KEY format"
→ Key must start with "sk-"

"Cannot connect to OpenAI API"
→ Check internet, firewall

"OpenAI Rate Limited"
→ Wait a few minutes, check usage limits

"Invalid API Key"
→ Get new key, verify it's copied correctly
```

### File Upload Errors

```
"File too large (max 50MB)"
→ Use smaller image/PDF

"Please upload a PDF or image file"
→ Use: JPG, PNG, PDF formats

"Could not read image with OpenCV"
→ Try different image format

"Could not extract text from PDF"
→ PDF might be scanned, still works
```

---

## ✨ System Architecture

```
User Browser
    ↓
Flask Web Server (port 8000)
    ↓
FastAPI Endpoints:
    /chat/text → OpenAI Chat API
    /chat/file → OpenCV + OpenAI Vision API
    ↓
OpenAI Cloud APIs:
    gpt-3.5-turbo (text responses)
    gpt-4-vision (image analysis)
```

All communication with OpenAI requires valid API key.
