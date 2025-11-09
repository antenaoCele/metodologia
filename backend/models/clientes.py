from pydantic import BaseModel 

class Clientes(BaseModel): 
    id: int 
    nombre: str
    apellido: str
    telefono: str
    correo: str
    direccion: str      
    
class ClientesIn(BaseModel): 
    nombre: str
    apellido: str
    telefono: str
    correo: str
    direccion: str