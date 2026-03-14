# Agent Documentation — Lab 6

## Overview
CLI agent that answers questions by calling LLM via OpenRouter API with tool support.

## Task 1: Basic LLM Call
- **Input**: Question as CLI argument
- **Output**: JSON to stdout: `{"answer": "...", "tool_calls": []}`
- **Model**: google/gemma-3n-e2b-it:free via OpenRouter

## Task 2: Documentation Agent

### Tools
| Tool | Description | Parameters |
|------|-------------|------------|
| `read_file` | Read file content from project | `path` (string) |
| `list_files` | List directory contents | `path` (string) |

### Agentic Loop
1. Call `list_files` to discover wiki files
2. Call `read_file` to read relevant files  
3. Send context to LLM for answer generation
4. Return JSON with answer, source, and tool_calls

### Security
- Path traversal blocked (`../` not allowed)
- Access restricted to project directory only

### Output Format
```json
{
  "answer": "...",
  "source": "wiki/docker.md",
  "tool_calls": [
    {"tool": "list_files", "args": {"path": "wiki"}, "result": "..."},
    {"tool": "read_file", "args": {"path": "wiki/docker.md"}, "result": "..."}
  ]
}