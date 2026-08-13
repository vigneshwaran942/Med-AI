import os
import uuid
from flask import Flask, request, render_template, send_file
from dotenv import load_dotenv
from lab_record_app.utils import process_uploads

# Load environment variables from .env in the package directory if present
BASE_DIR = os.path.dirname(__file__)
load_dotenv(os.path.join(BASE_DIR, '.env'))

UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = Flask(__name__, template_folder=os.path.join(BASE_DIR, "templates"))


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/process', methods=['POST'])
def process():
    session_id = str(uuid.uuid4())
    session_dir = os.path.join(UPLOAD_DIR, session_id)
    os.makedirs(session_dir, exist_ok=True)

    images = request.files.getlist('images')
    audio = request.files.get('audio')

    saved_images = []
    for f in images:
        if f and f.filename:
            path = os.path.join(session_dir, f.filename)
            f.save(path)
            saved_images.append(path)

    saved_audio = None
    if audio and audio.filename:
        audio_path = os.path.join(session_dir, audio.filename)
        audio.save(audio_path)
        saved_audio = audio_path

    pdf_path = os.path.join(session_dir, 'lab_record.pdf')
    process_uploads(saved_images, saved_audio, pdf_path)

    return send_file(pdf_path, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True, port=5001)
