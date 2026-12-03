import os
import asyncio
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, client

mcp_server = os.path.join(os.path.dirname(__file__), "first_mcp_server.py")
print(mcp_server)

#Create Server Parameters
server_params = StdioServerParameters(
    command="python",
    args = [str(mcp_server)],
    env={}
)

async def main():
    async with stdio_client(server_params) as (read,write):

        async with ClientSession(read,write) as session:

            await session.initialize()
            #Fetch the tools
            tools = await session.list_tools()
            print(tools)

if __name__ == "__main__":

    asyncio.run(main())

