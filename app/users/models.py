import uuid
from datetime import date, datetime
from pydantic import EmailStr,field_validator
from typing import TYPE_CHECKING, List

from sqlalchemy import JSON, text
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    # Этот импорт виден ТОЛЬКО линтерам и IDE. В рантайме он игнорируется.
    from app.property.models import Property

class UserBase(SQLModel):
    username: str =Field(nullable=False, description='Username', max_length=64, unique=True)
    email: EmailStr = Field(nullable=False,unique=True, max_length=256, description='Email address')
    phone_number: str = Field(nullable=False, description='Phone number')
    f_name: str = Field(max_length=64, description='First Name')
    l_name: str = Field(max_length=64, description='Last Name')
    date_of_birth: date = Field(default=date.today(), description='Date of Birth')
    is_owner: bool = Field(default=False, description='Is Owner status')

    @field_validator("date_of_birth")
    @classmethod
    def validate_date_of_birth(cls, values: date):
        if values and values >= datetime.now().date():
            raise ValueError('Дата рождения должна быть в прошлом')
        return values

class UserCreate(UserBase):
    pass

class UserUpdate(SQLModel):
    username: str | None = Field(nullable=False, description='Username', max_length=64, unique=True, default=None)
    email: EmailStr | None = Field(nullable=False, unique=True, max_length=256, description='Email address', default=None)
    phone_number: str | None = Field(nullable=False, description='Phone number', default=None)
    f_name: str | None = Field(max_length=64, description='First Name', default=None)
    l_name: str | None = Field(max_length=64, description='Last Name', default=None)
    date_of_birth: date | None = Field(default=date.today(), description='Date of Birth')
    is_owner: bool | None = Field(default=False, description='Is Owner status')

class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

    properties: list["Property"] = Relationship(
        back_populates="owner",
        sa_relationship_kwargs={
            "cascade": "all, delete-orphan",
        },
    )


    is_admin: bool = Field(default=False)
    is_active: bool = Field(default=True)


class UsersResponse(SQLModel):
    data: List[UserBase]  # Список пользователей (используем базовую схему)
    count: int


