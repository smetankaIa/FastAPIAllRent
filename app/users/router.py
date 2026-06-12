from fastapi import APIRouter, HTTPException
import uuid

from app.users.models import UserBase, User, UsersResponse, UserCreate, UserUpdate

from app.deps import SessionDep
from sqlmodel import select, func, col

from app.users import crud

router = APIRouter(prefix='/users', tags=['Users'])


@router.get('/{id}', response_model=User)
def get_user_by_id(user_id: uuid.UUID, session: SessionDep):
    user = crud.get_user_by_id(user_id=user_id, session=session)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@router.get('/username/{username}', response_model=User)
def get_user_by_username(username: str, session: SessionDep):
    user = crud.get_user_by_username(username=username, session=session)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user


@router.post('/', response_model=UserCreate)
def create_user(user_in: UserCreate, session: SessionDep):
    user = crud.create_user(user_in=user_in, session=session)
    return user


@router.put('/update/{user_id}', response_model=UserUpdate)
def update_user_profile(user_id: uuid.UUID, user_in: UserUpdate,  session: SessionDep):
    db_user = crud.get_user_by_id(session=session, user_id=user_id)
    # 2. Если такого id нет в базе — отдаем 404
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    updated_user = crud.update_user(session=session, db_user=db_user, user_in=user_in)
    return updated_user

@router.delete('/delete/{user_id}')
def delete_user_profile(user_id: uuid.UUID, session: SessionDep):
    db_user = crud.delete_user(session=session, user_id=user_id)
    
    return {'message': f'User {user_id} has been deleted'}