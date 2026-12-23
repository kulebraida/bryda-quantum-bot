import base64
import os
from datetime import datetime, timezone
from pathlib import Path

import requests
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini").strip()
FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY", "").strip()

app = FastAPI(title="Bryda Quantum Bot", version="3.0.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

class AnalyzeText(BaseModel):
    instrument: str = "XAUUSD"
    timeframe: str = "15m"
    notes: str = ""

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")

@app.get("/api/status")
def status():
    return {
        "app": "Bryda Quantum Bot",
        "version": "3.0.0",
        "ai_configured": bool(OPENAI_API_KEY),
        "news_configured": bool(FINNHUB_API_KEY),
        "execution": "disabled",
        "server_time_utc": datetime.now(timezone.utc).isoformat()
    }

def ai_analyze_image(image_data_url: str, instrument: str, timeframe: str, notes: str):
    if not OPENAI_API_KEY:
        raise HTTPException(
            status_code=503,
            detail="AI is not connected yet. The website is online-ready, but an AI provider API key must be added securely by the site owner."
        )
    try:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_API_KEY)
        prompt = (
            "You are an educational technical-analysis assistant. Analyze only what is visible. "
            "Do not invent prices, candles, indicators, news, or certainty. If chart labels are unreadable, say so. "
            "Explain: visible trend/structure, possible support and resistance areas, momentum clues, "
            "what would invalidate the idea, and what additional confirmation is missing. "
            "Give a directional bias only if evidence is clear; otherwise say WAIT/UNCLEAR. "
            "Do not give a guaranteed prediction or claim a statistical win probability. "
            "If asked for a confidence score, give an evidence-quality score from 0-100, not a probability of profit. "
            "Mention that this is educational analysis, not a trade instruction. "
            f"Instrument: {instrument}. Timeframe: {timeframe}. User notes: {notes or 'None'}."
        )
        response = client.responses.create(
            model=OPENAI_MODEL,
            input=[{
                "role": "user",
                "content": [
                    {"type": "input_text", "text": prompt},
                    {"type": "input_image", "image_url": image_data_url}
                ]
            }]
        )
        return response.output_text
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"AI analysis failed: {str(exc)[:240]}")

@app.post("/api/analyze")
async def analyze_chart(
    instrument: str = "XAUUSD",
    timeframe: str = "15m",
    notes: str = "",
    file: UploadFile = File(...)
):
    allowed = {"image/png", "image/jpeg", "image/webp"}
    if file.content_type not in allowed:
        raise HTTPException(status_code=415, detail="Upload a PNG, JPG/JPEG, or WEBP chart screenshot.")
    data = await file.read()
    if len(data) > 8 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="Image must be 8 MB or smaller.")
    encoded = base64.b64encode(data).decode("ascii")
    mime = file.content_type
    data_url = f"data:{mime};base64,{encoded}"
    result = ai_analyze_image(data_url, instrument, timeframe, notes)
    return {"analysis": result, "instrument": instrument, "timeframe": timeframe}

@app.get("/api/news")
def forex_news():
    if not FINNHUB_API_KEY:
        return {
            "connected": False,
            "message": "Live news is not connected. Add FINNHUB_API_KEY in the hosting dashboard.",
            "items": []
        }
    try:
        response = requests.get(
            "https://finnhub.io/api/v1/news",
            params={"category": "forex", "token": FINNHUB_API_KEY},
            timeout=12
        )
        response.raise_for_status()
        raw = response.json()
        items = []
        for item in raw[:20]:
            items.append({
                "headline": item.get("headline", "Untitled"),
                "summary": item.get("summary", ""),
                "source": item.get("source", "Unknown source"),
                "url": item.get("url", ""),
                "datetime": item.get("datetime")
            })
        return {"connected": True, "items": items}
    except Exception:
        raise HTTPException(status_code=502, detail="The news provider could not be reached. Try again later.")

