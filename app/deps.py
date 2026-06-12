from fastapi import Depends
from typing import Annotated
from sqlmodel import Session
from app.core.db import get_db



SessionDep = Annotated[Session, Depends(get_db)]
