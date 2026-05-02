---
id: "003"
title: "Build RAG Chatbot Integration"
stage: "feature"
date: "2026-05-02"
surface: "agent"
model: "Gemini 3.1 Pro (High)"
feature: "chatbot"
branch: "main"
user: "USER"
command: "N/A"
labels: ["rag", "fastapi", "docusaurus", "chatbot"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
 - "backend/requirements.txt"
 - "backend/main.py"
 - "backend/ingest.py"
 - "src/components/RAGChatbot/index.js"
 - "src/components/RAGChatbot/styles.module.css"
 - "src/theme/Root.js"
 - "src/pages/index.js"
 - "docs/deployment-guide.md"
tests:
 - "N/A"
---

# Prompt History Record

## Prompt Text
```
Build a Retrieval-Augmented Generation chatbot for the Docusaurus Physical AI textbook.

Tech stack: FastAPI backend, Qdrant Cloud (vector DB), Neon Serverless Postgres (metadata/users), OpenAI Agents / ChatKit SDK.

Features:
- Answer questions from entire book content
- "Answer based only on selected text" mode (user highlights paragraph)
- Cite specific chapters/sections
- Personalization: Use user background (from auth) to tailor responses (e.g., "For Jetson users...")
- Embed as React component in Docusaurus (floating chat button, sidebar)

Provide:
- Full FastAPI code with endpoints
- Document ingestion script (chunk markdown from /docs)
- Qdrant collection setup
- Frontend React component with shadcn/ui or similar
- Deployment instructions for Vercel / GitHub Pages hybrid
```

## Response Text
Implemented the complete RAG Chatbot feature stack:
1.  **Backend (FastAPI):** Wrote `backend/main.py` with an `/api/chat` endpoint handling standard RAG search queries via Qdrant and Contextual mode based on user's selected text. Includes stub for fetching user profiles from Neon DB.
2.  **Ingestion Script:** Wrote `backend/ingest.py` which chunks the markdown content of `docs/`, uses OpenAI `text-embedding-3-small`, and upserts vectors and metadata (chapter, section) to Qdrant.
3.  **Frontend Component:** Replaced the previous placeholder with a functional `RAGChatbot` React component that makes HTTP calls to the backend, parses `window.getSelection()` for contextual queries, and persists globally via `src/theme/Root.js`.
4.  **Deployment Guide:** Created `docs/deployment-guide.md` with instructions for deploying the Docusaurus frontend on Vercel/GitHub Pages and the FastAPI backend on Render/Vercel.
