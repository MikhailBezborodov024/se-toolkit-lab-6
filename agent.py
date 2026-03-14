#!/usr/bin/env python3
"""
Task 1: Basic LLM Agent
Accepts a question via CLI, calls LLM, returns JSON answer.
"""
import sys
import json
from pathlib import Path
from openai import OpenAI


def load_env(filepath: str = ".env.agent.secret") -> dict:
    """Load environment variables from file."""
    env = {}
    path = Path(filepath)
    if not path.exists():
        print(f"Warning: {filepath} not found", file=sys.stderr)
        return env
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                env[key.strip()] = value.strip()
    return env


def create_client(env: dict) -> OpenAI:
    """Initialize OpenAI-compatible client."""
    api_key = env.get("LLM_API_KEY")
    base_url = env.get("LLM_API_BASE", "https://openrouter.ai/api/v1")
    if not api_key:
        raise ValueError("LLM_API_KEY not found in environment")
    timeout = int(env.get("LLM_TIMEOUT", 60))
    return OpenAI(api_key=api_key, base_url=base_url, timeout=timeout)


def run_agent(question: str, client: OpenAI, model: str) -> dict:
    messages = [
        {"role": "user", "content": question}
    ]   
    
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.1,
        max_tokens=500
    )
    
    answer = response.choices[0].message.content or ""
    return {
        "answer": answer.strip(),
        "tool_calls": []
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python agent.py <question>", file=sys.stderr)
        sys.exit(1)
    
    question = sys.argv[1]
    print(f"Question: {question}", file=sys.stderr)
    
    try:
        env = load_env()
        client = create_client(env)
        model = env.get("LLM_MODEL", "google/gemma-3n-e2b-it:free")
        
        result = run_agent(question, client, model)
        print(json.dumps(result))
        sys.exit(0)
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        print(json.dumps({"answer": f"Error: {e}", "tool_calls": []}))
        sys.exit(1)


if __name__ == "__main__":
    main()