import os
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.config import settings

client = TestClient(app)

@pytest.fixture(autouse=True, scope="module")
def setup_test_db():
    settings.DATABASE_URL = "test_candidatos.db"
    from app.db.database import init_db
    init_db()
    yield
    if os.path.exists(settings.DATABASE_URL):
        os.remove(settings.DATABASE_URL)

def test_create_candidato():
    response = client.post(
        "/candidato/",
        json={"dni": "12345678A", "nombre": "Juan", "apellido": "Perez"}
    )
    assert response.status_code == 201
    assert response.json()["dni"] == "12345678A"

def test_create_candidato_duplicate():
    response = client.post(
        "/candidato/",
        json={"dni": "12345678A", "nombre": "Juan", "apellido": "Perez"}
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "El DNI ya está registrado"