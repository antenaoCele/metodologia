from fastapi import HTTPException
from database import db
from models.clientes import ClientesIn

async def get_all_clientes():
    query = "SELECT * FROM clientes"
    return await db.fetch_all(query=query)

async def create_cliente(cliente: ClientesIn):
    query = "INSERT INTO clientes (nombre, apellido, telefono, correo, direccion) VALUES (:nombre, :apellido, :telefono, :correo, :direccion)"
    last_record_id = await db.execute(query=query, values=cliente.dict())
    # Devolvemos el cliente creado completo, incluyendo el nuevo id
    return {**cliente.dict(), "id": last_record_id}

async def get_cliente_by_id(cliente_id: int):
    query = "SELECT * FROM clientes WHERE id = :id"
    cliente = await db.fetch_one(query=query, values={"id": cliente_id})
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente

async def update_cliente(cliente_id: int, cliente: ClientesIn):
    query = "UPDATE clientes SET nombre = :nombre, apellido = :apellido, telefono = :telefono, correo = :correo, direccion = :direccion WHERE id = :id"
    result = await db.execute(query=query, values={**cliente.dict(), "id": cliente_id})
    return await get_cliente_by_id(cliente_id)

async def delete_cliente(cliente_id: int):
    query = "DELETE FROM clientes WHERE id = :id"
    result = await db.execute(query=query, values={"id": cliente_id})
    if not result:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return {"message": "Cliente eliminado exitosamente"}
