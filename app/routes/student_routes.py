from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.student_schema import StudentCreate, StudentResponse, StudentUpdate
from app.services.student_service import StudentService


router = APIRouter(prefix="/students", tags=["Students"])
service = StudentService()


# As rotas recebem a requisicao HTTP e delegam as regras para a camada service.
@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(
    student_data: StudentCreate,
    db: Annotated[Session, Depends(get_db)],
):
    return service.create_student(db, student_data)


@router.get("", response_model=list[StudentResponse])
def list_students(
    db: Annotated[Session, Depends(get_db)],
    uf: Annotated[str | None, Query(min_length=2, max_length=2)] = None,
    city: str | None = None,
    ddd: Annotated[str | None, Query(pattern=r"^\d{2}$")] = None,
):
    return service.list_students(db, uf=uf, city=city, ddd=ddd)


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Annotated[Session, Depends(get_db)]):
    return service.get_student(db, student_id)


@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Annotated[Session, Depends(get_db)],
):
    return service.update_student(db, student_id, student_data)


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Annotated[Session, Depends(get_db)]):
    service.delete_student(db, student_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
