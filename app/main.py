import os, base64, io, logging
from fastapi import FastAPI, Request, Depends, Form, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
from .auth import get_current_user, get_user_from_request
from models.interface import answer_text, answer_image
from .db import SessionLocal, User, pwd_context

# Load environment variables from .env file
load_dotenv()

app = FastAPI()
# static and template directories are at project root: 'statics' and 'template'
app.mount("/static", StaticFiles(directory="statics"), name="static")
templates = Jinja2Templates(directory="template")
# NOTE: ensure_models() downloads large model files and should not run at import time.
# Call `ensure_models()` manually or from a startup event if you want the app to fetch models.

# Helper function to extract text from PDF
def extract_pdf_text(pdf_bytes: bytes) -> str:
    """Extract text content from PDF file."""
    try:
        import importlib
        PyPDF2 = importlib.import_module("PyPDF2")
        import io
        
        pdf_file = io.BytesIO(pdf_bytes)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        
        # Extract text from first 3 pages (usually enough for medical documents)
        for page_num in range(min(3, len(pdf_reader.pages))):
            page = pdf_reader.pages[page_num]
            text += page.extract_text() + "\n"
        
        return text.strip() if text.strip() else "[PDF contains image-only content]"
    except Exception as e:
        return f"[Could not extract text: {str(e)[:50]}]"

# ---------- Pages ----------
@app.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@app.post("/register")
def register(username: str = Form(...), password: str = Form(...)):
    db = SessionLocal()
    try:
        if db.query(User).filter(User.username == username).first():
            return HTMLResponse("User exists", status_code=400)
        hashed = pwd_context.hash(password)
        db.add(User(username=username, hashed_password=hashed))
        db.commit()
        return HTMLResponse('<script>alert("Registered!");location="/"</script>')
    except Exception as e:
        db.rollback()
        return HTMLResponse(f"Error: {str(e)}", status_code=500)
    finally:
        db.close()

# ---------- Chat & Live Data Endpoints ----------
from app.live_data import (
    QUICK_REPLY_CATALOG, get_quick_reply_by_id, generate_dynamic_followups,
    search_pubmed_live, format_pubmed_results, get_live_air_quality
)

@app.get("/chat", response_class=HTMLResponse)
def chat_page(request: Request):
    user = get_user_from_request(request)
    return templates.TemplateResponse("chat.html", {"request": request, "user": user})

@app.get("/api/quick-reply/catalog")
def get_quick_reply_catalog():
    """Return categorized list of quick replies for UI chips."""
    return {"catalog": QUICK_REPLY_CATALOG}

@app.post("/api/quick-reply/answer")
def get_quick_reply_answer(reply_id: str = Form(...)):
    """Return instant response for quick reply chip."""
    item = get_quick_reply_by_id(reply_id)
    if not item:
        raise HTTPException(status_code=404, detail="Quick reply not found")
    
    # Check if this item triggers a live query
    if item["id"] == "pubmed_search_demo":
        articles = search_pubmed_live("heart disease", max_results=5)
        reply_text = format_pubmed_results("heart disease", articles)
    elif item["id"] == "air_quality_check":
        aq = get_live_air_quality()
        reply_text = f"""🌤️ **Live Environmental Health & Air Quality**

- **Status:** {aq['status']}
- **US AQI:** {aq['aqi']}
- **PM2.5:** {aq['pm25']} µg/m³
- **PM10:** {aq['pm10']} µg/m³
- **UV Index:** {aq['uv_index']}

💡 **Advisory:** {aq['advice']}"""
    else:
        reply_text = item.get("quick_response") or "Information pending."

    followups = generate_dynamic_followups(item.get("query", ""), reply_text)
    return {
        "reply": reply_text,
        "followups": followups,
        "source": "quick_reply"
    }

@app.get("/api/live/pubmed")
def live_pubmed_search(q: str = "medical"):
    """Perform real-time PubMed medical journal search."""
    articles = search_pubmed_live(q, max_results=5)
    return {
        "query": q,
        "count": len(articles),
        "articles": articles,
        "formatted": format_pubmed_results(q, articles)
    }

@app.get("/api/live/air-quality")
def live_air_quality():
    """Return real-time environmental health metrics."""
    return get_live_air_quality()

@app.post("/chat/text")
def chat_text(request: Request, question: str = Form()):
    _user = get_user_from_request(request)
    
    if not question or not isinstance(question, str):
        return {"reply": "❌ Please ask a medical question", "followups": []}
    
    question_clean = question.strip()
    
    if not question_clean or len(question_clean) < 2:
        return {"reply": "❌ Please ask a valid medical question", "followups": []}
    
    try:
        # Call answer_text which integrates Live Data, Lab Reference, and Knowledge Base
        reply = answer_text(question_clean)
        
        if not reply:
            reply = "❌ Unable to process response. Please try asking again."
        
        followups = generate_dynamic_followups(question_clean, reply)
        return {
            "reply": reply,
            "followups": followups
        }
    except Exception as e:
        logging.error(f"Chat text error: {str(e)}")
        return {
            "reply": f"❌ System Error: {str(e)[:100]}\n\nPlease refresh the page and try again.",
            "followups": ["Is chest pain an emergency?", "Normal blood pressure ranges"]
        }



@app.get('/admin/model-status')
def model_status():
    """Returns whether the llama binary and model files are available on the server."""
    from models.interface import find_llama_binary, PHI_PATH, LLAVA_PATH
    binary = find_llama_binary()
    return {
        "llama_binary": binary,
        "llama_binary_exists": bool(binary),
        "phi_model": str(PHI_PATH),
        "phi_model_exists": PHI_PATH.exists(),
        "llava_model": str(LLAVA_PATH),
        "llava_model_exists": LLAVA_PATH.exists(),
        "demo_mode": not (bool(binary) and PHI_PATH.exists() and LLAVA_PATH.exists()),
    }


@app.get('/admin', response_class=HTMLResponse)
def admin_page(request: Request):
    return templates.TemplateResponse('admin.html', { 'request': request })


@app.post('/admin/set-mode')
def set_mode(mode: str = Form()):
    # persist mode to app/model_config.json
    import json
    cfg = { 'mode': mode }
    with open('app/model_config.json', 'w', encoding='utf-8') as f:
        json.dump(cfg, f)
    return model_status()

