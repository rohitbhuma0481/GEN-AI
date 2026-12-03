from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os

mcp_server = os.path.join(os.path.dirname(__file__), "first_mcp_server.py")

venv_path = os.path.join(os.path.dirname(__file__), ".venv", "Scripts", "python.exe")

async def main():

    #Create a instance of MCP server
    client = MultiServerMCPClient(

    #MCP server config json
    {
       "data_fetch_mcp_stdio": {
           "transport": "stdio",
           "command": venv_path,
           "args": [mcp_server]
       }
    }
)
    #List tools
    tools = await client.get_tools()
    print(tools)

if __name__ == "__main__":
    asyncio.run(main())