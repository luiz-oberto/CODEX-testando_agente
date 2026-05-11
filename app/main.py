from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator

from fastapi import FastAPI

from app.database import create_db_and_tables
from app.routes.student_routes import router as student_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # Para estudo/desenvolvimento, criamos a tabela automaticamente.
    create_db_and_tables()
    yield


app = FastAPI(
    title="API de Alunos",
    description="API REST para cadastro, consulta e gerenciamento de alunos.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def health_check() -> dict[str, str]:
    return {"status": "ok", "message": "API de alunos em execucao"}


app.include_router(student_router)
