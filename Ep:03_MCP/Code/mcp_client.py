import asyncio
from typing import Any
from typing import Any
from wsgiref import types

from mcp.client.stdio import stdio_client
from mcp import ClientSession,StdioServerParameters

import json
from pydantic import AnyUrl


async def main():
    server_params = StdioServerParameters(
        command="python3",
        args=["mcp_server.py"]
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            # Example usage of the read_file tool
            file_content = await session.call_tool("read_file", arguments={
        "file_name": "sample.txt"
    })
            print(f"Content of sample.txt: {file_content}")
            tools = await session.list_tools()
            print(f"Available tools: {tools}")
 
 
async def list_prompts(self) -> list:
    return await self.session().list_prompts()

async def get_prompt(self, name: str,args: dict[str,str]) -> str:
    return await self.session().get_prompt(name, args).messages


async def read_resource(self, uri: str) -> Any:
    result = await self.session().read_resource(AnyUrl(uri))
    resource = result.contents[0]
    
    if isinstance(resource, types.TextResourceContents):
        if resource.mimeType == "application/json":
            return json.loads(resource.text)
    
    return resource.text

           
if __name__ == "__main__":
    asyncio.run(main())
    