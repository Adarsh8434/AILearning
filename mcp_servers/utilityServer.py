from datetime import datetime
# Ensure FastMCP is a class in fastmcp; if not, adjust the import accordingly.
from fastmcp import FastMCP  # Change this if FastMCP is in a submodule named fastmcp.py

mcp= FastMCP("Utility Server")

@mcp.tool()   # It is method which will called a decorator and it will implement mcp .
def generate_time():
    """Returns the current date and time in ISO format."""
    return datetime.now().isoformat()