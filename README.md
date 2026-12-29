# Bryda Quantum Bot V5

## What V5 adds
- Gemini chart-image explanations (requires `GEMINI_API_KEY`).
- Finnhub quote dashboard for supported symbols (requires `FINNHUB_API_KEY` and provider symbol access).
- Seven-day economic calendar.
- Forex headline feed and Gemini educational news-impact briefing.
- Uganda/EAT display for supplied event and headline timestamps.
- No broker connection, real-money execution, personalised entries, or guaranteed signals.

## Deploy update to existing Render service
1. Download and extract this ZIP.
2. Upload/replace the project files in the GitHub repository `kulebraida/bryda-quantum-bot` (keep `app.py`, `requirements.txt`, `render.yaml`, and `static/index.html` at repository root / correct static folder).
3. In Render, open the existing `bryda-quantum-bot` web service and use Manual Deploy → Deploy latest commit.
4. In Render → Environment, add:
   - `GEMINI_API_KEY` = your Google AI Studio Gemini key
   - `GEMINI_MODEL` = `gemini-2.5-flash`
   - `FINNHUB_API_KEY` = your Finnhub key
5. Save changes and redeploy. Never put API keys in GitHub, screenshots, or browser code.

## Notes
Finnhub's free plan, symbol coverage, rate limits, and economic-calendar availability may restrict results. Some OANDA symbols may not be enabled on your plan. A connected API key does not guarantee every instrument/event is available. The app shows unavailable data rather than inventing it.
