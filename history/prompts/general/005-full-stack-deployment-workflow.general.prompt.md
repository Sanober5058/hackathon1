---
id: "005"
title: "Full Stack Deployment Workflow"
stage: "general"
date: "2026-05-02"
surface: "agent"
model: "Gemini 3.1 Pro (High)"
feature: "none"
branch: "main"
user: "USER"
command: "N/A"
labels: ["deployment", "github-actions", "vercel"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
 - ".github/workflows/deploy-full-stack.yml"
tests:
 - "N/A"
---

# Prompt History Record

## Prompt Text
```
Provide complete GitHub Actions workflow for deploying Docusaurus to GitHub Pages + integrating FastAPI backend (separate service or Vercel).
Include environment variables for API keys, Qdrant, Neon.
```

## Response Text
Created `.github/workflows/deploy-full-stack.yml`. This workflow runs on pushes to `main` and splits into two jobs:
1. `deploy-frontend`: Builds the Docusaurus site and publishes it to GitHub Pages using `peaceiris/actions-gh-pages`. It accepts a `PRODUCTION_API_URL` secret.
2. `deploy-backend`: Uses the Vercel CLI to securely pull, build, and deploy the FastAPI backend to Vercel Serverless. It outlines the required Vercel token secrets (`VERCEL_TOKEN`, `VERCEL_ORG_ID`, `VERCEL_PROJECT_ID`) and documents the expected environment variables for the dashboard (`OPENAI_API_KEY`, `QDRANT_URL`, `QDRANT_API_KEY`, `NEON_DB_URL`).
