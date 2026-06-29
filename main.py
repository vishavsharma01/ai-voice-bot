import os
import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import FileResponse

load_dotenv()
app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "AI Voice Bot backend is running"}

@app.get("/app")
def app_page():
    return FileResponse("index.html")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat")
def chat(request: ChatRequest):
    user_message = request.message.strip()

    if not user_message:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=400,
            detail="GEMINI_API_KEY is missing. Add it in your .env file."
        )

    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": (
                            "You are a helpful AI voice assistant. "
                            "Reply clearly and shortly.\n\n"
                            f"User: {user_message}"
                        )
                    }
                ]
            }
        ]
    }

    api_request = Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )

    try:
        with urlopen(api_request, timeout=30) as response:
            response_data = json.loads(response.read().decode("utf-8"))
            bot_reply = response_data["candidates"][0]["content"]["parts"][0]["text"]
    except HTTPError as error:
        error_body = error.read().decode("utf-8")
        raise HTTPException(
            status_code=error.code,
            detail=f"Gemini API error: {error_body}"
        )
    except (URLError, TimeoutError) as error:
        raise HTTPException(
            status_code=500,
            detail=f"Network error while calling Gemini: {error}"
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=f"AI service error: {error}")

    return {
        "reply": bot_reply
    }
