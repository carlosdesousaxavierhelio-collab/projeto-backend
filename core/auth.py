from fastapi import HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer

from jose import jwt, JWTError

from core.jwt import chave_secreta, algoritmo

schema_auth = OAuth2PasswordBearer(
    tokenUrl="/usuarios/login",
)

def obter_usuario_logado(
        token: str = Depends(schema_auth)
):
    try:
        payload = jwt.decode(
            token,
            chave_secreta,
            algorithms=[algoritmo]
        )

        usuario_id =payload.get("sub")

        if not usuario_id:
            raise HTTPException(
                status_code=401, 
                detail="token inválido",
            )
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="token inválido")