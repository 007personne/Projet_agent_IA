from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode
from langchain.chat_models import init_chat_model

from utils.tools import tools

def reponse_question(state: MessagesState):
    """Noeud qui interroge le LLM Mistral et utilise les outils pour donner une réponse à la question du state."""
    llm = init_chat_model("mistral-small-latest", temperature=0, max_retries=3)

    llm_tooled = llm.bind_tools(tools)

    response = llm_tooled.invoke(state["messages"])

    return {"messages":[response]}

tool_node = ToolNode(tools)