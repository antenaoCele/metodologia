from pydantic import BaseModel 

class Usuarios(BaseModel):
    id: int
    username: str
    nombre: str
    apellido: str
    correo: str
    password: str
    rol: str    

class UsuariosIn(BaseModel):
    username: str
    nombre: str
    apellido: str
    correo: str
    password: str
    rol: str