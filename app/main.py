import asyncio

from langchain_core.utils.uuid import uuid7
from app.agent import build_agent
from langchain_core.runnables import RunnableConfig

async def main():
    agent = await build_agent()
    config: RunnableConfig = {"configurable": {"thread_id": str(uuid7())}}

    while True:
        user = input('You: ').strip()
        if user in {"exit", "quit", ""}:
            break
        result = await agent.ainvoke({"messages": [{"role": "user", "content": user}]}, config=config)
        print(f"agent: {result['messages'][-1].text}\n")

if __name__ == "__main__":
    asyncio.run(main())
