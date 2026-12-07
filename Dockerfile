FROM python:3.12-slim
WORKDIR /app
COPY trial-app/ ./trial-app/
WORKDIR /app/trial-app
ENTRYPOINT ["python3", "todo.py"]
