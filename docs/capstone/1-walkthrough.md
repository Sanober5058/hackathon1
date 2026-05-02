---
sidebar_position: 1
title: Capstone Walkthrough
---

# Capstone Project: End-to-End Embodied AI

In this capstone, you will put everything together to build a complete embodied AI system.

## Project Scope
Your robot must be able to:
1. Listen to a natural language command.
2. Formulate a plan using an LLM.
3. Navigate to a target location using Nav2.
4. Pick up an object using inverse kinematics.

## Walkthrough

### Step 1: Voice Command
Initialize the Whisper node and test audio ingestion.

### Step 2: LLM Planning
Connect the Whisper output to your local LLM node. Prompt the LLM to output a JSON array of actions.

### Step 3: Execution
Write an orchestrator node that takes the JSON array and sequentially calls ROS 2 Action Servers for navigation and manipulation.
