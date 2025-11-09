from typing import List
from fastapi import APIRouter, status
from models.celulares import Celulares, CelularesIn
import controllers.celulares as controller

router = APIRouter(prefix="/celulares", tags=["Celulares"])

@router.get("/", response_model=List[Celulares])
async def get_all_celulares():
    return await controller.get_all_celulares()

@router.post("/", response_model=Celulares, status_code=201)
async def create_celular(celular: CelularesIn):
    return await controller.create_celular(celular)

@router.get("/{celular_id}", response_model=Celulares)
async def get_celular_by_id(celular_id: int):
    return await controller.get_celular_by_id(celular_id)

@router.put("/{celular_id}", response_model=Celulares)
async def update_celular(celular_id: int, celular: CelularesIn):
    return await controller.update_celular(celular_id, celular)

@router.delete("/{celular_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_celular(celular_id: int):
    return await controller.delete_celular(celular_id)