from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.student import Student
from app.schemas.student_schema import StudentCreate, StudentUpdate


class StudentRepository:
    """Camada responsavel por conversar diretamente com o banco de dados."""

    def create(self, db: Session, student_data: StudentCreate) -> Student:
        student = Student(**student_data.model_dump())
        db.add(student)

        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise

        db.refresh(student)
        return student

    def list(
        self,
        db: Session,
        uf: str | None = None,
        city: str | None = None,
        ddd: str | None = None,
    ) -> list[Student]:
        # Montamos a query aos poucos para permitir filtros opcionais.
        query = select(Student).order_by(Student.id)

        if uf:
            query = query.where(Student.uf == uf.upper())
        if city:
            query = query.where(Student.city.ilike(f"%{city}%"))
        if ddd:
            query = query.where(Student.ddd == ddd)

        return list(db.scalars(query).all())

    def get_by_id(self, db: Session, student_id: int) -> Student | None:
        return db.get(Student, student_id)

    def get_by_email(self, db: Session, email: str) -> Student | None:
        query = select(Student).where(Student.email == email)
        return db.scalar(query)

    def update(self, db: Session, student: Student, student_data: StudentUpdate) -> Student:
        for field, value in student_data.model_dump().items():
            setattr(student, field, value)

        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise

        db.refresh(student)
        return student

    def delete(self, db: Session, student: Student) -> None:
        db.delete(student)
        db.commit()
