from typing import Literal

from pydantic import BaseModel, Field

class Reclamo(BaseModel):
    tipo: Literal["corte", "lentitud", "factura"]
    plan: Literal["basico", "hogar", "pro"]
    zona: str
    antiguedad_meses: float = Field(ge=0)
    reclamos_previos: int = Field(ge=0)
    red_degradada: int = Field(ge=0, le=1)

class Prioridad(BaseModel):
    urgente: bool
    probabilidad: float
