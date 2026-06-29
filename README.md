# AI Voice Bot

A student mini project built with Python FastAPI, Gemini API, browser speech recognition, and text-to-speech.

## Features

- FastAPI backend
- Gemini AI response generation
- Modern chat UI
- Voice input using browser speech recognition
- Voice output using browser text-to-speech
- Deploy-ready configuration for Render

## Run Locally

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```txt
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash
```

Start the server:

```bash
uvicorn main:app --reload
```

Open:

```txt
http://127.0.0.1:8000/app
```

## Deploy On Render

Use these settings:

- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

Add environment variables on Render:

```txt
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash
```

## Resume Line

Built and deployed an AI voice chatbot using Python FastAPI, Gemini API, browser speech recognition, and text-to-speech with a responsive web interface.
