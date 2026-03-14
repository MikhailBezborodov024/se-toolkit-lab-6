"""
Task 1 Regression Test
Verifies agent.py outputs valid JSON with required fields.
"""
import subprocess
import json
import sys
from pathlib import Path


def test_agent_basic_output():
    """Test that agent.py returns valid JSON with answer and tool_calls."""
    result = subprocess.run(
        [sys.executable, "agent.py", "What is 2+2?"],
        capture_output=True,
        text=True,
        timeout=70,
        cwd=Path(__file__).parent.parent
    )
    
    assert result.returncode == 0, f"Agent failed: {result.stderr}"
    
    try:
        output = json.loads(result.stdout.strip())
    except json.JSONDecodeError as e:
        raise AssertionError(f"Invalid JSON output: {result.stdout}\nError: {e}")
    
    assert "answer" in output, "Missing 'answer' field"
    assert "tool_calls" in output, "Missing 'tool_calls' field"
    assert isinstance(output["answer"], str), "'answer' must be string"
    assert isinstance(output["tool_calls"], list), "'tool_calls' must be array"
    assert len(output["tool_calls"]) == 0, "'tool_calls' should be empty in Task 1"
    assert len(output["answer"].strip()) > 0, "'answer' should not be empty"
    
    print(f"✅ Test passed: {output['answer'][:50]}...")


if __name__ == "__main__":
    test_agent_basic_output()