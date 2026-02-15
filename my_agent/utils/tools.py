from tavily import TavilyClient
from langchain_community.tools import tool
from dotenv import load_dotenv
import os

load_dotenv()
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def internet_search(query: str, k:int = 3):
    """Effectue une recherche sur internet"""
    result = tavily_client.search(query, search_depth="advanced")    
    
    return result

@tool
def write_file(content: str, file_path = "default_output.txt") -> str:
    """Writes the provided content to a file. 
    Args:
        content: The text or markdown to write.
        file_path: The specific name of the file to create """
    os.makedirs("output", exist_ok=True)
    full_path = os.path.join("output", file_path)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Content written to {full_path}"

tools = [internet_search, write_file]