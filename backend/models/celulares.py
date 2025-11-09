from pydantic import BaseModel 

class Celulares(BaseModel): 
    id: int 
    modelo: str
    marca: str
    precio: int
    almacenamiento: int
    ram: int
    sistemaOperativo: str
    color: str
    image: str
    imagen: str
    disponible: bool

class CelularesIn(BaseModel): 
    modelo: str
    marca: str
    precio: int
    almacenamiento: int
    ram: int
    sistemaOperativo: str
    color: str
    image: str
    imagen: str
    disponible: bool