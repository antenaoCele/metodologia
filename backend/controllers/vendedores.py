from fastapi import HTTPException
from database import db
from models.vendedores import VendedoresIn

async def get_all_vendedores():
    query = "SELECT * FROM vendedores"
    return await db.fetch_all(query=query)

async def create_vendedor(vendedor: VendedoresIn):
    query = "INSERT INTO vendedores (nombre, apellido, telefono) VALUES (:nombre, :apellido, :telefono)"
    # db.execute devuelve el ID del último registro insertado
    last_record_id = await db.execute(query=query, values=vendedor.dict())
    
    # Devolvemos el vendedor creado completo, incluyendo el nuevo id
    return {**vendedor.dict(), "id": last_record_id}

async def get_vendedor_by_id(vendedor_id: int):
    query = "SELECT * FROM vendedores WHERE id = :id"
    vendedor = await db.fetch_one(query=query, values={"id": vendedor_id})
    if not vendedor:
        raise HTTPException(status_code=404, detail="Vendedor no encontrado")
    return vendedor

async def update_vendedor(vendedor_id: int, vendedor: VendedoresIn):
    query = "UPDATE vendedores SET nombre = :nombre, apellido = :apellido, telefono = :telefono WHERE id = :id"
    await db.execute(query=query, values={**vendedor.dict(), "id": vendedor_id})
    return {"message": "Vendedor actualizado exitosamente"}

async def delete_vendedor(vendedor_id: int):
    query = "DELETE FROM vendedores WHERE id = :id"
    result = await db.execute(query=query, values={"id": vendedor_id})
    if not result:
        raise HTTPException(status_code=404, detail="Vendedor no encontrado")
    return  {"message": "Vendedor eliminado exitosamente"}

