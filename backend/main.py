from fastapi import FastAPI
from routers import celulares, clientes, usuarios, vendedores
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from database import db


app = FastAPI(
    title="API de Tienda de Celulares",
    description="Una API para gestionar celulares, clientes, vendedores y usuarios.",
    version="1.0.0"
)

# origins = [
#     "http://localhost:5173",  # Origen de tu frontend de React con Vite
# ]

app.add_middleware(
    CORSMiddleware,
    allow_origins="*", 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir las rutas de los diferentes módulos
app.include_router(celulares.router)
app.include_router(clientes.router)
app.include_router(usuarios.router)
app.include_router(vendedores.router)

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)