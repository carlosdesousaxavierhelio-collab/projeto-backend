from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from core.database import get_banco

roteador = APIRouter(
    prefix="/saude",
    tags=["saude check"]
)

@roteador.get("")
def saude():
    return {
        "status": "up",
        "serviço": "estudante-api"
    }

@roteador.get("/db")
def saude_db(db: Session = Depends(get_banco)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "up",
            "banco de dados": "conectado"
        }
    except Exception as e:
        return {
            "status": "down",
            "banco de dados": f"erro de conexão: {str(e)}"
        }
    
    