from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.student import Student
from app.repositories.student_repository import StudentRepository
from app.schemas.student_schema import StudentCreate, StudentUpdate


class StudentService:
    """Camada de regras da aplicacao antes de acessar o banco."""

    def __init__(self) -> None:
        self.repository = StudentRepository()

    def create_student(self, db: Session, student_data: StudentCreate) -> Student:
        # Conferencia antecipada para devolver uma mensagem clara ao cliente.
        existing_student = self.repository.get_by_email(db, student_data.email)
        if existing_student:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ja existe um aluno cadastrado com este e-mail.",
            )

        try:
            return self.repository.create(db, student_data)
        except IntegrityError as exc:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ja existe um aluno cadastrado com este e-mail.",
            ) from exc

    def list_students(
        self,
        db: Session,
        uf: str | None = None,
        city: str | None = None,
        ddd: str | None = None,
    ) -> list[Student]:
        normalized_uf = uf.upper() if uf else None
        return self.repository.list(db, uf=normalized_uf, city=city, ddd=ddd)

    def get_student(self, db: Session, student_id: int) -> Student:
        student = self.repository.get_by_id(db, student_id)
        if not student:
            # FastAPI transforma HTTPException em uma resposta HTTP automaticamente.
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Aluno nao encontrado.",
            )
        return student

    def update_student(
        self,
        db: Session,
        student_id: int,
        student_data: StudentUpdate,
    ) -> Student:
        student = self.get_student(db, student_id)

        same_email_student = self.repository.get_by_email(db, student_data.email)
        if same_email_student and same_email_student.id != student_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ja existe outro aluno cadastrado com este e-mail.",
            )

        try:
            return self.repository.update(db, student, student_data)
        except IntegrityError as exc:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ja existe outro aluno cadastrado com este e-mail.",
            ) from exc

    def delete_student(self, db: Session, student_id: int) -> None:
        student = self.get_student(db, student_id)
        self.repository.delete(db, student)
