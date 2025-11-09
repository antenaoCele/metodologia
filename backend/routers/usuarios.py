from typing import List
from fastapi import APIRouter, status
from models.usuarios import Usuarios, UsuariosIn
import controllers.usuarios as controller

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.get("/", response_model=List[Usuarios])
async def get_all_usuarios():
    return await controller.get_all_usuarios()

@router.post("/", response_model=Usuarios, status_code=201)
async def create_usuario(usuario: UsuariosIn):
    return await controller.create_usuario(usuario)

@router.get("/{usuario_id}", response_model=Usuarios)
async def get_usuario_by_id(usuario_id: int):
    return await controller.get_usuario_by_id(usuario_id)

@router.put("/{usuario_id}", response_model=Usuarios)
async def update_usuario(usuario_id: int, usuario: UsuariosIn):
    return await controller.update_usuario(usuario_id, usuario)

@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_usuario(usuario_id: int):
    return await controller.delete_usuario(usuario_id)