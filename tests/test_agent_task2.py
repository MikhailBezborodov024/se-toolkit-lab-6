"""
Task 2 Regression Tests
Tests for documentation agent with tools.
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


def test_list_files_tool():
    """Test that agent uses list_files for wiki questions."""
    output = run_agent("What files are in the wiki?")
    
    assert "answer" in output, "Missing 'answer' field"
    assert "source" in output, "Missing 'source' field"
    assert "tool_calls" in output, "Missing 'tool_calls' field"
    assert isinstance(output["tool_calls"], list), "'tool_calls' must be array"
    
    # Check that list_files was called
    tools_used = [call["tool"] for call in output["tool_calls"]]
    assert "list_files" in tools_used, f"Expected list_files, got {tools_used}"
    
    # Check source is populated
    assert len(output["source"]) > 0, "Source should not be empty"
    
    print(f"✅ Test 1 passed: list_files tool works")


def test_read_file_tool():
    """Test that agent uses read_file and populates tool_calls correctly."""
    output = run_agent("Tell me about Docker")
    
    assert "answer" in output
    assert "source" in output
    assert "tool_calls" in output
    
    # Check tool_calls structure
    if len(output["tool_calls"]) > 0:
        call = output["tool_calls"][0]
        assert "tool" in call, "Missing 'tool' field"
        assert "args" in call, "Missing 'args' field"
        assert "result" in call, "Missing 'result' field"
    
    # Check that read_file was called
    tools_used = [call["tool"] for call in output["tool_calls"]]
    assert "read_file" in tools_used, f"Expected read_file, got {tools_used}"
    
    print(f"✅ Test 2 passed: read_file tool works")


if __name__ == "__main__":
    test_list_files_tool()
    test_read_file_tool()
    print("\n✅ All Task 2 tests passed!")
