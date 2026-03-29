from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


# ──────────────────────────────────────────
#  REQUEST schemas  (datos que llegan)
# ──────────────────────────────────────────

class ItemRequest(BaseModel):
    """Valida cada ítem que llega en el body del POST."""
    name: str = Field(..., min_length=1, max_length=100, description="Nombre del ítem")
    price: float = Field(..., gt=0, description="Precio del ítem (debe ser mayor a 0)")


class ItemListRequest(BaseModel):
    """Envuelve una lista de ítems para el endpoint POST."""
    items: List[ItemRequest] = Field(..., min_length=1, description="Lista de ítems a insertar")


class ItemResponse(BaseModel):
    """Representa un ítem tal como se devuelve desde la base de datos."""
    id: int
    name: str
    price: float
    created_at: datetime

    class Config:
        from_attributes = True  # Permite construir desde objetos/rows de SQLite


class ItemListResponse(BaseModel):
    """Respuesta que contiene una lista de ítems."""
    items: List[ItemResponse]