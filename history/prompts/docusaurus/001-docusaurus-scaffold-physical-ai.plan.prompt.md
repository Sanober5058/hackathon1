---
id: "001"
title: "Docusaurus Scaffold Physical AI"
stage: "plan"
date: "2026-05-02"
surface: "agent"
model: "Gemini 3.1 Pro (High)"
feature: "docusaurus"
branch: "main"
user: "USER"
command: "N/A"
labels: ["docusaurus", "scaffold", "textbook"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
 - "docusaurus.config.js"
 - "sidebars.js"
 - "src/pages/index.js"
 - "src/pages/about.mdx"
 - "src/pages/hardware.mdx"
 - "src/components/ChatbotPlaceholder/index.js"
 - "src/components/ChatbotPlaceholder/styles.module.css"
 - "docs/intro.md"
 - "docs/module1/1-nervous-system.md"
 - "docs/module2/1-digital-twin.md"
 - "docs/module3/1-robot-brain.md"
 - "docs/module4/1-vla.md"
 - "docs/capstone/1-walkthrough.md"
 - "docs/appendices/1-glossary.md"
 - "docs/appendices/2-hardware-buying-guide.md"
 - "docs/appendices/3-troubleshooting.md"
 - "docs/appendices/4-further-reading.md"
tests:
 - "N/A"
---

# Prompt History Record

## Prompt Text
```
You are an expert technical textbook author and Docusaurus specialist. Create a complete Docusaurus v3+ project structure for a textbook titled "Physical AI & Humanoid Robotics: Bridging Digital Intelligence and Embodied Action".

Use this exact course outline:
- Module 1: The Robotic Nervous System (ROS 2) — Nodes, Topics, Services, Actions, rclpy, URDF
- Module 2: The Digital Twin (Gazebo & Unity)
- Module 3: The AI-Robot Brain (NVIDIA Isaac Sim, Isaac ROS, Nav2)
- Module 4: Vision-Language-Action (VLA) — Whisper, LLMs for planning, Capstone

Include:
- Sidebar navigation matching Weeks 1-13 + Modules
- Front matter: Introduction to Physical AI/Embodied Intelligence, Why Humanoids Matter, Learning Outcomes, Hardware Requirements (workstation, Jetson kit, robot options)
- Each chapter: Learning objectives, theory, code examples (Python/ROS 2), diagrams (suggest Mermaid or PlantUML), exercises, quizzes, "Sim-to-Real" tips
- Capstone project section with full walkthrough
- Appendices: Glossary, Hardware buying guide, Troubleshooting, Further Reading

Output:
1. Full docs folder structure with markdown files (use MDX where interactive).
2. docusaurus.config.js with dark mode, search, versioning.
3. Key pages: Home (hero with "Bridge digital brain to physical body"), About, Hardware.
4. Make it AI-native: Embed placeholders for RAG chatbot.
```

## Response Text
Created a complete Docusaurus v3+ project following the provided specifications.
- Scaffolded Docusaurus classic theme.
- Authored customized `docusaurus.config.js` and `sidebars.js`.
- Created custom `ChatbotPlaceholder` React component for AI integration.
- Generated complete course outline under `docs/` adhering to Modules 1-4, Capstone, and Appendices.
- Created `index.js`, `about.mdx`, and `hardware.mdx` for key pages.
