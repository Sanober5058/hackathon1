---
sidebar_position: 5
title: Deployment Guide
---

# RAG Chatbot & Docusaurus Deployment Guide

This guide covers the deployment of the Physical AI Docusaurus textbook (frontend) and the RAG Chatbot (backend).

## Architecture
- **Frontend**: Docusaurus v3 with React components (Deployed on Vercel or GitHub Pages)
- **Backend**: FastAPI Python App (Deployed on Vercel Serverless or Render)
- **Vector DB**: Qdrant Cloud (Managed)
- **Relational DB**: Neon Serverless Postgres (Managed)

---

## 1. Deploying the Backend (FastAPI)

We recommend deploying the FastAPI backend to Vercel as a Serverless Function, or to Render as a Web Service.

### Option A: Render (Web Service)
1. Push the repository to GitHub.
2. In Render, create a new "Web Service" and connect your repo.
3. Set the Root Directory to `backend/`.
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `uvicorn main:app --host 0.0.0.0 --port 10000`
6. Add your Environment Variables:
   - `OPENAI_API_KEY`
   - `QDRANT_URL`
   - `QDRANT_API_KEY`
   - `NEON_DB_URL`

### Option B: Vercel (Serverless)
Add a `vercel.json` to the root of the `backend/` directory:
```json
{
  "builds": [
    { "src": "main.py", "use": "@vercel/python" }
  ],
  "routes": [
    { "src": "/(.*)", "dest": "main.py" }
  ]
}
```
Deploy the `backend` folder via Vercel CLI: `vercel backend/`

---

## 2. Deploying the Frontend (Docusaurus)

### Important Update: API Endpoint
Before deploying, update `src/components/RAGChatbot/index.js` to point to your deployed backend URL instead of `http://localhost:8000/api/chat`.

### Option A: Vercel
1. Import your GitHub repository to Vercel.
2. Vercel will automatically detect the Docusaurus framework.
3. Build Command: `npm run build`
4. Output Directory: `build`
5. Click **Deploy**.

### Option B: GitHub Pages
In `docusaurus.config.js`, ensure `url`, `baseUrl`, `organizationName`, and `projectName` are set correctly.
Run the deployment command:
```bash
GIT_USER=<Your-GitHub-Username> npm run deploy
```

---

## 3. Data Ingestion Operations
Whenever you add new chapters to the textbook:
1. Ensure your `.env` is loaded.
2. Run the ingestion script locally to update Qdrant Cloud:
   ```bash
   cd backend
   python ingest.py
   ```
