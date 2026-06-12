import uuid
from typing import List, Any, Sequence
from fastapi import HTTPException
from sqlmodel import  select
from app.property.models import PropertyBase, Property, PropertyCreate, PropertyUpdate
from app.deps import SessionDep


def get_properties(*, session: SessionDep, skip: int = 0, limit: int = 10) -> Sequence[Any]:
    statement = select(Property).offset(skip).limit(limit)
    property_result = session.exec(statement).all()
    return property_result

def get_property_by_id(*, property_id: uuid.UUID, session: SessionDep) -> Property | None:
    property_result = session.get(Property, property_id)
    return property_result

def get_property_by_owner(*,owner_id: uuid.UUID, session: SessionDep) -> List[Property] | None:
    statement = select(Property).where(Property.owner_id == owner_id)
    property_result = session.exec(statement).all()
    return list(property_result)

def get_property_by_filter(*, session: SessionDep, is_rent: bool, skip: int = 0, limit: int = 100 ) -> List[Property] | None:
    statement = select(Property).where(Property.is_rent == is_rent)
    property_result = session.exec(statement).all()
    return list(property_result)

def add_property(*, session: SessionDep, property_in: PropertyCreate, owner_id: uuid.UUID) -> Property:
    db_property = Property.model_validate(property_in, update={'owner_id': owner_id})
    session.add(db_property)
    session.commit()
    session.refresh(db_property)
    return db_property

def update_property(*, session: SessionDep, property_in: PropertyUpdate, property_id: uuid.UUID) -> Property | None:
    db_property = session.get(Property, property_id)
    update_dict = property_in.model_dump(exclude_unset=True)
    db_property.sqlmodel_update(update_dict)
    session.add(db_property)
    session.commit()
    session.refresh(db_property)
    return db_property

def delete_property(*, session: SessionDep, property_id: uuid.UUID) -> dict[str, str]:
    db_property = session.get(Property, property_id)
    session.delete(db_property)
    session.commit()
    return {'message': f'Property: {property_id} deleted'}

