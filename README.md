# Northline Dark Factory

> Current contents are the 2026-12-07 rehearsal build (trial todo app) proving the four-seat factory end to end. The real hackathon service replaces it during the build window.

A simple command-line TODO application built by the factory agents, packaged with pinned dependencies and containerized for deployment.

## Building and Running

### Locally
```bash
python3 trial-app/todo.py add "Buy milk"
python3 trial-app/todo.py list
python3 trial-app/todo.py done 1
```

### Docker
```bash
docker build -t dark-factory-app .
docker run --rm dark-factory-app add "Docker task"
docker run --rm dark-factory-app list
```

## Running Checks
```bash
trial-app/.venv/bin/pytest trial-app/
```
