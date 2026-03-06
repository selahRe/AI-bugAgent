# docker build -t ai-assistant-test .
# docker run --rm ai-assistant-test pytest

import subprocess

def test_docker_runs_main():
    build = subprocess.run([
        "docker", "build", "-t", "ai-assistant-test", "."
    ], capture_output=True, text=True)
    assert build.returncode == 0, f"Build failed: {build.stderr}"

    run = subprocess.run([
        "docker", "run", "--rm", "ai-assistant-test", "python", "src/main.py"
    ], capture_output=True, text=True)
    assert run.returncode == 0, f"Run failed: {run.stderr}"
    assert run.stdout.strip() == "Hello from main.py!"