# Smart Email + Task Assistant OpenEnv

This is a complete implementation of the **OpenEnv Specification** for an AI Agent that can triage emails, schedule meetings, and resolve calendar conflicts.

## 🌟 Wow Feature: Multi-Step Prioritization
The `hard` task implements a real-world scenario where the AI must balance reading urgent board meeting emails, skipping less important concurrent meetings (Coffee), and flagging overdue vendor invoices within a shifting priority landscape. 

## Features
- **Strict Pydantic schemas**: Well-typed `Observation`, `Action`, and `Reward` models.
- **REST API included**: Built with FastAPI to easily integrate endpoints `/tasks`, `/grader`, and `/baseline`.
- **Pre-configured Baseline Agent**: Run `/baseline` to watch an instance of `gpt-4o` instantly load, plan, and solve the environment logic using structured JSON generation.
- **Production-Ready**: Dockerfile and zero-friction deployment to Hugging Face Spaces.

## Quick Start
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Set API key (if using the baseline agent):
   ```bash
   export OPENAI_API_KEY="sk-..."
   ```
3. Run Local Server:
   ```bash
   uvicorn main:app --reload
   ```

## Deploying to Hugging Face Spaces
This project is pre-configured with a `Dockerfile` utilizing port `7860`.
Simply create a new Docker Space, push this repository, and add your `OPENAI_API_KEY` to the space secrets!
