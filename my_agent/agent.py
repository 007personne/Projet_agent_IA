from langgraph.graph import StateGraph, MessagesState, START, END
from utils.nodes import reponse_question, tool_node

def create_graph():
    # Init du graphe
    workflow = StateGraph(MessagesState)

    # Ajout des noeuds
    workflow.add_node("reponse_question", reponse_question)
    workflow.add_node("tool_node", tool_node)  

    # fonction de routage : Après reponse_question, si le LLM veut appeler un outil, on va au tool_node, sinon on termine
    def should_continue(state: MessagesState):
        last_message = state["messages"][-1]
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tools"
        return END

    # Ajout des arrêtes
    workflow.add_edge(START, "reponse_question")
    workflow.add_conditional_edges("reponse_question",
        should_continue,
        {
            "tools": "tool_node",
            END: END
        },
    )
    workflow.add_edge("tool_node", "reponse_question")

    # On compile le workflow
    return workflow.compile()

graph = create_graph()