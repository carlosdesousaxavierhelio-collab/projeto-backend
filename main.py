from fastapi import FastAPI

from core.database import Base
from core.database import motor

from rotas.saude import roteador as saude_roteador
from rotas.estudantes import roteador as estudantes_roteador
from rotas.usuarios import roteador as usuarios_roteador

from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=motor)

app = FastAPI(
    title="Mini API de Estudantes",
    description="primeira API do curso de programador web",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(saude_roteador)
app.include_router(estudantes_roteador)
app.include_router(usuarios_roteador)
@app.get("/")
def root():
    return {
        "application": "MiniAPI",
        "version": "1.0.0",
        "docs": "/docs",
        "saude": "/saude",
        "saude_banco": "/saude_banco"
    }