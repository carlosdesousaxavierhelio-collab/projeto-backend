from fastapi import HTTPException

from repositories.usuario_repository import UsuarioRepository
from core.seguranca import gerar_hash, verificar_senha
from core.jwt import criar_token 
from models.usuario import Usuario

class UsuarioService:
    def __init__(self, repositorio: UsuarioRepository):
        self.repository = repositorio

    def criar_usuario(self, dados):
        usuario_existe = self.repository.get_by_email(dados.email)
        if usuario_existe:
            raise HTTPException(
            status_code=400,
            detail="Email já cadastrado"
            )
        
        senha_hash = gerar_hash(dados.senha)

        usuario = Usuario(
            nome=dados.nome,
            email=dados.email,
            senha=senha_hash
        )
        usuario = self.repository.create(usuario)

        return {
            "mensagem": "Usuário criado com sucesso",
            "objeto": {
                "id": usuario.id,
                "nome": usuario.nome,
                "email": usuario.email
            }
        }
    
    def listar_usuarios(self):
        usuarios = self.repository.get_all()
        return {
            "mensagem": "Usuários encontrados",
            "total": len(usuarios),
            "objeto": usuarios
            }
    
    def buscar_usuarios(self, usuario_id: int):
        usuario = self.repository.get_by_id(usuario_id)
        if not usuario:
            raise HTTPException(
                status_code=404,
                detail="Usuário não encontrado"
            )
        return {
            "mensagem": "Usuário encontrado",
            "objeto": usuario
        }
    

    
    def autenticar_usuario(self, email: str, senha: str):

        usuario = self.repository.get_by_email(email)

        if not usuario:
            raise HTTPException(
                status_code=401,
                detail="Email ou senha inválidos"
            )
        
        senha_valida = verificar_senha(senha, usuario.senha)

        if not senha_valida:
            raise HTTPException(
                status_code=401,
                detail="Email ou senha inválidos"
            )
        
        token = criar_token(
            {"sub": str(usuario.id),
            "email": usuario.email}
        )

        return {"access_token": token, "token_type": "bearer"}
