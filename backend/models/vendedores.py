from pydantic import BaseModel 

class Vendedores(BaseModel):
    id: int
    nombre: str
    apellido: str
    telefono: str

class VendedoresIn(BaseModel):
    nombre: str
    apellido: str
    telefono: str