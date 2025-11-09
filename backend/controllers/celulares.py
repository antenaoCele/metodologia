from fastapi import HTTPException
from database import db
from models.celulares import CelularesIn

async def get_all_celulares():
    query = "SELECT * FROM celulares"
    celulares = await db.fetch_all(query=query)
    return celulares if celulares else []

async def create_celular(celular: CelularesIn):
    query = """INSERT INTO celulares (modelo, marca, precio, almacenamiento, ram, sistemaOperativo, color, image, imagen, disponible) 
               VALUES (:modelo, :marca, :precio, :almacenamiento, :ram, :sistemaOperativo, :color, :image, :imagen, :disponible)
               RETURNING id"""
    last_record_id = await db.execute(query=query, values=celular.dict())
    
    # Devolvemos el celular recién creado
    return await get_celular_by_id(last_record_id)

async def get_celular_by_id(celular_id: int):
    query = "SELECT * FROM celulares WHERE id = :id"
    celular = await db.fetch_one(query=query, values={"id": celular_id})
    if not celular:
        raise HTTPException(status_code=404, detail="Celular no encontrado")
    return celular

async def update_celular(celular_id: int, celular: CelularesIn):
    query = "UPDATE celulares SET modelo = :modelo, marca = :marca, precio = :precio, almacenamiento = :almacenamiento, ram = :ram, sistemaOperativo = :sistemaOperativo, color = :color, image = :image, imagen = :imagen, disponible = :disponible WHERE id = :id"
    await db.execute(query=query, values={**celular.dict(), "id": celular_id})
    return {"message": "Celular actualizado exitosamente"}

async def delete_celular(celular_id: int):
    query = "DELETE FROM celulares WHERE id = :id"
    result = await db.execute(query=query, values={"id": celular_id})
    if not result:
        raise HTTPException(status_code=404, detail="Celular no encontrado")
    return {"message": "Celular eliminado exitosamente"}
