# AI Chat Assistant

<img width="1536" height="1024" alt="WhatsApp Image 2026-08-20 at 8 34 48 PM" src="https://github.com/user-attachments/assets/a51281c8-68d2-4aa6-9379-faf8a6477482" />

A Python-based AI chat assistant built with **FastAPI** and the **Anthropic Claude API**. It supports multi-turn conversations through in-memory conversation history and provides a simple web chat interface.

## Features

* Claude-powered conversational AI
* Multi-turn conversation context
* FastAPI REST API
* Request validation & error handling
* Simple HTML/CSS/JavaScript frontend
* Automated tests with mocked LLM calls
* Environment-based API key configuration

<img width="1600" height="982" alt="image" src="https://github.com/user-attachments/assets/2eda1983-63fb-446b-9286-c7815085d06f" />


## Architecture

```text
Frontend
   ↓
FastAPI
   ↓
ChatService
   ↓
LLMService
   ↓
Anthropic Claude API
```

## Tech Stack

**Python | FastAPI | Pydantic | Anthropic SDK | HTML | CSS | JavaScript | Pytest | Git**

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Add your API key to `.env`:

```env
ANTHROPIC_API_KEY=your-api-key
LLM_MODEL=your-model
```

## Run

```bash
python run.py
```

API:

`http://localhost:8000`

Swagger Docs:

`http://localhost:8000/docs`

## API

**GET `/health`**

```json
{"status": "ok"}
```

**POST `/chat`**

```json
{
  "message": "Hello",
  "conversation_id": null
}
```

## Testing

```bash
pytest
```

LLM calls are mocked during testing, so no real API key is required.

## Author

**Ravi Teja**

Python Developer | Generative AI Enthusiast
