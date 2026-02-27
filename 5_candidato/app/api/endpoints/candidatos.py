from fastapi import APIRouter, Depends, HTTPException
from app.schemas.candidato import CandidatoCreate, CandidatoResponse
from app.crud import crud_candidato
from app.db.database import get_db
import sqlite3

router = APIRouter()

@router.post("", response_model=CandidatoResponse, status_code=201)
def create_candidato(
    candidato: CandidatoCreate,
    db: sqlite3.Connection = Depends(get_db)
):
    created = crud_candidato.create_candidato(conn=db, candidato=candidato)
    if not created:
        raise HTTPException(status_code=400, detail="El DNI ya está registrado")
    return created