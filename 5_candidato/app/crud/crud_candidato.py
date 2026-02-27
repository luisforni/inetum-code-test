import sqlite3
from app.schemas.candidato import CandidatoCreate

def create_candidato(conn: sqlite3.Connection, candidato: CandidatoCreate) -> CandidatoCreate | None:
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO candidatos (dni, nombre, apellido) VALUES (?, ?, ?)",
            (candidato.dni, candidato.nombre, candidato.apellido)
        )
        conn.commit()
        return candidato
    except sqlite3.IntegrityError:
        return None