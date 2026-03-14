# Task 1 Plan: Basic LLM Call Agent

## Goal
Create `agent.py` that accepts a question via CLI and returns JSON answer from LLM.

## LLM Provider
- **Provider**: OpenRouter
- **Model**: `google/gemma-3n-e2b-it:free`
- **API**: OpenAI-compatible endpoint

## Architecture
User Input (CLI) → agent.py → OpenRouter API → JSON Response

## Implementation Steps
1. Load environment variables from `.env.agent.secret`
2. Initialize OpenAI client with `base_url` and `api_key`
3. Parse CLI argument (question)
4. Send chat completion request to LLM
5. Extract response and format as JSON
6. Output to stdout (only JSON), errors to stderr

## Output Format
```json
{
  "answer": "Response from LLM",
  "tool_calls": []
}