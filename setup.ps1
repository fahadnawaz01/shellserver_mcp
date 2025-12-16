# Setup script to create virtual environment
# This automatically handles clearing if needed

# Set environment variable to clear venv if it exists
$env:UV_VENV_CLEAR = "1"

# Sync dependencies
uv sync

