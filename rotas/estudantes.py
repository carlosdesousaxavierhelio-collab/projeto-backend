from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.database import get_banco
from core.auth import obter_usuario_logado

from schema.estudante_schema import Estudantecreate, estudanteupdate
from repositories.estudantes_repository import EstudanteRepository
from services.estudante_service import EstudanteService

roteador = APIRouter(
    prefix="/estudantes",
    tags=["estudantes"]
)

@roteador.post(
    "/",
    # response_model=estudanteresponse,
    status_code=201
)
def criar(
    estudante: Estudantecreate,
    db: Session = Depends(get_banco),
    usuario=Depends(obter_usuario_logado),
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.criar_estudante(estudante)

@roteador.get(
    "",
    # response_model=list[estudanteresponse]
)
def listar(
    db: Session = Depends(get_banco)
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.listar_estudantes()

@roteador.get(
    "/{estudante_id}",
    # response_model=estudanteresponse
)
def buscar(
    estudante_id: int,
    db: Session = Depends(get_banco)
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.buscar_estudante(estudante_id)

@roteador.put(
    "/{estudante_id}",
    # response_model=estudanteresponse
)
def atualizar(
    estudante_id: int,
    estudante: estudanteupdate,
    db: Session = Depends(get_banco),
    usuario=Depends(obter_usuario_logado),
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.atualizar_estudante(estudante_id, estudante)
    
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.atualizar_estudante(estudante_id, estudante)

@roteador.delete(
    "/{estudante_id}",

    # response_model=estudanteresponse
)
def excluir(
    estudante_id: int,
    db: Session = Depends(get_banco),
    usuario=Depends(obter_usuario_logado),
):
    repository = EstudanteRepository(db)
    service = EstudanteService(repository)
    return service.excluir_estudante(estudante_id)