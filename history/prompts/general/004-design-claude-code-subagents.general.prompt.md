---
id: "004"
title: "Design Claude Code Subagents"
stage: "general"
date: "2026-05-02"
surface: "agent"
model: "Gemini 3.1 Pro (High)"
feature: "none"
branch: "main"
user: "USER"
command: "N/A"
labels: ["agents", "orchestration", "skills"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
 - "agent_skills_design.md"
tests:
 - "N/A"
---

# Prompt History Record

## Prompt Text
```
Design reusable Claude Code Subagents for this textbook project:
1. Content Generator Agent (chapter outlines)
2. Code Validator (ROS 2 Python lint + simulation check)
3. Diagram Generator (Mermaid from description)
4. Personalization Agent
5. Quiz Creator

Show how to orchestrate them via skills in Claude Code for maintaining/updating the book.
```

## Response Text
Drafted the `agent_skills_design.md` artifact detailing the Skill architecture for the requested 5 subagents. Provided complete YAML `SKILL.md` configurations for Content Generation, Code Validation, Diagram Generation, Personalization, and Quiz Creation. Documented an orchestration workflow explaining how these agents collaborate sequentially to draft, test, and publish a new chapter (e.g., Lidar Odometry).
