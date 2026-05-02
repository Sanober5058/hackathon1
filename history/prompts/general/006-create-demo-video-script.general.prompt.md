---
id: "006"
title: "Create Demo Video Script"
stage: "general"
date: "2026-05-02"
surface: "agent"
model: "Gemini 3.1 Pro (High)"
feature: "none"
branch: "main"
user: "USER"
command: "N/A"
labels: ["script", "video", "content"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
 - "demo_video_script.md"
tests:
 - "N/A"
---

# Prompt History Record

## Prompt Text
```
Write a script for a <90s demo video:
0-10s: Hero landing + book intro
10-40s: Navigate modules, show interactive code
40-60s: RAG chatbot demo (question + selected text)
60-75s: Login → personalization + Urdu translation
75-90s: Capstone overview + call to action
Suggest visuals and NotebookLM voiceover style.
```

## Response Text
Authored a <90s demo video script using the requested "NotebookLM" podcast/explanatory voiceover style. Structured the script into strict time-blocks matching the prompt. Included specific visual cues for screen recordings (e.g., panning across Docusaurus dark mode, interacting with the chatbot, UI splitting for Urdu translation) to accompany the enthusiastic voiceover.
