# ⚡ ERROR MESSAGES & FIXES - Quick Reference

## Text Chat Errors

### ❌ "OPENAI_API_KEY Not Set!"

**Problem:** No API key configured
**Quick Fix:**
```powershell
$env:OPENAI_API_KEY = "sk-paste-your-key-here"
```

---

### ❌ "Invalid OPENAI_API_KEY format"

**Problem:** Key doesn't start with "sk-"
**Quick Fix:**
1. Get new key: https://platform.openai.com/account/api-keys
2. Copy exactly (no spaces before/after)
3. Set: `$env:OPENAI_API_KEY = "sk-..."`

---

### ❌ "Authentication Error: Invalid API key"

**Problem:** Key is invalid or expired
**Quick Fix:**
1. Check key is correct: https://platform.openai.com/account/api-keys
2. Try new/fresh API key
3. Verify account has valid payment method

---

### ❌ "Cannot connect to OpenAI API"

**Problem:** Network issue
**Quick Fix:**
1. Check internet connection
2. Check firewall isn't blocking OpenAI
3. Restart server: `python run_server.py`

---

### ❌ "Rate Limited: Too many requests"

**Problem:** Hit rate limit
**Quick Fix:**
1. Wait 30 seconds
2. Try again
3. Check usage: https://platform.openai.com/account/usage
4. Upgrade plan if needed

---

### ❌ "Quota Error: Account has no credits"

**Problem:** No API credits
**Quick Fix:**
1. Add payment method: https://platform.openai.com/account/billing
2. Add usage limit: https://platform.openai.com/account/billing/limits
3. Try again

---

## File Upload Errors

### ❌ "File too large (max 50MB)"

**Fix:** Upload smaller file

---

### ❌ "Please upload a PDF or image file"

**Fix:** Use: JPG, PNG, GIF, BMP, WebP, PDF

---

### ❌ "Could not read image with OpenCV"

**Fix:**
1. Try different image format
2. Ensure image file is valid
3. Try smaller image

---

### ❌ "Could not extract text from PDF"

**Fix:**
1. Ensure PDF is valid
2. Try different PDF
3. Note: Scanned PDFs still work (image analysis)

---

## System Errors

### ❌ "Server is NOT running on port 8000"

**Fix:**
```powershell
python run_server.py
```

---

### ❌ Package Import Errors

**Fix:**
```powershell
pip install -r requirements_clean.txt
```

---

## Verification Commands

```powershell
# Check API key
Write-Output $env:OPENAI_API_KEY

# Run full verification
python verify_setup.py

# View server logs
# (Check server terminal)

# Check server status
# Visit: http://localhost:8000
```

---

## The Golden Rule

**Most errors are caused by missing or invalid OPENAI_API_KEY!**

### Always start here:
```powershell
# 1. Get key from: https://platform.openai.com/account/api-keys
# 2. Set it:
$env:OPENAI_API_KEY = "sk-your-actual-key"

# 3. Verify:
Write-Output $env:OPENAI_API_KEY

# 4. Restart server:
python run_server.py

# 5. Test: http://localhost:8000
```

---

## Need More Help?

1. Run: `python verify_setup.py` 
   - Shows all configuration issues
2. Check: [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
   - Detailed explanations
3. View logs:
   - Server terminal output
   - `app/logs/model.log`
