# Med-AI

Med-AI is a medical assistant application that combines conversational AI with medical knowledge support for text questions, image analysis, and PDF document review. The project is designed as a demo-friendly web app that can be run locally and optionally enhanced with OpenAI-powered responses.

## Overview

This repository provides:

- A web-based medical assistant chat interface
- Medical question answering with structured guidance
- Image upload support for visual analysis
- PDF document support for extracting and reviewing text
- Optional AI model integration through OpenAI
- A local demo fallback when no external model is available

> This project is intended for informational and educational use. It does not replace professional medical diagnosis or treatment.

## Features

- Text-based medical Q&A
- Structured responses with explanation, reminders, and recommendations
- Image analysis support
- PDF text extraction support
- User authentication and registration
- Admin endpoints for checking model/runtime status
- Optional OpenAI integration for stronger responses

## Tech Stack

- Python
- FastAPI
- Jinja2 templates
- SQLite for basic user storage
- Optional OpenAI API integration
- Local model support for advanced setups

## Quick Start

### 1. Install dependencies

```powershell
cd C:\Users\hp\Desktop\medical
pip install -r requirements_clean.txt
```

### 2. Start the server

```powershell
python run_server.py
```

### 3. Open the app

Visit:

- http://127.0.0.1:8000/
- http://127.0.0.1:8000/chat

## Optional OpenAI Setup

To enable OpenAI-backed replies, set your API key before launching the server:

```powershell
$env:OPENAI_API_KEY = "sk-your-key-here"
python run_server.py
```

## Project Structure

- app/ - FastAPI application and routes
- data/ - knowledge/data assets
- models/ - model interfaces and helpers
- template/ - HTML templates
- tests/ - test scripts
- scripts/ - helper scripts

## Running Checks

You can verify the application endpoints with:

```powershell
python verify_system.py
```

## Notes

- The demo mode works without an API key.
- For richer local inference, additional model/runtime setup may be required.
- Always consult a healthcare professional for serious medical concerns.

## License

This project is provided for educational and demonstration purposes.
