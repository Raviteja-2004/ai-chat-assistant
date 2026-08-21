# AI Chat Assistant

A Python AI chat assistant built with FastAPI and the Anthropic Claude API.
Accepts user messages, maintains conversation context, and returns AI-generated
responses through a REST API and a simple web frontend.

## Features

- Conversational AI powered by Claude (Anthropic API)
- In-memory conversation history (multi-turn context)
- REST API (`/chat`, `/health`) built with FastAPI
- Request validation and structured error responses
- Simple HTML/CSS/JS chat interface
- Automated tests with mocked LLM calls (no real API key needed to test)

## Architecture

```
Frontend (HTML/JS)  --->  FastAPI (/chat)  --->  ChatService  --->  LLMService  --->  Anthropic API
                                                       |
                                              in-memory conversation history
```

- `app/api/routes.py` — HTTP endpoints, request validation, error mapping
- `app/services/chat_service.py` — conversation history + orchestration
- `app/services/llm_service.py` — Anthropic API integration, error handling
- `app/utils/prompts.py` — system prompt (prompt engineering)
- `app/models/schemas.py` — request/response validation models

## Project Structure

```
ai-chat-assistant/
├── app/
│   ├── main.py            FastAPI app setup
│   ├── config.py           Environment-based settings
│   ├── api/routes.py        /health and /chat endpoints
│   ├── services/
│   │   ├── llm_service.py    Anthropic API calls
│   │   └── chat_service.py    Conversation history
│   ├── models/schemas.py     Pydantic request/response models
│   └── utils/
│       ├── prompts.py        System prompt
│       └── helpers.py         Small utilities
├── tests/                   pytest suite (mocked LLM calls)
├── frontend/                 Static HTML/CSS/JS chat UI
│   └── config.js              Deployed backend URL (edit for deployment)
├── Procfile                  Production start command
├── .env.example
├── requirements.txt
├── run.py                    Entry point (uvicorn)
└── README.md
```

## Tech Stack

Python 3.11+, FastAPI, Uvicorn, Pydantic, Anthropic Python SDK, pytest, httpx.

## Installation

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

## Environment Variables

Copy `.env.example` to `.env` and fill in your own values:

```
ANTHROPIC_API_KEY=your-api-key-here
LLM_MODEL=claude-sonnet-5
```

Never commit `.env` — it is excluded via `.gitignore`.

## Running Locally

```bash
python run.py
```

The API runs at `http://localhost:8000`. Interactive docs at
`http://localhost:8000/docs`.

To use the frontend, open `frontend/index.html` in a browser while the
API is running.

## API Endpoints

### `GET /health`
Returns `{"status": "ok"}`.

### `POST /chat`

**Example Request**
```json
{
  "message": "My name is Ugesh",
  "conversation_id": null
}
```

**Example Response**
```json
{
  "response": "Nice to meet you, Ugesh!",
  "conversation_id": "b6b1e2f0-....."
}
```

Send the returned `conversation_id` on the next request to continue the
same conversation with context.

## Testing

```bash
pytest
```

All tests mock the Anthropic API — no API key or network access is
required to run the test suite.

## Deployment

**Status: prepared for deployment, not yet deployed. This has not been verified yet.**

### Platform: Render

Render is used because it deploys a FastAPI app directly from a Git repo
with no extra config beyond a build and start command, and has a free tier
suitable for a portfolio project.

**Backend (Web Service)**
1. Push this repo to GitHub (see GitHub Preparation below).
2. On Render: New → Web Service → connect the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   (Render sets `$PORT` automatically — this is also captured in `Procfile`.)
5. Add environment variables in the Render dashboard:
   - `ANTHROPIC_API_KEY` = your real key
   - `LLM_MODEL` = `claude-sonnet-5`
   - `ENVIRONMENT` = `production`
   - `CORS_ORIGINS` = the URL of your deployed frontend (not `*`, once you have it)
6. Deploy. Test with `https://<your-service>.onrender.com/health`.

**Frontend (Static Site)**
The frontend is plain HTML/CSS/JS, so it can deploy separately as a static
site (Render Static Site, GitHub Pages, Netlify, etc.) — no build step needed.
1. Deploy the `frontend/` folder as a static site.
2. Edit `frontend/config.js` and set `window.API_BASE_URL` to your deployed
   backend's `/chat` URL, e.g. `https://<your-service>.onrender.com/chat`.
3. Redeploy the static site.

This two-service split (API + static frontend) is the simplest architecture
here — no server-side rendering or shared runtime needed.

### How to verify after deploying
- `GET /health` on the backend URL returns `{"status": "ok"}`
- Open the deployed frontend, send a message, confirm a reply comes back
- Check Render logs for errors if something fails

## Security

- No API keys, passwords, or secrets are hardcoded anywhere in source.
- `ANTHROPIC_API_KEY` is read from the environment only (`app/config.py`).
- `.env` is excluded via `.gitignore` and was never committed.
- Error responses never expose stack traces or internal config
  (see the global exception handler in `app/main.py`).
- In production, set `CORS_ORIGINS` to the actual frontend domain instead
  of `*`.

## Future Improvements

- Persistent storage for conversation history (currently in-memory only,
  cleared on server restart)
- Streaming responses
- Rate limiting per user
