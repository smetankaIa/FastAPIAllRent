import uuid
from fastapi import APIRouter
from app.deps import SessionDep
from app.property import crud
from app.property.models import Property, PropertyCreate, PropertyUpdate

router = APIRouter(prefix='/property',tags=['Property'])
#Без проверки
@router.get('/',response_model=list[Property])
def get_properties(session: SessionDep, skip: int = 0, limit: int = 100):
    properties = crud.get_properties(session=session, skip=skip, limit=limit)
    return properties

#С проверкой на
@router.get('/rent', response_model=list[Property])
def get_rent_properties(session: SessionDep, is_rent: bool = True, skip: int = 0, limit: int = 100):
    properties = crud.get_property_by_filter(session=session, is_rent=is_rent, skip=skip, limit=limit)
    return properties

@router.get('/{property_id}', response_model=Property)
def get_property(session: SessionDep, property_id: uuid.UUID):
    property = crud.get_property_by_id(session=session, property_id=property_id)
    return property

@router.get('/owner/{owner_id}')
def get_rent_properties_by_owner(session: SessionDep, owner_id: uuid.UUID):
    properties = crud.get_property_by_owner(session=session, owner_id=owner_id)
    return properties

@router.post('/add', response_model=PropertyCreate)
def add_properties(properties: PropertyCreate, session: SessionDep, owner_id: uuid.UUID):
    properties = crud.add_property(session=session, property_in=properties, owner_id=owner_id)
    return properties

@router.put('/update/{property_id}', response_model=PropertyUpdate)
def update_properties(property_id: uuid.UUID,  property_in: PropertyUpdate, session: SessionDep):
    property = crud.update_property(session=session, property_in=property_in, property_id=property_id)
    return property

@router.delete('/delete/{property_id}')
def delete_properties(property_id: uuid.UUID, session: SessionDep):
    property = crud.delete_property(session=session, property_id=property_id)
    return {'message': f'Property: {property_id} deleted'}