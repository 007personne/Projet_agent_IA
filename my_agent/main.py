import mlflow
from agent import graph

mlflow.set_experiment("ulco")
mlflow.langchain.autolog()


resume= "" \
"Sujet : Agent IA pour l’audit de logiciels." \
"Je suis Clement Constant un étudiant de M2 qui effectue un stage chez n'Grow" \
"Le stage c'est dérouler sur 26 semaines "

# Exécution du graphe
result = graph.invoke({"messages": [f"Rédige moi un rapport de stage a partir du résumé suivant: " + resume + " \nSi il te manque des infos cherches les sur internet ou inventes les. Utiliise le tool write_file pour écrire le rapport dans un fichier nommé \"rapport_V1.md\"."]})


# Affichage des messages
for message in result["messages"]:
    print(message.pretty_print())