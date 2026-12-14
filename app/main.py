from typing import List
from fastapi import Depends, FastAPI, Header, HTTPException, Query
from simple_salesforce.exceptions import SalesforceError

from app.config import settings
from app.schemas import (
    LeadActionResponse,
    LeadCreateRequest,
    LeadItem,
    OpportunityCreateRequest,
    OpportunityItem,
    OpportunityStageUpdate,
)
from app.services.deals import (
    atualizar_estagio_oportunidade,
    criar_oportunidade,
    listar_oportunidades,
)
from app.services.leads import criar_ou_atualizar_lead, listar_leads_recentes

app = FastAPI(
    title="API de Integração Salesforce CRM",
    description="Serviço REST seguro para sincronização de Leads e Oportunidades via OAuth2.",
    version="1.1.0",
)


def verificar_api_key(x_api_key: str = Header(..., description="Chave definida em API_SECRET_KEY")):
    if x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=401, detail="X-API-Key inválida ou ausente.")


@app.get("/health", tags=["Sistema"])
def health_check():
    return {"status": "online", "crm": "Salesforce"}


@app.post("/leads", response_model=LeadActionResponse, tags=["Leads"], dependencies=[Depends(verificar_api_key)])
def endpoint_criar_ou_atualizar_lead(dados: LeadCreateRequest):
    try:
        return criar_ou_atualizar_lead(
            first_name=dados.first_name,
            last_name=dados.last_name,
            company=dados.company,
            email=dados.email,
            phone=dados.phone,
            status=dados.status,
        )
    except SalesforceError as exc:
        raise HTTPException(status_code=502, detail=f"Erro na Salesforce: {exc.content}")


@app.get("/leads", response_model=List[LeadItem], tags=["Leads"], dependencies=[Depends(verificar_api_key)])
def endpoint_listar_leads(limite: int = Query(default=10, ge=1, le=100)):
    try:
        return listar_leads_recentes(limite=limite)
    except SalesforceError as exc:
        raise HTTPException(status_code=502, detail=f"Erro na Salesforce: {exc.content}")


@app.post("/oportunidades", tags=["Oportunidades"], dependencies=[Depends(verificar_api_key)])
def endpoint_criar_oportunidade(dados: OpportunityCreateRequest):
    try:
        return criar_oportunidade(
            nome=dados.nome,
            valor=dados.valor,
            estagio=dados.estagio,
            data_fechamento=dados.data_fechamento,
            account_id=dados.account_id,
        )
    except SalesforceError as exc:
        raise HTTPException(status_code=502, detail=f"Erro na Salesforce: {exc.content}")


@app.patch("/oportunidades/{opportunity_id}/estagio", tags=["Oportunidades"], dependencies=[Depends(verificar_api_key)])
def endpoint_atualizar_estagio(opportunity_id: str, dados: OpportunityStageUpdate):
    try:
        return atualizar_estagio_oportunidade(opportunity_id, dados.novo_estagio)
    except SalesforceError as exc:
        raise HTTPException(status_code=502, detail=f"Erro na Salesforce: {exc.content}")


@app.get("/oportunidades", response_model=List[OpportunityItem], tags=["Oportunidades"], dependencies=[Depends(verificar_api_key)])
def endpoint_listar_oportunidades(limite: int = Query(default=10, ge=1, le=100)):
    try:
        return listar_oportunidades(limite=limite)
    except SalesforceError as exc:
        raise HTTPException(status_code=502, detail=f"Erro na Salesforce: {exc.content}")