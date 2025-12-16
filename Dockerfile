# Use Python base image with uv
FROM python:3.12-slim

# Copy uv binary from the official uv image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set working directory
WORKDIR /app

# Copy dependency files first for better caching
COPY uv.lock pyproject.toml ./

# Install dependencies using uv sync
# This creates the virtual environment and installs all dependencies
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-install-project

# Copy the rest of the project files
COPY . .

# Install the project itself
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked

# Run the MCP server using uv run
CMD ["uv", "run", "server.py"]

