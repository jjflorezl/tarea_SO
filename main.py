from fastapi import FastAPI, HTTPException
from dataBase import create_table, insert_items, get_all_items
from models import ItemRequest, ItemListRequest, ItemResponse, ItemListResponse

app = FastAPI(title="Items API")

# Crear tabla al iniciar
create_table()


@app.post("/items", response_model=ItemListResponse, status_code=201)
def create_items(payload: ItemListRequest):
    """Agrega una o más filas a la tabla items."""
    inserted = insert_items(payload.items)
    return ItemListResponse(items=inserted)


@app.get("/items", response_model=ItemListResponse)
def read_items():
    """Lee todos los datos de la tabla items."""
    items = get_all_items()
    return ItemListResponse(items=items)