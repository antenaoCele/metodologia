from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class VentaIn(BaseModel):
    id_vendedor: int
    id_cliente: int
    id_celular: int
    cantidad: int
    fecha_venta: datetime

class Venta(BaseModel):
    id: int
    id_vendedor: int
    id_cliente: int
    id_celular: int
    cantidad: int
    fecha_venta: datetime
    vendedor_nombre: Optional[str] = None
    vendedor_apellido: Optional[str] = None
    cliente_nombre: Optional[str] = None
    cliente_apellido: Optional[str] = None
    celular_marca: Optional[str] = None
    celular_modelo: Optional[str] = None
    celular_precio: Optional[int] = None

class ReporteVendedor(BaseModel):
    id: int
    nombre: str
    apellido: str
    email: str
    total_ventas: int
    total_celulares_vendidos: Optional[int] = None
    total_dinero_generado: Optional[float] = None