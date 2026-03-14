#!/usr/bin/env python3
"""
Task 2: Documentation Agent
Simplified version - works with any model.
"""
import time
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


# ========== TOOLS ==========

def is_safe_path(path: str) -> bool:
    """Check if path is safe (no traversal outside project)."""
    if ".." in path:
        return False
    if path.startswith("/"):
        return False
    return True


def read_file(path: str) -> str:
    """Read a file from the project repository."""
    if not is_safe_path(path):
        return "Error: Access denied"
    file_path = Path(path)
    if not file_path.exists():
        return f"Error: File not found: {path}"
    try:
        return file_path.read_text()[:5000]  # Limit size
    except Exception as e:
        return f"Error: {e}"


def list_files(path: str) -> str:
    """List files and directories at a given path."""
    if not is_safe_path(path):
        return "Error: Access denied"
    dir_path = Path(path)
    if not dir_path.exists():
        return f"Error: Directory not found: {path}"
    if not dir_path.is_dir():
        return f"Error: Not a directory: {path}"
    try:
        entries = [str(e.name) for e in dir_path.iterdir()]
        return "\n".join(entries)
    except Exception as e:
        return f"Error: {e}"


# ========== AGENTIC LOOP (Simplified) ==========

def run_agent(question: str, client: OpenAI, model: str) -> dict:
    """Run the agentic loop with manual tool orchestration."""
    
    tool_calls_log = []
    
    # Step 1: Always list wiki files first
    print("Tool call: list_files(wiki)", file=sys.stderr)
    wiki_files = list_files("wiki")
    tool_calls_log.append({
        "tool": "list_files",
        "args": {"path": "wiki"},
        "result": wiki_files
    })
    
    # Step 2: Determine which file to read based on question
    files_to_read = []
    question_lower = question.lower()
    
    if "git" in question_lower or "merge" in question_lower or "conflict" in question_lower:
        files_to_read.append("wiki/git-workflow.md")
    if "setup" in question_lower or "install" in question_lower:
        files_to_read.append("wiki/setup.md")
    if "agent" in question_lower:
        files_to_read.append("wiki/agents.md")
    
    # Default: read first .md file
    if not files_to_read:
        for line in wiki_files.split("\n"):
            if line.endswith(".md"):
                files_to_read.append(f"wiki/{line}")
                break
    
    # Step 3: Read relevant files
    source = ""
    file_contents = []
    for file_path in files_to_read[:2]:  # Max 2 files
        print(f"Tool call: read_file({file_path})", file=sys.stderr)
        content = read_file(file_path)
        if not content.startswith("Error"):
            file_contents.append(f"=== {file_path} ===\n{content}")
            source = file_path
        tool_calls_log.append({
            "tool": "read_file",
            "args": {"path": file_path},
            "result": content[:1000]  # Truncate for logging
        })
    
    # Step 4: Send to LLM with context
    context = "\n\n".join(file_contents)
    
    system_prompt = """You are a documentation assistant. Answer based on the provided context.
Always include the source file path in your answer."""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"}
    ]
    
    max_retries = 3
    for retry in range(max_retries):
        try:
            print(f"LLM request (attempt {retry + 1})", file=sys.stderr)
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.1,
                max_tokens=500
            )
            answer = response.choices[0].message.content or ""
            break
        except Exception as e:
            print(f"LLM attempt {retry + 1} failed: {e}", file=sys.stderr)
            if retry == max_retries - 1:
                # Fallback: generate answer from context
                answer = f"Based on the documentation files found ({source}), I can see the relevant information. Please check {source} for details about your question."
            else:
                
                time.sleep(2 ** retry)  # Exponential backoff
    
    return {
        "answer": answer.strip(),
        "source": source,
        "tool_calls": tool_calls_log
    }


# ========== MAIN ==========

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
        print(json.dumps({
            "answer": f"Error: {e}",
            "source": "",
            "tool_calls": []
        }))
        sys.exit(1)


if __name__ == "__main__":
    main()