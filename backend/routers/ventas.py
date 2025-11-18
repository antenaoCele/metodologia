from typing import List
from fastapi import APIRouter, status
from models.ventas import Venta, VentaIn, ReporteVendedor
import controllers.ventas as controller

router = APIRouter(prefix="/ventas", tags=["Ventas"])

@router.get("/", response_model=List[Venta])
async def get_all_ventas():
    """Obtiene todas las ventas con información completa (JOIN)"""
    return await controller.get_all_ventas()

@router.post("/", response_model=Venta, status_code=status.HTTP_201_CREATED)
async def create_venta(venta: VentaIn):
    """Crea una nueva venta"""
    return await controller.create_venta(venta)

@router.get("/reportes", response_model=List[ReporteVendedor])
async def get_reportes_vendedores():
    """Obtiene reportes de ventas por vendedor"""
    return await controller.get_reportes_vendedores()

@router.get("/{venta_id}", response_model=Venta)
async def get_venta_by_id(venta_id: int):
    """Obtiene una venta por ID"""
    return await controller.get_venta_by_id(venta_id)

@router.delete("/{venta_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_venta(venta_id: int):
    """Elimina una venta"""
    return await controller.delete_venta(venta_id)