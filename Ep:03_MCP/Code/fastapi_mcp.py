from fastapi import FastAPI
from contextlib import asynccontextmanager
from mcp_client_manager import MCPClientManager

mcp_client = MCPClientManager()
app = FastAPI()

@asynccontextmanager
async def lifespan(app: FastAPI):
    await mcp_client.connect()
    yield
    await mcp_client.disconnect()

app = FastAPI(lifespan=lifespan)

@app.get("/read_files/{file_name}")
async def read_files(file_name: str):
    content = await mcp_client.call_tool("read_file", arguments={"file_name": file_name})
    return {"content": content}

@app.get("/list_tools")
async def list_tools():
    tools = await mcp_client.list_tools()
    return {"tools": tools}

@app.get("/list_prompts")
async def list_prompts():
    prompts = await mcp_client.list_prompts()
    return {"prompts": prompts}

@app.post("/get_prompt/{name}")
async def get_prompt(name: str,args: dict[str,str]):
    prompt = await mcp_client.get_prompt(name, args)
    return {"prompt": prompt}