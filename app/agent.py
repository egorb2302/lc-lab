from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from app.model import get_model
from app.prompts import SYSTEM_PROMPT
from app.tools import TOOLS

def build_agent():
    return create_agent(
        model=get_model(),
        tools=TOOLS,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=InMemorySaver()
    )