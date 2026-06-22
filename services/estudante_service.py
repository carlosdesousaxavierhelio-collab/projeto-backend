from fastapi import HTTPException

from models.estudante import Estudante
from repositories.estudantes_repository import EstudanteRepository

class EstudanteService:
    def __init__(self, repository: EstudanteRepository):
        self.repository = repository

    def criar_estudante(self, dados):
        estudante_existe = self.repository.get_by_email(
            dados.email
            )

        if estudante_existe:
            raise HTTPException(
                status_code=400,
                detail="email ja cadastrado"
            )
        
        estudante = Estudante(
            nome=dados.nome,
            email=dados.email,
            idade=dados.idade
        )

        estudante = self.repository.create(estudante)

        return {
            "mensagem": "estudante criado com sucesso",
            "objeto": estudante
        }
    
    def listar_estudantes(self):
        lista = self.repository.get_all()
        return {
            "mensagem": "estudantes listados com sucesso",
            "objeto": lista
        }

    def buscar_estudante(self, estudante_id: int):
        estudante = self.repository.get_by_id(
            estudante_id
        )

        if not estudante:
            raise HTTPException(
                status_code=404,
                detail="estudante nao encontrado"
            )
        
        return {
            "mensagem": "estudante encontrado com sucesso",
            "objeto": estudante
        }
    
    def atualizar_estudante(self, estudante_id: int, dados):
        estudante = self.repository.get_by_id(
            estudante_id
        )

        if not estudante:
            raise HTTPException(
                status_code=404,
                detail="estudante nao encontrado"
            )
        
        email_existente = self.repository.get_by_email(
            dados.email
        )

        if email_existente and email_existente.id != estudante_id:
            raise HTTPException(
                status_code=400,
                detail="email ja cadastrado"
            )
        estudante.nome = dados.nome
        estudante.email = dados.email
        estudante.idade = dados.idade

        estudante = self.repository.update(estudante)

        return {
            "mensagem": "estudante atualizado com sucesso",
            "objeto": estudante
        }

    def excluir_estudante(self, estudante_id: int):
        resposta = self.buscar_estudante(
            estudante_id
        )
        estudante = resposta["objeto"]
        self.repository.delete(estudante)
        return {
            "mensagem": "estudante excluido com sucesso",
            "objeto": estudante
        }

