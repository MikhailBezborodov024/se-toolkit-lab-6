# Agent Documentation — Lab 6

## Overview
CLI agent that answers questions by calling LLM via OpenRouter API.

## Task 1: Basic LLM Call
- **Input**: Question as CLI argument
- **Output**: JSON to stdout: `{"answer": "...", "tool_calls": []}`

## Configuration
| Variable | Description | Example |
|----------|-------------|---------|
| `LLM_API_KEY` | OpenRouter API key | `sk-or-v1-...` |
| `LLM_API_BASE` | API endpoint | `https://openrouter.ai/api/v1` |
| `LLM_MODEL` | Model name | `google/gemma-3n-e2b-it:free` |
| `LLM_TIMEOUT` | Timeout in seconds | `60` |

## Usage
```bash
uv run agent.py "What does REST stand for?"