from fastapi import HTTPException
from database import db
from models.vendedores import VendedoresIn, VendedoresUpdate
import bcrypt

# Obtener todos los vendedores
async def get_all_vendedores():
    query = "SELECT id, nombre, apellido, telefono, email FROM vendedores"
    return await db.fetch_all(query=query)

# Crear un vendedor
async def create_vendedor(vendedor: VendedoresIn):
    try:
        # Encriptar contraseña antes de guardar
        hashed_password = bcrypt.hashpw(vendedor.password.encode('utf-8'), bcrypt.gensalt())

        vendedor_data = vendedor.dict()
        vendedor_data["password"] = hashed_password.decode('utf-8')

        query = """
            INSERT INTO vendedores (nombre, apellido, telefono, email, password)
            VALUES (:nombre, :apellido, :telefono, :email, :password)
        """
        last_record_id = await db.execute(query=query, values=vendedor_data)

        return {
            "id": last_record_id,
            "nombre": vendedor.nombre,
            "apellido": vendedor.apellido,
            "telefono": vendedor.telefono,
            "email": vendedor.email
        }

    except Exception as e:
        print("⚠️ ERROR AL CREAR VENDEDOR:", e)
        raise HTTPException(status_code=500, detail=str(e))

# Obtener vendedor por ID
async def get_vendedor_by_id(vendedor_id: int):
    query = "SELECT id, nombre, apellido, telefono, email FROM vendedores WHERE id = :id"
    vendedor = await db.fetch_one(query=query, values={"id": vendedor_id})
    if not vendedor:
        raise HTTPException(status_code=404, detail="Vendedor no encontrado")
    return vendedor

# Actualizar vendedor
async def update_vendedor(vendedor_id: int, vendedor: VendedoresUpdate):
    try:
        vendedor_data = vendedor.dict(exclude_unset=True)  # Solo incluye campos proporcionados
        vendedor_data["id"] = vendedor_id

        # Si se proporciona password, encriptarla
        if "password" in vendedor_data and vendedor_data["password"]:
            hashed_password = bcrypt.hashpw(vendedor_data["password"].encode('utf-8'), bcrypt.gensalt())
            vendedor_data["password"] = hashed_password.decode('utf-8')

        # Construir query dinámicamente para actualizar solo campos proporcionados
        set_clauses = [f"{key} = :{key}" for key in vendedor_data.keys() if key != "id"]
        if not set_clauses:
            raise HTTPException(status_code=400, detail="No se proporcionaron campos para actualizar")

        query = f"""
            UPDATE vendedores
            SET {', '.join(set_clauses)}
            WHERE id = :id
        """
        await db.execute(query=query, values=vendedor_data)

        # Retornar datos actualizados
        updated_vendedor = await get_vendedor_by_id(vendedor_id)
        return updated_vendedor

    except Exception as e:
        print("⚠️ ERROR AL ACTUALIZAR VENDEDOR:", e)
        raise HTTPException(status_code=500, detail=str(e))

# Eliminar vendedor
async def delete_vendedor(vendedor_id: int):
    query = "DELETE FROM vendedores WHERE id = :id"
    result = await db.execute(query=query, values={"id": vendedor_id})
    if not result:
        raise HTTPException(status_code=404, detail="Vendedor no encontrado")
    return {"message": "Vendedor eliminado exitosamente"}

# 🔐 LOGIN DE VENDEDOR
async def login_vendedor(email: str, password: str):
    query = "SELECT * FROM vendedores WHERE email = :email"
    vendedor = await db.fetch_one(query=query, values={"email": email})

    if not vendedor:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")

    if not bcrypt.checkpw(password.encode('utf-8'), vendedor["password"].encode('utf-8')):
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")

    return {
        "id": vendedor["id"],
        "nombre": vendedor["nombre"],
        "apellido": vendedor["apellido"],
        "email": vendedor["email"]
    }