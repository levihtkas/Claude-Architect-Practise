import asyncio
from mcp.client.stdio import stdio_client
from mcp import ClientSession,StdioServerParameters

class MCPClientManager:
    def __init__(self):
        self.session = None
        self.stdio_context = None
        self.client_context = None
    
    async def connect(self):
        self.stdio_context = StdioServerParameters(
            command="python3",
            args=["mcp_server.py"]
        )
        self.stdio_context = stdio_client(self.stdio_context)

        read,  write = await self.stdio_context.__aenter__()
        self.session = await ClientSession(read,  write).__aenter__()
        await self.session.initialize()
        print("Connected to MCP server.")
    async def disconnect(self):
        if self.session:
            await self.session.__aexit__(None, None, None)
            await self.stdio_context.__aexit__(None, None, None)
            print("Disconnected from MCP server.")
            
    async def call_tool(self, tool_name: str, arguments: dict):
        if not self.session:
            raise Exception("Not connected to MCP server.")
        return await self.session.call_tool(tool_name, arguments=arguments)
    
    async def list_tools(self):
        if not self.session:
            raise Exception("Not connected to MCP server.")
        
        return await self.session.list_tools()
    
    async def list_prompts(self) -> list:
        if not self.session:
            raise Exception("Not connected to MCP server.")
        return await self.session.list_prompts()
    
    async def get_prompt(self, name: str,args: dict[str,str]) -> str:
        if not self.session:
            raise Exception("Not connected to MCP server.")
        result = await self.session.get_prompt(name, arguments=args)
        return result.messages
        