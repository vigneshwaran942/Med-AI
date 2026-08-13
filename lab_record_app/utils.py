import os
import tempfile
import json
import os as _os
try:
    import openai
    _OPENAI_AVAILABLE = True
except Exception:
    _OPENAI_AVAILABLE = False
from PIL import Image
import pytesseract
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4


def extract_text_from_image(path):
    try:
        img = Image.open(path)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        text = pytesseract.image_to_string(img)
        return text.strip()
    except Exception:
        return ""


def transcribe_audio(path):
    # Prefer OpenAI Whisper API if configured, otherwise local whisper or SpeechRecognition
    # OpenAI path: requires environment variable OPENAI_API_KEY
    if _OPENAI_AVAILABLE and _os.environ.get('OPENAI_API_KEY'):
        try:
            openai.api_key = _os.environ.get('OPENAI_API_KEY')
            with open(path, 'rb') as af:
                # Use the Whisper model via OpenAI API if available
                resp = openai.Audio.transcribe('whisper-1', af)
                text = resp.get('text') if isinstance(resp, dict) else None
                if text:
                    return text.strip()
        except Exception:
            pass

    try:
        import whisper
        model = whisper.load_model('small')
        res = model.transcribe(path)
        return res.get('text', '').strip()
    except Exception:
        try:
            import speech_recognition as sr
            from pydub import AudioSegment

            # Ensure WAV input for SpeechRecognition
            if not path.lower().endswith('.wav'):
                with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
                    wav_path = tf.name
                AudioSegment.from_file(path).export(wav_path, format='wav')
            else:
                wav_path = path

            r = sr.Recognizer()
            with sr.AudioFile(wav_path) as source:
                audio = r.record(source)
            return r.recognize_google(audio)
        except Exception:
            return ''


def organize_with_openai(items, audio_text):
    """Call OpenAI to organize extracted texts and produce a structured plan.
    Returns a dict with keys: title, sections (list of {heading, explanation, code, outputs}).
    """
    if not (_OPENAI_AVAILABLE and _os.environ.get('OPENAI_API_KEY')):
        return None
    try:
        openai.api_key = _os.environ.get('OPENAI_API_KEY')
        prompt = {
            'task': 'Organize lab inputs into a lab record structure.',
            'items': items,
            'audio_transcript': audio_text,
            'instructions': 'Return a JSON object with keys: title, sections (array). Each section should have heading, explanation, code (if any), outputs (if any).'
        }
        messages = [
            {"role": "system", "content": "You are an assistant that organizes lab notes, code and outputs into a structured JSON lab record."},
            {"role": "user", "content": json.dumps(prompt)}
        ]
        # Use ChatCompletion-like API
        resp = openai.ChatCompletion.create(model='gpt-4o-mini', messages=messages, max_tokens=1500)
        text = resp['choices'][0]['message']['content']
        # Expect JSON in response; try to parse
        parsed = json.loads(text)
        return parsed
    except Exception:
        return None


def classify_lines(text):
    lines = [l for l in text.splitlines() if l.strip()]
    code_lines = []
    normal_lines = []
    for l in lines:
        if any(k in l for k in [';', '{', '}', 'def ', 'import ', 'printf', 'cout', 'class ', 'public ', 'console.log', '->', '=>', '#include', 'using ']):
            code_lines.append(l)
        else:
            normal_lines.append(l)
    return '\n'.join(normal_lines), '\n'.join(code_lines)


def process_uploads(image_paths, audio_path, out_pdf_path):
    items = []
    for p in image_paths:
        text = extract_text_from_image(p)
        notes, code = classify_lines(text)
        items.append({'filename': os.path.basename(p), 'notes': notes, 'code': code})

    audio_text = ''
    if audio_path:
        audio_text = transcribe_audio(audio_path)

    # Generate PDF
    styles = getSampleStyleSheet()
    # Add a code style for Preformatted blocks
    code_style = ParagraphStyle('Code', parent=styles['BodyText'], fontName='Courier', fontSize=8, leading=10)

    doc = SimpleDocTemplate(out_pdf_path, pagesize=A4)
    flow = []
    flow.append(Paragraph('Lab Record', styles['Title']))
    flow.append(Spacer(1, 12))

    if audio_text:
        flow.append(Paragraph('Audio Transcript', styles['Heading2']))
        flow.append(Paragraph(audio_text, styles['BodyText']))
        flow.append(Spacer(1, 12))

    for i, it in enumerate(items, 1):
        flow.append(Paragraph(f"Image {i}: {it['filename']}", styles['Heading2']))
        if it['notes']:
            flow.append(Paragraph('Notes / Explanation', styles['Heading3']))
            flow.append(Paragraph(it['notes'], styles['BodyText']))
        if it['code']:
            flow.append(Paragraph('Detected Code', styles['Heading3']))
            flow.append(Preformatted(it['code'], code_style))
        flow.append(Spacer(1, 12))

    # Try to organize the document using OpenAI for better alignment
    structured = organize_with_openai(items, audio_text)
    if structured:
        # Replace flow with structured content
        flow = [Paragraph(structured.get('title', 'Lab Record'), styles['Title']), Spacer(1, 12)]
        if structured.get('sections'):
            for sec in structured['sections']:
                heading = sec.get('heading') or 'Section'
                flow.append(Paragraph(heading, styles['Heading2']))
                if sec.get('explanation'):
                    flow.append(Paragraph(sec['explanation'], styles['BodyText']))
                if sec.get('code'):
                    flow.append(Paragraph('Code', styles['Heading3']))
                    flow.append(Preformatted(sec['code'], code_style))
                if sec.get('outputs'):
                    flow.append(Paragraph('Outputs', styles['Heading3']))
                    flow.append(Paragraph(sec['outputs'], styles['BodyText']))
                flow.append(Spacer(1, 12))

    doc.build(flow)
