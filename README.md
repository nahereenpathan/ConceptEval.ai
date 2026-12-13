# Intent-Aware Code Review System

Reviews source code against a stated problem statement (functional goals + constraints),
combining deterministic tree-sitter AST analysis with an LLM call for semantic judgement.

## Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then fill in your ANTHROPIC_API_KEY or OPENAI_API_KEY
uvicorn app.main:app --reload
```

Runs at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

Run tests:
```bash
pytest
```

## Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Runs at `http://localhost:5173`.

## Architecture

React frontend → `POST /api/review` → FastAPI backend → tree-sitter AST parser (deterministic
facts: loops, recursion, nesting depth) + prompt constructor → LLM API (Anthropic/OpenAI,
forced to return JSON matching `ReviewReport`) → validated response → dashboard.

See `backend/app/models/responses.py` for the full response schema.
