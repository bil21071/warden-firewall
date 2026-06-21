FROM python:3.11-slim

WORKDIR /app

# Install dependencies first for better layer caching
COPY pyproject.toml ./
RUN pip install --no-cache-dir ".[dev]" || pip install --no-cache-dir \
    fastapi "uvicorn[standard]" pydantic pyyaml

# Copy the source
COPY warden/ ./warden/
COPY policies/ ./policies/

EXPOSE 8080

# Healthcheck hits the API's /healthz
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
    CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://localhost:8080/healthz').status==200 else 1)"

CMD ["uvicorn", "warden.main:app", "--host", "0.0.0.0", "--port", "8080"]
