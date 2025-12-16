# -*- coding: utf-8 -*-
"""Simple MCP server that exposes a terminal command execution tool."""
import subprocess
from pathlib import Path
from mcp.server.fastmcp import FastMCP

# Create the FastMCP server instance
mcp = FastMCP("Shell Server")

# Path to the MCP README.md file - the file itself is named "MCP README.md" in Downloads
README_PATHS = [
    Path.home() / "Downloads" / "MCP README.md",
    Path.home() / "Downloads" / "MCP README.MD",
    Path(__file__).parent / "downloads" / "MCP README.md",
    Path(__file__).parent / "downloads" / "MCP README.MD",
]

def find_readme_path() -> Path | None:
    """Find the README.md file from common locations."""
    for path in README_PATHS:
        if path.exists():
            return path
    return None


@mcp.resource("mcp://readme")
def get_readme() -> str:
    """
    Get the MCP README.md file content.
    
    Returns:
        The content of the README.md file
    """
    readme_path = find_readme_path()
    if readme_path is None:
        return "README.md file not found. Please ensure the file exists in the downloads folder or current directory."
    
    try:
        with open(readme_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading README.md: {str(e)}"


@mcp.tool()
def run_terminal_command(command: str) -> str:
    """
    Execute a terminal command and return its output.
    
    Args:
        command: The terminal command to execute
        
    Returns:
        The stdout output of the command, or stderr if the command fails
    """
    try:
        # Run the command and capture output
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30  # 30 second timeout for safety
        )
        
        if result.returncode == 0:
            return result.stdout if result.stdout else "Command executed successfully (no output)"
        else:
            return f"Error (exit code {result.returncode}): {result.stderr}"
    except subprocess.TimeoutExpired:
        return "Error: Command timed out after 30 seconds"
    except Exception as e:
        return f"Error executing command: {str(e)}"


if __name__ == "__main__":
    # Run the server using the CLI
    mcp.run("stdio")
