from langchain.tools import tool
import requests

@tool
def get_weather(city: str) -> str:
    """Check weather in current city."""
    return f"In {city} +21, sunny"

def get_cryptocurrency(currency: str) -> str:
    """Check with data from API call what actual price have currency that user asks for."""
    try:
        response = requests.get("https://coins.llama.fi/prices/current/coingecko:bitcoin,coingecko:ethereum,coingecko:solana", timeout=10)
        response.raise_for_status()
        data = response.json()
        return f"Price of {currency} is {data}"
    except requests.exceptions.RequestException as err:
        return f"Error of data-fetching: {err}"

TOOLS=[get_weather, get_cryptocurrency]