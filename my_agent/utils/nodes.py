from langgraph.graph import MessagesState
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import ToolNode
from langchain.chat_models import init_chat_model
import time

from utils.tools import tools, tools_art, tools_synthse, tools_plan
from utils.state import AgentState

def node_gen_etat_art(state: AgentState):
    """Noeud qui interroge le LLm Mistal et utilise les outils pour generer l'état de l'art."""
    llm = init_chat_model("mistral-small-latest", temperature=0, max_retries=10)
    
    llm_tooled = llm.bind_tools(tools_art)

    response = llm_tooled.invoke(state["messages"])

    return {"messages":[response]}


def node_gen_desc_ent(state: AgentState):
    """Noeud qui interroge le LLm Mistal et utilise les outils pour generer la description de l'entreprise."""
    llm = init_chat_model("mistral-large-latest", temperature=0, max_retries=10)
    
    llm_tooled = llm.bind_tools(tools_art)

    response = llm_tooled.invoke(state["messages"])

    return {"messages":[response]}


def node_synthese_hebdo(state: AgentState):
    """Noeud qui syntetise les 26 rapport hebdomadaire."""
    time.sleep(10)
    llm = init_chat_model("mistral-small-latest", temperature=0, max_retries=10)
    
    llm_tooled = llm.bind_tools(tools_synthse)

    response = llm_tooled.invoke(state["messages"])

    return {"messages":[response]}

def node_gen_plan(state:AgentState):
    """Noeud qui genère le plan du rapport."""
    llm = init_chat_model("mistral-large-latest", temperature=0, max_retries=10)
    
    llm_tooled = llm.bind_tools(tools_plan)

    response = llm_tooled.invoke(state["messages"])

    return {"messages":[response]}
    
    
#___Prompt____________________________________________

def prompt_etat_art(state: AgentState):
    return {"messages": [HumanMessage(content="Dans le cardre d'un rapport de stage de M2 fait moi l'étart de l'art du sujet suivant : Agent IA pour l'audit de logiciels. \n\n Fait tout les recherches dont tu aurais besoin avec l'outil internet_search. Quand tu pense avoir fini écrit l'état de l'art dans un fichier nomer \"etat_art.md\" avec l'outil write_file.")]}


def prompt_desc_ent(state: AgentState):
    return {"messages": [HumanMessage(content="Dans le cardre d'un rapport de stage de M2 chez n'Grow fait moi la description de l'enterprise. \n\n Fait tout les recherches dont tu aurais besoin avec l'outil internet_search. Quand tu pense avoir fini écrit la description dans un fichier \"pres_entr.md\" avec l'outil write_file")]}


def prompt_synthese(state: AgentState):
    return {"messages": [HumanMessage(content="Dans le cadre d'un rapport de stagede M2 tu dispose de 25 rapport hebdomadaire tu peux voir le contenu de ces rapports avec l'outil lire_tous_les_rapports. Synthetise moi ces rapports en indiquant pour chaque info de quel fichier elle provient. Quand tu pense avoir fini écrit la synthese dans un fichier \"synthese.md\" avec l'outil write_file")]}


def prompt_plan(state: AgentState):
    return {"messages": [HumanMessage(content="à partir du fichier \"output/synthese.md\" qui est une synthese des 25 rapprot hebdomadaire du stage genère moi un plan detailler en 3 ou 4 partie. Quand tu pense avoir fini écrit le plan dans un fichier \"plan.md\" avec l'outil write_file")]}



def node_generation_plan(state: AgentState):
    pass

tool_node = ToolNode(tools)

def reponse_question(state: AgentState):
    """Noeud qui interroge le LLM Mistral et utilise les outils pour donner une réponse à la question du state."""
    llm = init_chat_model("mistral-small-latest", temperature=0, max_retries=3)

    llm_tooled = llm.bind_tools(tools)

    response = llm_tooled.invoke(state["messages"])

    return {"messages":[response]}