from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.endpoints import candidatos
from app.db.database import init_db
from app.core.config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan)

app.include_router(candidatos.router, prefix="/candidato", tags=["Candidatos"])