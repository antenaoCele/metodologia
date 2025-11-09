from typing import List
from fastapi import APIRouter, status
from models.clientes import Clientes, ClientesIn
import controllers.clientes as controller

router = APIRouter(prefix="/clientes", tags=["Clientes"])

@router.get("/", response_model=List[Clientes])
async def get_all_clientes():
    return await controller.get_all_clientes()

@router.post("/", response_model=Clientes, status_code=201)
async def create_cliente(cliente: ClientesIn):
    return await controller.create_cliente(cliente)

@router.get("/{cliente_id}", response_model=Clientes)
async def get_cliente_by_id(cliente_id: int):
    return await controller.get_cliente_by_id(cliente_id)

@router.put("/{cliente_id}", response_model=Clientes)
async def update_cliente(cliente_id: int, cliente: ClientesIn):
    return await controller.update_cliente(cliente_id, cliente)

@router.delete("/{cliente_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_cliente(cliente_id: int):
    return await controller.delete_cliente(cliente_id)