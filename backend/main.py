from fastapi import FastAPI
from routers import celulares, clientes, vendedores, ventas, auth
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from database import db


app = FastAPI(
    title="API de Tienda de Celulares",
    description="Una API para gestionar celulares, clientes, vendedores y ventas.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins="*", 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir las rutas de los diferentes módulos (SIN usuarios)
app.include_router(auth.router)
app.include_router(celulares.router)
app.include_router(clientes.router)
app.include_router(vendedores.router)
app.include_router(ventas.router)

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)