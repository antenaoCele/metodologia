from typing import List
from fastapi import APIRouter, status
from models.vendedores import Vendedores, VendedoresIn
import controllers.vendedores as controller

router = APIRouter(prefix="/vendedores", tags=["Vendedores"])

@router.get("/", response_model=List[Vendedores])
async def get_all_vendedores():
    return await controller.get_all_vendedores()

@router.post("/", response_model=VendedoresIn, status_code=201)
async def create_vendedor(vendedor: VendedoresIn):
    return await controller.create_vendedor(vendedor)

@router.get("/{vendedor_id}", response_model=Vendedores)
async def get_vendedor_by_id(vendedor_id: int):
    return await controller.get_vendedor_by_id(vendedor_id)

@router.put("/{vendedor_id}", response_model=Vendedores)
async def update_vendedor(vendedor_id: int, vendedor: VendedoresIn):
    return await controller.update_vendedor(vendedor_id, vendedor)

@router.delete("/{vendedor_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_vendedor(vendedor_id: int):
    return await controller.delete_vendedor(vendedor_id)