from fastapi import HTTPException
from database import db
from models.ventas import VentaIn

async def get_all_ventas():
    """Obtiene todas las ventas con JOIN de vendedores, clientes y celulares"""
    query = """
        SELECT 
            v.id,
            v.id_vendedor,
            v.id_cliente,
            v.id_celular,
            v.cantidad,
            v.fecha_venta,
            ve.nombre AS vendedor_nombre,
            ve.apellido AS vendedor_apellido,
            c.nombre AS cliente_nombre,
            c.apellido AS cliente_apellido,
            cel.marca AS celular_marca,
            cel.modelo AS celular_modelo,
            cel.precio AS celular_precio
        FROM ventas v
        INNER JOIN vendedores ve ON v.id_vendedor = ve.id
        INNER JOIN clientes c ON v.id_cliente = c.id
        INNER JOIN celulares cel ON v.id_celular = cel.id
        ORDER BY v.fecha_venta DESC
    """
    ventas = await db.fetch_all(query=query)
    return ventas if ventas else []

async def create_venta(venta: VentaIn):
    """Crea una nueva venta"""
    # Verificar que existan los registros relacionados
    vendedor_query = "SELECT id FROM vendedores WHERE id = :id"
    vendedor = await db.fetch_one(query=vendedor_query, values={"id": venta.id_vendedor})
    if not vendedor:
        raise HTTPException(status_code=404, detail="Vendedor no encontrado")
    
    cliente_query = "SELECT id FROM clientes WHERE id = :id"
    cliente = await db.fetch_one(query=cliente_query, values={"id": venta.id_cliente})
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    celular_query = "SELECT id FROM celulares WHERE id = :id"
    celular = await db.fetch_one(query=celular_query, values={"id": venta.id_celular})
    if not celular:
        raise HTTPException(status_code=404, detail="Celular no encontrado")
    
    # Insertar la venta
    query = """
        INSERT INTO ventas (id_vendedor, id_cliente, id_celular, cantidad, fecha_venta) 
        VALUES (:id_vendedor, :id_cliente, :id_celular, :cantidad, :fecha_venta)
        RETURNING id
    """
    last_record_id = await db.execute(query=query, values=venta.dict())
    
    # Devolver la venta recién creada con JOIN
    return await get_venta_by_id(last_record_id)

async def get_venta_by_id(venta_id: int):
    """Obtiene una venta por ID con JOIN"""
    query = """
        SELECT 
            v.id,
            v.id_vendedor,
            v.id_cliente,
            v.id_celular,
            v.cantidad,
            v.fecha_venta,
            ve.nombre AS vendedor_nombre,
            ve.apellido AS vendedor_apellido,
            c.nombre AS cliente_nombre,
            c.apellido AS cliente_apellido,
            cel.marca AS celular_marca,
            cel.modelo AS celular_modelo,
            cel.precio AS celular_precio
        FROM ventas v
        INNER JOIN vendedores ve ON v.id_vendedor = ve.id
        INNER JOIN clientes c ON v.id_cliente = c.id
        INNER JOIN celulares cel ON v.id_celular = cel.id
        WHERE v.id = :id
    """
    venta = await db.fetch_one(query=query, values={"id": venta_id})
    if not venta:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    return venta

async def delete_venta(venta_id: int):
    """Elimina una venta"""
    query = "DELETE FROM ventas WHERE id = :id"
    result = await db.execute(query=query, values={"id": venta_id})
    if not result:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    return {"message": "Venta eliminada exitosamente"}

async def get_reportes_vendedores():
    """Obtiene reporte de ventas por vendedor"""
    query = """
        SELECT 
            ve.id,
            ve.nombre,
            ve.apellido,
            ve.email,
            COUNT(v.id) AS total_ventas,
            SUM(v.cantidad) AS total_celulares_vendidos,
            SUM(v.cantidad * cel.precio) AS total_dinero_generado
        FROM vendedores ve
        LEFT JOIN ventas v ON ve.id = v.id_vendedor
        LEFT JOIN celulares cel ON v.id_celular = cel.id
        GROUP BY ve.id, ve.nombre, ve.apellido, ve.email
        ORDER BY total_ventas DESC
    """
    reportes = await db.fetch_all(query=query)
    return reportes if reportes else []