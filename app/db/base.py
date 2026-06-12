# app/db/base.py

# 1. Импортируем саму базу метаданных
from sqlmodel import SQLModel

# 2. Импортируем ВСЕ модели приложения.
# Это заставит Python загрузить их в память одновременно перед стартом!
from app.users.models import User  # noqa
from app.property.models import Property  # noqa

# 3. Импортируем и вызываем принудительную склейку мапперов
from sqlalchemy.orm import configure_mappers
configure_mappers()