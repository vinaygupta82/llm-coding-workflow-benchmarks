# ⚖️ LLM Coding & Agentic Workflow Benchmarks

A practical collection of evaluation scripts, prompt patterns, and field notes from shipping full-stack AI applications (**AuditSync.ai**, **ResearchExpedite.com**, **eGaadi.com**).

## Model & Tool Selection Matrix (Field Notes)

| Task Type | Primary Choice | Why It Wins | Where It Struggles |
| :--- | :--- | :--- | :--- |
| **Rapid Full-Stack UI & Prototyping** | **Lovable.dev** | Unmatched speed from prompt to deployed React/Tailwind + Supabase app. | Complex multi-file backend state mutations require manual intervention. |
| **Multi-File Refactoring & Debugging** | **Claude (Sonnet / Opus)** | Superior architectural reasoning, cleaner diffs, and strong adherence to system instructions. | Can occasionally over-engineer simple utility functions unless constrained. |
| **Strict JSON / Schema Extraction** | **OpenAI GPT Series** | Reliable structured outputs and predictable function/tool-calling behavior in production pipelines. | Requires tighter prompt guardrails to avoid verbose explanations in prose tasks. |

## Repository Structure
* **`evaluate_structured_output.py`**: Lightweight validation harness to verify strict JSON schema compliance and type safety for data-to-document extraction pipelines.
* **Workflow Findings**: Real-world trade-offs observed when routing tasks between rapid UI builders, reasoning models, and structured extraction APIs.

## Usage
```bash
python evaluate_structured_output.py
```
