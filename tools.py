from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
import wikipedia
import requests
import math

search_tool = DuckDuckGoSearchRun()


@tool
def web_search(query: str):
    """Search the internet."""
    return search_tool.run(query)


@tool
def wiki_search(query: str):
    """Search Wikipedia."""
    try:
        return wikipedia.summary(query, sentences=4)
    except:
        return "No Wikipedia result found."


@tool
def weather(city: str):
    """Get weather."""
    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url)
        return response.text
    except:
        return "Weather unavailable."


@tool
def calculator(expression: str):
    """Calculate math expressions."""
    try:
        return str(eval(expression))
    except:
        return "Calculation failed."


TOOLS = [
    web_search,
    wiki_search,
    weather,
    calculator,
]