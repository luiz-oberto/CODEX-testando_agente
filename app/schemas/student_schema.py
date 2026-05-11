from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


NameField = Annotated[str, Field(min_length=1, max_length=120)]
DDDField = Annotated[str, Field(pattern=r"^\d{2}$", examples=["81"])]
UFField = Annotated[str, Field(min_length=2, max_length=2, examples=["PE"])]


class StudentBase(BaseModel):
    name: NameField
    email: EmailStr
    ddd: DDDField
    phone: Annotated[str, Field(min_length=8, max_length=20, examples=["99999-1111"])]
    uf: UFField
    city: Annotated[str, Field(min_length=1, max_length=100, examples=["Recife"])]

    @field_validator("name", "city", "phone")
    @classmethod
    def strip_text(cls, value: str) -> str:
        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Campo obrigatorio nao pode ser vazio.")
        return cleaned_value

    @field_validator("uf")
    @classmethod
    def normalize_uf(cls, value: str) -> str:
        return value.strip().upper()


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
