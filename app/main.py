from langchain_core.utils.uuid import uuid7
from app.agent import build_agent

def main():
    agent = build_agent()
    config = {"configurable": {"thread_id": str(uuid7())}}

    while True:
        user = input('You: ').strip()
        if user in {"exit", "quit", ""}:
            break
        result = agent.invoke({"messages": [{"role": "user", "content": user}]}, config=config)
        print(f"agent: {result['messages'][-1].text}\n")

if __name__ == "__main__":
    main()
