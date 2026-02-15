from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_core.messages import HumanMessage
from utils.nodes import node_gen_etat_art, node_gen_desc_ent, node_synthese_hebdo, node_gen_plan, tool_node
from utils.nodes import prompt_etat_art, prompt_desc_ent, prompt_synthese, prompt_plan
from utils.state import AgentState
from langgraph.checkpoint.memory import MemorySaver

memory = MemorySaver()

def create_graph():
    # Init du graphe
    workflow = StateGraph(AgentState)

    # Ajout des noeuds
    
    # ___Etat_de_l'art____________________________________
    
    workflow.add_node("etat_art0", prompt_etat_art)    
    workflow.add_node("etat_art", node_gen_etat_art)  
    workflow.add_node("tool_node_art", tool_node)    

    
    def should_continue_etat_art(state: AgentState):
        last_message = state["messages"][-1]
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tools"
        return "next"

    # ___Description_de_l'entreprise____________________________________

    workflow.add_node("tool_node_desc", tool_node)
    workflow.add_node("desc_ent0", prompt_desc_ent)
    workflow.add_node("desc_ent", node_gen_desc_ent)

    def should_continue_desc_ent(state: AgentState):
        last_message = state["messages"][-1]
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tools"
        return "next"
    
    # ___Synthese_des_rapport_hebdomadaire____________________________________

    workflow.add_node("tool_node_synt", tool_node)
    workflow.add_node("synthese0", prompt_synthese)
    workflow.add_node("synthese", node_synthese_hebdo)

    def should_continue_synt(state: AgentState):
        last_message = state["messages"][-1]
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tools"
        state["rapport_hebdo"] = state["messages"][-1]
        return "next"
    
    # ___Génération_du_plan_du_rapport____________________________________

    workflow.add_node("tool_node_plan", tool_node)
    workflow.add_node("gen_plan0", prompt_plan)
    workflow.add_node("gen_plan", node_gen_plan)

    def should_continue_gen_plan(state: AgentState):
        last_message = state["messages"][-1]
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tools"
        return END

    # Ajout des arrêtes
    workflow.add_edge(START, "etat_art0")   
    workflow.add_edge("etat_art0", "etat_art") 
    workflow.add_conditional_edges("etat_art",
        should_continue_etat_art,
        {
            "tools": "tool_node_art",
            "next": "desc_ent0"
        },
    )
    workflow.add_edge("tool_node_art", "etat_art")
    
    workflow.add_edge("desc_ent0", "desc_ent")
    workflow.add_conditional_edges("desc_ent",
        should_continue_desc_ent,
        {
            "tools": "tool_node_desc",
            "next": "synthese0"
        },
    )
    workflow.add_edge("tool_node_desc", "desc_ent")
    
    workflow.add_edge("synthese0", "synthese")
    workflow.add_conditional_edges("synthese",
        should_continue_synt,
        {
            "tools": "tool_node_synt",
            "next": "gen_plan0"
        },)
    workflow.add_edge("tool_node_synt", "synthese")

    workflow.add_edge("gen_plan0", "gen_plan")
    workflow.add_conditional_edges("gen_plan",
        should_continue_gen_plan,
        {
            "tools": "tool_node_plan",
            END: END
        },
    )
    workflow.add_edge("tool_node_plan", "gen_plan")

    # On compile le workflow
    return workflow.compile(checkpointer=memory)

graph = create_graph()