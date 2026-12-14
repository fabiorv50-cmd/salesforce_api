from datetime import date
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class LeadCreateRequest(BaseModel):
    first_name: str = Field(..., min_length=1, examples=["João"])
    last_name: str = Field(..., min_length=1, examples=["Pereira"])
    company: str = Field(..., min_length=1, examples=["Agropecuária Rio Verde"])
    email: Optional[EmailStr] = Field(None, examples=["joao.pereira@fazenda.com.br"])
    phone: Optional[str] = Field(None, examples=["64999112233"])
    status: str = Field(default="Open - Not Contacted")


class LeadActionResponse(BaseModel):
    acao: str
    id: str


class LeadItem(BaseModel):
    Id: str
    FirstName: Optional[str] = None
    LastName: str
    Company: str
    Email: Optional[str] = None
    Phone: Optional[str] = None
    Status: Optional[str] = None


class OpportunityCreateRequest(BaseModel):
    nome: str = Field(..., min_length=1, examples=["Pedido Protecthor Nano Dry - Safra"])
    valor: float = Field(..., gt=0, examples=[15400.00])
    estagio: str = Field(default="Prospecting", examples=["Proposal/Price Quote"])
    data_fechamento: Optional[date] = None
    account_id: Optional[str] = None


class OpportunityStageUpdate(BaseModel):
    novo_estagio: str = Field(..., examples=["Closed Won"])


class OpportunityItem(BaseModel):
    Id: str
    Name: str
    Amount: Optional[float] = None
    StageName: str
    CloseDate: str