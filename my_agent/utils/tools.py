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
        file_path: The specific name of the file to create"""
    os.makedirs("output", exist_ok=True)
    full_path = os.path.join("output", file_path)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    f.close()
    return f"Content written to {full_path}"

@tool
def demande_file(file_path: str):
    """Revoie le contenu du fichier demander dane le file_path"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        return f"Le fichier {file_path} contient :\n{content}"
    except Exception as e:
        return f"Erreur lors de la lecture du fichier {file_path} : {str(e)}"

@tool
def lire_tous_les_rapports(folder_path: str = "documents_projet") -> str:
    """Lit tous les fichiers .txt du dossier pour en faire une synthèse globale."""
    folder_path = "documents_projet"
    global_content = ""
    try:
        files = sorted([f for f in os.listdir(folder_path) if f.endswith(('.txt'))])
        for filename in files:
            path = os.path.join(folder_path, filename)
            with open(path, "r", encoding="utf-8") as f:
                global_content += f"\n--- {filename} ---\n" + f.read()
        print(global_content)
        return global_content
    except Exception as e:
        return f"Erreur de lecture : {str(e)}"
    
    
tools = [internet_search, write_file, demande_file, lire_tous_les_rapports]
tools_art = [internet_search, write_file]
tools_synthse = [lire_tous_les_rapports, write_file]
tools_plan = [internet_search, demande_file, write_file]