FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir openenv pydantic pandas uvicorn fastapi
RUN pip install -e .
ENV PYTHONPATH=/app
CMD ["python","main.py"]
