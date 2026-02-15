import mlflow
from langchain_core.messages import HumanMessage
from agent import graph

mlflow.set_experiment("ulco")
mlflow.langchain.autolog()

config = {"configurable": {"thread_id": "rapport_session_1"}}


try:
    # Pour le premier lancement, tu passes l'input.
    # Pour une reprise après erreur, tu peux passer None ou l'input initial.
    result = graph.invoke(
        {"messages": [HumanMessage(content="Lance la procédure.")]}, 
        config=config
    )
except Exception as e:
    print(f"Erreur détectée : {e}")
    print("Relancez le script pour reprendre au dernier nœud réussi.")


# Affichage des messages
