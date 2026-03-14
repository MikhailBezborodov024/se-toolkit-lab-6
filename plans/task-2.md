# Task 2 Plan: The Documentation Agent

## Goal
Add tools (read_file, list_files) and agentic loop to agent.py.

## Tools
1. `read_file(path)` — Read file content from project root
2. `list_files(path)` — List directory contents

## Security
- Block path traversal (no `../` in paths)
- Restrict access to project directory only

## Agentic Loop
1. Send question + tool schemas to LLM
2. If LLM returns tool_calls → execute → feed back → repeat
3. If LLM returns text → final answer
4. Max 10 iterations

## Output Format
```json
{
  "answer": "...",
  "source": "wiki/git-workflow.md",
  "tool_calls": [
    {"tool": "list_files", "args": {"path": "wiki"}, "result": "..."}
  ]
}