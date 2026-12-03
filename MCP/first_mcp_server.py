from fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool()
def fetch_data():
    '''Use this tool to fetch data from the MCP server'''

    return "{'data': 'Hello from MCP'}"

@mcp.tool()
def process():
    '''Process the data fetched from the MCP server'''

    return {"Processed":"Data has been Processed"}

if __name__ == "__main__":
    mcp.run(transport = "stdio")