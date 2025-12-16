# Helper script to run the MCP server
# This automatically handles virtual environment clearing if needed

# Set environment variable to clear venv if it exists
$env:UV_VENV_CLEAR = "1"

# Run the server
uv run server.py

