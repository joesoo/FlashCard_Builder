# AGENTS.md

## Project Overview
**FlashCard_Builder** is a portable, local-first, AI-assisted FlashCard Builder with a Markdown RAG (Retrieval-Augmented Generation) backend powered by Ollama.

---

## Repository Structure

```text
FlashCard_Builder/
├── .gitignore                 # Root gitignore (Python, Node/Vite, SQLite *.db)
├── AGENTS.md                  # Project guidelines and current state
├── frontend/                  # React + TypeScript + Vite + Tailwind CSS
│   ├── index.html
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── tsconfig.json
│   └── src/
│       ├── index.tsx          # Entry point with BrowserRouter
│       ├── App.tsx            # Navbar + React Router Routes
│       ├── index.css          # Tailwind directives
│       ├── components/
│       │   └── Navbar.tsx     # Home (icon), Chat, Build, Settings (icon)
│       └── pages/
│           ├── Home.tsx
│           └── NotFound.tsx
└── backend/                   # Python + Flask + SQLAlchemy + Pydantic + Ollama
    ├── app.py                 # Flask + flaskmcp entrypoint, CORS, init_db()
    ├── config.py              # Env-based configuration
    ├── requirements.txt
    ├── .env.example
    ├── data/                  # Local SQLite database (rag.db, gitignored)
    ├── db/
    │   ├── __init__.py        # MUST remain empty
    │   ├── connection.py      # SQLAlchemy engine & SessionLocal
    │   ├── models.py          # SQLAlchemy 2.0 ORM models (Document, Chunk)
    │   └── schema.py          # Pydantic v2 schemas & init_db()
    ├── routes/
    │   ├── __init__.py        # MUST remain empty
    │   └── health.py          # /api/health
    ├── agents/
    │   ├── __init__.py        # MUST remain empty
    │   └── agent.py
    └── mcp/
        ├── __init__.py        # MUST remain empty
        └── server.py          # flaskmcp tools
```

---

## Current State

### Frontend (`frontend/`)
- **Build tool:** Vite (`npm run dev` / `npm start` on `http://localhost:5173`, `npm run build` runs `tsc && vite build`).
- **Stack:** React 19, TypeScript, Tailwind CSS v3, `react-router-dom` v6, `react-icons`.
- **Routing:** `BrowserRouter` in `src/index.tsx`; `<Navbar />` + `<Routes>` in `src/App.tsx`. Currently implements `/` (`Home`) and `*` (`NotFound`); `/chat`, `/build`, and `/settings` routes are linked in the navbar and ready to be implemented.
- **Note:** Unit test libraries and `reportWebVitals` were intentionally removed for now.

### Backend (`backend/`)
- **Stack:** Python 3.13 (`backend/env`), Flask, `flask-cors`, `flaskmcp`, `ollama`, SQLAlchemy 2.0, Pydantic v2.
- **Database:** Portable local SQLite file at `backend/data/rag.db` (configurable via `DATABASE_PATH`).
  - ORM tables in `backend/db/models.py`: `Document` (`documents`) and `Chunk` (`chunks`, with `embedding` stored as a JSON float list and `ON DELETE CASCADE`).
  - Pydantic v2 schemas in `backend/db/schema.py`: `DocumentCreate`, `DocumentRead`, `ChunkCreate`, `ChunkRead`.
- **LLM / Embeddings:** Local Ollama (`OLLAMA_BASE_URL=http://localhost:11434`, `OLLAMA_MODEL=llama3.1`, `OLLAMA_EMBED_MODEL=nomic-embed-text`, `EMBEDDING_DIM=768`).

---

## Coding Standards & Rules

1. **Keep code clean and minimal.**
   - Prefer simple, direct implementations over heavy abstractions, unnecessary wrappers, or framework boilerplate.
2. **Never use raw SQL queries.**
   - Always define tables with SQLAlchemy 2.0 ORM models (`backend/db/models.py`) and query/mutate through SQLAlchemy sessions (`SessionLocal`).
   - Always validate and serialize data with Pydantic v2 schemas (`backend/db/schema.py`).
3. **Keep every `__init__.py` file completely empty.**
   - Do not add re-exports, `__all__`, or initialization logic to any `__init__.py`.
   - Always import directly from the defining module (e.g., `from db.models import Document, Chunk`, `from db.connection import SessionLocal`, `from db.schema import init_db`).
4. **Frontend conventions.**
   - Use TypeScript (`.ts` / `.tsx`) and Tailwind CSS utility classes.
   - Use `react-icons` for icons and `<Link>` / `<NavLink>` (styled as buttons when needed) for React Router navigation.
5. **Portability & Git hygiene.**
   - Keep all ignore rules in the single root `.gitignore` (no nested `.gitignore` files).
   - Never commit `.env` files, `node_modules/`, `dist/`, or SQLite `*.db*` files.

---

## Common Commands

```bash
# Frontend
cd frontend
npm run dev       # Start Vite dev server (http://localhost:5173)
npm run build     # Type-check (tsc) and build production bundle

# Backend
cd backend
./env/bin/python app.py   # Start Flask server (http://localhost:5000)
```
