import asyncio
from pathlib import Path
from fastmcp import Client

SERVER_FILE = "mcp_servers/utilityServer.py"

async def main():
    async with Client(Path(SERVER_FILE)) as client:
        tools=await client.list_tools()
        print(f"{SERVER_FILE} HAS {len(tools)} tool(s)\n")

        for tool in tools:
            print("Tool       :", tool.name)
            print("Description:", tool.description)
            print("Inputs     :",tool.input_schema)

            result=await client.call_tool(tool.name)
            print("Result   :",{result})

asyncio.run(main())