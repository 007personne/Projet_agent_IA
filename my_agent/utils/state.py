from typing import Annotated, List, TypedDict
import operator

class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
    entreprise_info: str      # Contenu de pres_entr.md
    etat_art: str             # Contenu de etat_art.md
    rapport_hebdo: str        # Synthèse des rapports
    plan: List[str]           # Liste des sections du plan
    current_section: int      # Index de la section en cours de rédaction