from fastapi import HTTPException
from database import db
from models.usuarios import UsuariosIn

async def get_all_usuarios():
    query = "SELECT * FROM usuarios"
    return await db.fetch_all(query=query)

async def create_usuario(usuario: UsuariosIn):
    query = "INSERT INTO usuarios (username, nombre, apellido, correo, password, rol) VALUES (:username, :nombre, :apellido, :correo, :password, :rol)"
    await db.execute(query=query, values=usuario.dict())
    return {"message": "Usuario creado exitosamente"}

async def get_usuario_by_id(usuario_id: int):
    query = "SELECT * FROM usuarios WHERE id = :id"
    usuario = await db
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

async def update_usuario(usuario_id: int, usuario: UsuariosIn):
    query = "UPDATE usuarios SET username = :username, nombre = :nombre, apellido = :apellido, correo = :correo, password = :password, rol = :rol WHERE id = :id"
    await db.execute(query=query, values={**usuario.dict(), "id": usuario_id})
    return {"message": "Usuario actualizado exitosamente"}

async def delete_usuario(usuario_id: int):
    query = "DELETE FROM usuarios WHERE id = :id"
    result = await db.execute(query=query, values={"id": usuario_id})
    if not result:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"message": "Usuario eliminado exitosamente"}