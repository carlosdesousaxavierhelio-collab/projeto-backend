from datetime import datetime, timedelta

from jose import jwt 

chave_secreta = "chavinho"
algoritmo = "HS256"
minutos_expiracao_token_acesso = 30

def criar_token(dados: dict):
    dados_token = dados.copy()

    expiracao = datetime.utcnow() + timedelta (minutes=minutos_expiracao_token_acesso)

    dados_token.update({"exp": expiracao})

    return jwt.encode(
        dados_token,
        chave_secreta,
        algorithm=algoritmo
    )

