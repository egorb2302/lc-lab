from pathlib import Path

from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter

from app.model import get_model
from app.prompts import SYSTEM_PROMPT
from app.tools import TOOLS

MCP_SERVER = Path(__file__).resolve().parent / "math_mcp.py"

async def build_agent():
    async with MCPAdapter(MCP_SERVER) as adapter:
        mcp_tools = await adapter.list_tools()
        return create_agent(
            model=get_model(),
            tools=[*TOOLS, *mcp_tools],
            system_prompt=SYSTEM_PROMPT,
            checkpointer=InMemorySaver(),
        )