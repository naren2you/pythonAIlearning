FROM python:3.12-slim

# Copy uv binary from Astral's official image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Install production dependencies from lockfile first (cached layer)
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

# Copy the Day 5 FastAPI application
COPY day5/ ./day5/

# Run FastAPI in production mode on port 8000
CMD ["/app/.venv/bin/fastapi", "run", "day5/main.py", "--port", "8000", "--host", "0.0.0.0"]