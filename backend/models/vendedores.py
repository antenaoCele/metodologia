from pydantic import BaseModel
from typing import Optional

class Vendedores(BaseModel):
    id: int
    nombre: str
    apellido: str
    telefono: Optional[str] = None
    email: str
    password: str

class VendedoresIn(BaseModel):  # Para crear (password requerido)
    nombre: str
    apellido: str
    telefono: Optional[str] = None
    email: str
    password: str

class VendedoresOut(BaseModel):  # Para respuestas (sin password)
    id: int
    nombre: str
    apellido: str
    telefono: Optional[str] = None
    email: str

class VendedoresUpdate(BaseModel):  # Para actualizar (password opcional)
    nombre: str
    apellido: str
    telefono: Optional[str] = None
    email: str
    password: Optional[str] = None