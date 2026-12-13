import sys
from pathlib import Path

import pytest
from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport

SERVER = Path(__file__).resolve().parents[1] / "server.py"


@pytest.mark.asyncio
async def test_real_stdio_round_trip():
    async with Client(PythonStdioTransport(SERVER, python_cmd=sys.executable)) as client:
        tools = {tool.name for tool in await client.list_tools()}
        assert {"search_docs", "get_exchange_rate"} <= tools

        found = await client.call_tool("search_docs", {"query": "retrieval"})
        assert found.data and found.data[0]["id"] == "rag"

        rate = await client.call_tool("get_exchange_rate", {"currency": "usd"})
        assert rate.data["currency"] == "USD"
        assert rate.data["idr"] > 1


@pytest.mark.asyncio
async def test_unknown_currency_fails_loudly():
    async with Client(PythonStdioTransport(SERVER, python_cmd=sys.executable)) as client:
        with pytest.raises(Exception, match="unsupported currency"):
            await client.call_tool("get_exchange_rate", {"currency": "XXX"})


@pytest.mark.asyncio
async def test_resource_is_readable():
    async with Client(PythonStdioTransport(SERVER, python_cmd=sys.executable)) as client:
        result = await client.read_resource("docs://handbook")
        assert "automl" in result[0].text
