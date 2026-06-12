import uuid

from fastapi import HTTPException
from sqlmodel import select
from app.deps import SessionDep
from app.users.models import User, UserCreate, UserUpdate



def get_user_by_id(*,user_id: uuid.UUID , session: SessionDep) -> User | None:
    db_user = session.get(User, user_id)
    return db_user

def get_user_by_username(username: str, session: SessionDep) -> User | None:
    statement = select(User).where(User.username == username)
    user = session.exec(statement).first()
    return user

def create_user(*,session: SessionDep, user_in: UserCreate) -> User | None:
    db_user = User.model_validate(user_in)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


def update_user(*, session: SessionDep, db_user: User, user_in: UserUpdate) -> User:
    update_data = user_in.model_dump(exclude_unset=True)
    db_user.sqlmodel_update(update_data)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

def delete_user(*, session: SessionDep, user_id: uuid.UUID) -> None:
    db_user = session.get(User, user_id)
    session.delete(db_user)
    session.commit()
    return None


