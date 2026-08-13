"""
Simple example client that creates small sample image and audio files,
then POSTs them to the local `/process` endpoint and downloads the PDF.

Run after starting the server: `python lab_record_app\app.py`

This script requires `requests` and `Pillow` (PIL). It will create files in
`lab_record_app/examples/samples/`.
"""
import os
import io
import wave
import math
import struct
import requests
from PIL import Image, ImageDraw, ImageFont


BASE = os.path.join(os.path.dirname(__file__), 'samples')
os.makedirs(BASE, exist_ok=True)


def make_sample_image(path):
    img = Image.new('RGB', (800, 600), color='white')
    d = ImageDraw.Draw(img)
    # Use default font; on Windows the PIL default font will work
    text = """Experiment: Hello World

Code:
def hello():
    print('Hello, world!')

Output:
Hello, world!
"""
    d.multiline_text((20, 20), text, fill='black')
    img.save(path)


def make_sample_wav(path, duration_s=2.0, freq=440.0, rate=16000):
    # Generate a simple sine wave as a short sample audio
    n_frames = int(rate * duration_s)
    amplitude = 16000
    with wave.open(path, 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        for i in range(n_frames):
            t = float(i) / rate
            val = int(amplitude * math.sin(2 * math.pi * freq * t))
            data = struct.pack('<h', val)
            wf.writeframesraw(data)


def upload_and_get_pdf(image_path, audio_path, endpoint='http://127.0.0.1:5001/process'):
    files = []
    with open(image_path, 'rb') as fimg:
        files.append(('images', (os.path.basename(image_path), fimg, 'image/png')))
        if audio_path:
            with open(audio_path, 'rb') as fa:
                files.append(('audio', (os.path.basename(audio_path), fa, 'audio/wav')))
                # perform request
                resp = requests.post(endpoint, files=files, stream=True)
        else:
            resp = requests.post(endpoint, files=files, stream=True)

    if resp.status_code == 200:
        out_path = os.path.join(BASE, 'lab_record_downloaded.pdf')
        with open(out_path, 'wb') as outf:
            for chunk in resp.iter_content(8192):
                outf.write(chunk)
        print('Saved PDF to', out_path)
    else:
        print('Server returned', resp.status_code)
        print(resp.text)


def main():
    img_path = os.path.join(BASE, 'sample_note.png')
    wav_path = os.path.join(BASE, 'sample_voice.wav')
    if not os.path.exists(img_path):
        print('Creating sample image...')
        make_sample_image(img_path)
    if not os.path.exists(wav_path):
        print('Creating sample wav...')
        make_sample_wav(wav_path)

    print('Uploading to server...')
    upload_and_get_pdf(img_path, wav_path)


if __name__ == '__main__':
    main()
