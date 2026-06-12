import uuid
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import DateTime
from datetime import datetime, timezone



def get_datetime_utc() -> datetime:
    return datetime.now(timezone.utc)

class PropertyBase(SQLModel):
    title: str = Field(nullable=False, max_length=128)
    description: str = Field(nullable=False, max_length=300,
                             description='Property Description maximum length 300 characters')
    price: float = Field(default=0,description='Property Price / If property for rent price per month')
    is_rent: bool = Field(nullable=False, default=True, description='Default for rent')
    address: str = Field(default=None, description='Property Address in one string', max_length=150)
    area: float = Field(description='Property Area square meters')
    floor: int = Field(description='Property Floor')
    owner_id: uuid.UUID = Field(foreign_key='user.id', ondelete='CASCADE', nullable=False)

class PropertyCreate(PropertyBase):
    pass

class PropertyUpdate(SQLModel):
    title: str | None = Field(nullable=False, max_length=128)
    description: str | None = Field(nullable=False, max_length=300,
                             description='Property Description maximum length 300 characters')
    price: float | None = Field(default=0, description='Property Price / If property for rent price per month')
    is_rent: bool | None = Field(nullable=False, default=True, description='Default for rent')
    address: str | None = Field(default=None, description='Property Address in one string', max_length=150)
    area: float | None = Field(description='Property Area square meters')
    floor: int | None = Field(description='Property Floor')

class Property(PropertyBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, nullable=False, primary_key=True)


    owner: User = Relationship(back_populates="properties")


class ResponseProperty(SQLModel):
    data: list[Property]
    count: int


