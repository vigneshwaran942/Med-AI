"""Setup instructions for the medical-chatbot project.

1. Clone
git clone https://github.com/yourname/medical-chatbot.git
cd medical-chatbot

2. Create venv
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

3. Install deps
pip install -r requirements.txt

4. Install poppler (PDF → image)
  Ubuntu: sudo apt-get install poppler-utils
  macOS: brew install poppler
  Windows: choco install poppler  OR download binaries and add to PATH

5. Start
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
"""

if __name__ == "__main__":
	# Print the instructions when executed as a script.
	print(__doc__)