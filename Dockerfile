FROM python:3.11-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Set environment variables for uv
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

WORKDIR /workspace

# Copy pyrmapi source (parent directory must be included in build context)
# Build from parent dir: docker build -f paper-butler/Dockerfile .
COPY pyrmapi/ /workspace/pyrmapi/

# Copy project files
COPY paper-butler/pyproject.toml paper-butler/uv.lock ./
COPY paper-butler/app/ ./app/

# Install dependencies
RUN uv sync --frozen --no-dev

# Create data directory
RUN mkdir -p /data

# Set working directory to app for module imports
WORKDIR /workspace/app

CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
