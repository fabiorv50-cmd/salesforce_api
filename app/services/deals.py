from datetime import date
from typing import Any, Dict, List, Optional
from app.sf_client import sf_manager


def criar_oportunidade(
    nome: str,
    valor: float,
    estagio: str = "Prospecting",
    data_fechamento: Optional[date] = None,
    account_id: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Cria uma Opportunity na Salesforce.
    Estágios padrão comuns: 'Prospecting', 'Qualification', 'Proposal/Price Quote', 'Closed Won', 'Closed Lost'.
    """
    sf = sf_manager.get_client()
    fechamento = (data_fechamento or date.today()).isoformat()

    payload: Dict[str, Any] = {
        "Name": nome.strip(),
        "Amount": float(valor),
        "StageName": estagio.strip(),
        "CloseDate": fechamento,
    }
    if account_id:
        payload["AccountId"] = account_id.strip()

    novo = sf.Opportunity.create(payload)
    return {"acao": "criada", "id": novo["id"]}


def atualizar_estagio_oportunidade(opportunity_id: str, novo_estagio: str) -> Dict[str, Any]:
    sf = sf_manager.get_client()
    sf.Opportunity.update(opportunity_id.strip(), {"StageName": novo_estagio.strip()})
    return {"acao": "atualizada", "id": opportunity_id, "estagio": novo_estagio}


def listar_oportunidades(limite: int = 10) -> List[Dict[str, Any]]:
    sf = sf_manager.get_client()
    query = (
        f"SELECT Id, Name, Amount, StageName, CloseDate "
        f"FROM Opportunity ORDER BY CreatedDate DESC LIMIT {int(limite)}"
    )
    return sf.query(query).get("records", [])