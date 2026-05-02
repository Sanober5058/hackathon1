---
sidebar_position: 1
title: Vision-Language-Action (VLA)
---

# Module 4: Vision-Language-Action (VLA)

## Learning Objectives
- Voice processing using Whisper.
- LLMs for high-level task planning.
- Integrating Vision and Language into Action generation.

## Theory

VLA models process visual inputs and natural language commands to generate low-level robot actions. 

```mermaid
sequenceDiagram
    participant User
    participant Whisper
    participant LLM
    participant Robot
    User->>Whisper: Audio Command
    Whisper->>LLM: Text Transcript
    LLM->>Robot: Action Sequence
    Robot->>User: Physical Task Execution
```

## Exercises
- Pass a voice command "Pick up the red block" through Whisper.
- Use a local LLM to convert the text to a sequence of primitive actions.
