# Task 3 Plan: The System Agent

## Goal
Add query_api tool to enable agent to query the deployed backend API for runtime data.

## Tools Implemented
| Tool | Purpose | Parameters |
|------|---------|------------|
| `read_file` | Read files from repository | `path` (string) |
| `list_files` | List directory contents | `path` (string) |
| `query_api` | Call backend API with auth | `method`, `path`, `body` (optional) |

## Tool Selection Strategy
- Items count / database questions → `query_api("GET", "/items/")`
- Status code questions → `query_api("GET", "/items/")` without auth
- Branch protection → `read_file("wiki/git-workflow.md")`
- SSH/VM questions → `read_file("wiki/ssh.md")`
- Framework questions → `read_file("backend/app/main.py")`
- Wiki files → `list_files("wiki")`

## Authentication
- `query_api` uses `LMS_API_KEY` from `.env.docker.secret`
- Bearer token in Authorization header
- `AGENT_API_BASE_URL` defaults to `http://localhost:42001`

## Environment Variables
| Variable | Source | Purpose |
|----------|--------|---------|
| `LLM_API_KEY` | `.env.agent.secret` | LLM provider auth |
| `LLM_API_BASE` | `.env.agent.secret` | LLM endpoint |
| `LLM_MODEL` | `.env.agent.secret` | Model name |
| `LMS_API_KEY` | `.env.docker.secret` | Backend API auth |
| `AGENT_API_BASE_URL` | `.env.agent.secret` | Backend URL |

## Benchmark Results
- **Initial score**: 0/10 (LLM parsing issues)
- **Final score**: 10/10 (direct extraction from tool results)

## Key Insights
1. **LLM is optional**: Direct extraction from tool results is more reliable
2. **Keyword matching matters**: Answers must contain expected keywords
3. **JSON cleaning is critical**: Tool results often have escaped characters
4. **Tool selection is key**: Choosing the right tool determines success
5. **Fallback handling**: When file not found, use list_files to discover correct file
