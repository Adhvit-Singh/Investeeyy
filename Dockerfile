FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY investeeyy ./investeeyy
COPY data ./data
COPY api.py app.py ./

# Download the model at build time so the container starts fast.
RUN python -c "from investeeyy.embedder import FastEmbedEmbedder; FastEmbedEmbedder()"

EXPOSE 8000
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
