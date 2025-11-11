from fastapi import APIRouter, HTTPException
from database import db
import bcrypt

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/login")
async def login(data: dict):
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        raise HTTPException(status_code=400, detail="Faltan campos")

    # Buscar el vendedor por email
    query = "SELECT * FROM vendedores WHERE email = :email"
    vendedor = await db.fetch_one(query=query, values={"email": email})

    if not vendedor:
        raise HTTPException(status_code=404, detail="Vendedor no encontrado")

    # Comparar contraseña usando bcrypt
    if not bcrypt.checkpw(password.encode("utf-8"), vendedor["password"].encode("utf-8")):
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")

    # Si todo está bien, devolvemos los datos del vendedor
    return {
        "id": vendedor["id"],
        "nombre": vendedor["nombre"],
        "email": vendedor["email"],
        "mensaje": "Inicio de sesión exitoso"
    }
