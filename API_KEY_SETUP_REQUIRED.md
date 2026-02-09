# 🔑 IMPORTANT: API Key Setup Required

## ⚠️ CRITICAL NEXT STEP

Your system has been reconfigured to use **Online APIs and OpenCV**.

**To make it work, you MUST:**

---

## Step 1️⃣: Get OpenAI API Key

1. Go to: https://platform.openai.com/signup
2. Create account (or login if existing)
3. Go to: https://platform.openai.com/account/api-keys
4. Click "Create new secret key"
5. **Copy and save** the key (format: `sk-...`)

---

## Step 2️⃣: Set Environment Variable

### Open PowerShell and Run:
```powershell
$env:OPENAI_API_KEY = "sk-your-key-here"
```

**Replace `sk-your-key-here` with your actual key**

### Verify It's Set:
```powershell
$env:OPENAI_API_KEY
# Should show: sk-... (your key)
```

---

## Step 3️⃣: Restart Server

```powershell
cd c:\Users\hp\Desktop\medical
python run_server.py
```

---

## Step 4️⃣: Test

Visit: http://127.0.0.1:8000/chat

Ask a question like:
```
What is hypertension?
```

You should get a ChatGPT response!

---

## 📌 Important Notes

### DO THIS NOW
- [x] Get API key
- [x] Set environment variable
- [x] Restart server
- [x] Test chat

### DON'T
- ❌ Share your API key
- ❌ Commit key to git
- ❌ Post key online
- ❌ Use in public code

### COST
- Free tier: $5 credit (enough to test)
- Typical use: ~$2-5/month
- Monitor at: https://platform.openai.com/account/usage

---

## 🆘 Troubleshooting

### Error: "OPENAI_API_KEY not configured"
**Solution:** You forgot to set the environment variable
```powershell
$env:OPENAI_API_KEY = "sk-your-key"
```

### Error: "Invalid API key"
**Solution:** Key was copied incorrectly
- Copy carefully from OpenAI dashboard
- No spaces before/after
- Starts with `sk-`

### Chat shows no response
**Solution:** Check these:
1. Is API key set? `$env:OPENAI_API_KEY`
2. Is server running? (should show "Application startup complete")
3. Do you have internet? (test with ping google.com)
4. Do you have API credits? (check at OpenAI dashboard)

---

## 📞 Support Resources

### OpenAI
- API Keys: https://platform.openai.com/account/api-keys
- Usage: https://platform.openai.com/account/usage
- Docs: https://platform.openai.com/docs
- Support: https://help.openai.com

### This System
- Setup Guide: QUICK_SETUP_ONLINE_API.md
- Technical Guide: ONLINE_API_OPENCV_GUIDE.md
- Status Report: STATUS_REPORT.md
- Summary: RECONFIGURATION_SUMMARY.md

---

## ✅ Once Set Up

Your system will have:
✅ Real ChatGPT responses (not local models)
✅ Medical image analysis with Vision API
✅ OpenCV image processing
✅ Always current information
✅ Professional healthcare-grade quality

---

**Set your API key now to activate the system!** 🚀
