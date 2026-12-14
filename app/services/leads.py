from typing import Any, Dict, List, Optional
from app.sf_client import sf_manager


def _escapar_soql(valor: str) -> str:
    """Evita quebra de query SOQL caso o texto contenha aspas simples."""
    return valor.replace("'", "\\'").strip()


def buscar_lead_por_email(email: str) -> Optional[Dict[str, Any]]:
    if not email:
        return None
    sf = sf_manager.get_client()
    email_limpo = _escapar_soql(email.lower())
    query = (
        f"SELECT Id, FirstName, LastName, Company, Email, Phone, Status "
        f"FROM Lead WHERE Email = '{email_limpo}' LIMIT 1"
    )
    resultado = sf.query(query)
    registros = resultado.get("records", [])
    return registros[0] if registros else None


def criar_ou_atualizar_lead(
    first_name: str,
    last_name: str,
    company: str,
    email: Optional[str] = None,
    phone: Optional[str] = None,
    status: str = "Open - Not Contacted",
) -> Dict[str, Any]:
    """
    Cria um Lead na Salesforce ou atualiza caso já exista um com o mesmo e-mail.
    Obs.: LastName e Company são obrigatórios pela Salesforce no objeto Lead.
    """
    sf = sf_manager.get_client()

    payload = {
        "FirstName": first_name.strip(),
        "LastName": last_name.strip(),
        "Company": company.strip(),
        "Status": status,
    }
    if email:
        payload["Email"] = email.strip().lower()
    if phone:
        payload["Phone"] = phone.strip()

    existente = buscar_lead_por_email(email) if email else None

    if existente:
        lead_id = existente["Id"]
        sf.Lead.update(lead_id, payload)
        return {"acao": "atualizado", "id": lead_id}

    novo = sf.Lead.create(payload)
    return {"acao": "criado", "id": novo["id"]}


def listar_leads_recentes(limite: int = 10) -> List[Dict[str, Any]]:
    sf = sf_manager.get_client()
    query = (
        f"SELECT Id, FirstName, LastName, Company, Email, Phone, Status "
        f"FROM Lead ORDER BY CreatedDate DESC LIMIT {int(limite)}"
    )
    return sf.query(query).get("records", [])