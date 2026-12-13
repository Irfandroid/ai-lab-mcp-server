"""Client demo: spawn the server over stdio, list tools, call them, read a resource."""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport

SERVER = Path(__file__).with_name("server.py")


async def main() -> None:
    async with Client(PythonStdioTransport(SERVER, python_cmd=sys.executable)) as client:
        tools = await client.list_tools()
        print("tools:", ", ".join(tool.name for tool in tools))
        print("search:", (await client.call_tool("search_docs", {"query": "rag"})).data)
        print("rate:", (await client.call_tool("get_exchange_rate", {"currency": "usd"})).data)
        resources = await client.read_resource("docs://handbook")
        print("handbook:", resources[0].text.splitlines()[0])


if __name__ == "__main__":
    asyncio.run(main())
