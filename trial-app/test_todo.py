import os
import subprocess
import sys
import tempfile
import pytest

@pytest.fixture
def temp_todo_file():
    fd, path = tempfile.mkstemp()
    os.close(fd)
    os.environ["TODO_FILE"] = path
    yield path
    if os.path.exists(path):
        os.remove(path)

def test_add_and_list(temp_todo_file):
    res = subprocess.run([sys.executable, "todo.py", "add", "Buy", "milk"], cwd="trial-app", capture_output=True, text=True)
    assert res.returncode == 0
    assert "Added todo 1: Buy milk" in res.stdout

    res = subprocess.run([sys.executable, "todo.py", "list"], cwd="trial-app", capture_output=True, text=True)
    assert res.returncode == 0
    assert "[ ] 1: Buy milk" in res.stdout

def test_done_command(temp_todo_file):
    subprocess.run([sys.executable, "todo.py", "add", "Test", "task"], cwd="trial-app", capture_output=True, text=True)
    
    res = subprocess.run([sys.executable, "todo.py", "done", "1"], cwd="trial-app", capture_output=True, text=True)
    assert res.returncode == 0
    assert "Marked todo 1 as done." in res.stdout

    res = subprocess.run([sys.executable, "todo.py", "list"], cwd="trial-app", capture_output=True, text=True)
    assert res.returncode == 0
    assert "[x] 1: Test task" in res.stdout
