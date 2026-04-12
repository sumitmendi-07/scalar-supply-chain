FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir openenv pydantic pandas uvicorn fastapi
ENV PYTHONPATH=/app

CMD ["python", "server/app.py"]
