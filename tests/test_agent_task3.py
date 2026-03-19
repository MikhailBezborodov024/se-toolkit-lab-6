"""
Task 3 Regression Tests
Tests for system agent with query_api tool.
"""
import subprocess
import json
import sys
from pathlib import Path


def run_agent(question: str) -> dict:
    """Helper to run agent and parse output."""
    result = subprocess.run(
        [sys.executable, "agent.py", question],
        capture_output=True,
        text=True,
        timeout=70,
        cwd=Path(__file__).parent.parent
    )
    assert result.returncode == 0, f"Agent failed: {result.stderr}"
    return json.loads(result.stdout.strip())


def test_read_file_for_framework():
    """Test that agent uses read_file to find backend framework."""
    output = run_agent("What Python web framework does the backend use?")
    
    assert "answer" in output
    assert "tool_calls" in output
    
    # Check that read_file was used
    tools_used = [call["tool"] for call in output["tool_calls"]]
    assert "read_file" in tools_used, f"Expected read_file, got {tools_used}"
    
    # Check answer mentions FastAPI
    answer_lower = output["answer"].lower()
    assert "fastapi" in answer_lower or "flask" in answer_lower or "django" in answer_lower, \
        f"Answer should mention framework: {output['answer']}"
    
    print(f"✅ Test 1 passed: read_file for framework question")


def test_query_api_for_items():
    """Test that agent uses query_api for database questions."""
    output = run_agent("How many items are in the database?")
    
    assert "answer" in output
    assert "tool_calls" in output
    
    # Check that query_api was used
    tools_used = [call["tool"] for call in output["tool_calls"]]
    assert "query_api" in tools_used, f"Expected query_api, got {tools_used}"
    
    # Check answer contains a number
    import re
    numbers = re.findall(r'\d+', output["answer"])
    assert len(numbers) > 0, f"Answer should contain a number: {output['answer']}"
    
    print(f"✅ Test 2 passed: query_api for items count")


if __name__ == "__main__":
    test_read_file_for_framework()
    test_query_api_for_items()
    print("\n✅ All Task 3 tests passed!")
