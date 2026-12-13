from langchain.tools import tool

@tool
def get_weather(city: str) -> str:
    """Check weather in current city."""
    return f"In {city} +21, sunny"

TOOLS=[get_weather]