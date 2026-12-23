# Bryda Quantum Bot — Version 3.0

A deployable educational forex chart-review website with:
- Mobile-friendly browser interface.
- Chart screenshot upload (PNG/JPG/WEBP, max 8 MB).
- Optional AI vision analysis using a server-side OpenAI API key.
- Optional forex headlines using a Finnhub API key.
- East Africa Time display for news timestamps.
- No broker connection, automatic orders, account access, or execution.

## Important: what works before API keys are added?
The website itself runs and can be deployed publicly. The status panel explains which services are connected. Chart analysis returns a clear setup message until `OPENAI_API_KEY` is configured. The news desk displays a clear notice until `FINNHUB_API_KEY` is configured. It does not fabricate analysis or headlines.

## Deploy publicly (no coding required after setup)

1. Download and extract this ZIP.
2. Create a GitHub account with help from a trusted adult if needed, create a new repository, and upload the extracted project files.
3. Create a Render account and choose **New + → Blueprint**.
4. Connect the GitHub repository containing `render.yaml`.
5. Render reads `render.yaml`, installs dependencies, and starts the web service.
6. After deployment, Render provides a public `https://...onrender.com` address. Open that address in Chrome on your phone.

The first deployment may take a few minutes. Free hosting may sleep when unused and take a little time to wake up.

## Turn on AI chart analysis
1. Obtain an API key from an AI provider that supports image input and the OpenAI Python SDK/Responses API.
2. In Render, open your service → **Environment**.
3. Add `OPENAI_API_KEY` and, if needed, set `OPENAI_MODEL` to a model enabled for your account that supports image input.
4. Save changes and redeploy.

Never put an API key in `static/index.html`, screenshots, public messages, or a public GitHub repository. Keep it only in the host's secret environment settings. API usage may incur charges; set a spending limit and get a trusted adult to review billing before enabling paid services.

## Turn on forex headlines
1. Obtain a Finnhub API key and check its current plan/endpoint access.
2. Add `FINNHUB_API_KEY` in Render → Environment.
3. Save and redeploy.

## Run locally
Python 3.10+ recommended.

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000`.

## Safety and limitations
- An AI evidence-quality score is not a win probability.
- Chart interpretation can be wrong, incomplete, or delayed.
- News coverage depends on the provider and may omit events.
- No entry, stop-loss, or take-profit is guaranteed.
- The app is educational and does not place trades.
- Do not upload images containing private account or personal information.
