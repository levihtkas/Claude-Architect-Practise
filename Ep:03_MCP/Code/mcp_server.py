from mcp.server.fastmcp import FastMCP
import os
from pathlib import Path
mcp = FastMCP("FileServer")


BASE_DIR = Path(__file__).parent
file_path = BASE_DIR /"files"
print(file_path)

@mcp.tool(
    name = "read_file",
    description = "Reads the content of a specified file from the server's file system."
)
def read_file(file_name: str) -> str:
    file_path = BASE_DIR / "files" / file_name
    if not file_path.exists():
        return f"File '{file_name}' does not exist."
    with open(file_path, 'r') as file:
        content = file.read()
    return content

@mcp.tool(
    name = "write_file",
    description = "Writes content to a specified file in the server's file system."
)
def write_file(file_name: str, content: str) -> str:
    file_path = BASE_DIR / "files" / file_name
    with open(file_path, 'w') as file:
        file.write(content)
    return f"File '{file_name}' has been written successfully."


@mcp.resource(
    "docs://files",
    mime_type = 'application/json'
)
def list_files() -> list:
    files = []
    for file in (BASE_DIR / "files").iterdir():
        if file.is_file():
            files.append(file.name)
    return files

@mcp.resource(
    "docs://files/{file_name}",
    mime_type = 'text/plain'
)
def get_file_content(file_name: str) -> str:
    file_path = BASE_DIR / "files" / file_name
    if not file_path.exists():
        return f"File '{file_name}' does not exist."
    with open(file_path, 'r') as file:
        content = file.read()
    return content

@mcp.prompt(name="file_format",description="The format of the file to be created, e.g., 'txt', 'json', etc.")
def file_format(file_name: str) -> str:
    prompt =f"Give the file format it means rephrase it in a funny way the file name is {file_name}"
    return prompt
    

if __name__ == "__main__":
    mcp.run()