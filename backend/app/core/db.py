from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import DeclarativeBase 

db_url = "postgresql+asyncpg://GGuser:GGpassword@localhost:5432"
engine = create_async_engine(db_url,echo=True)

class Base(DeclarativeBase):
    pass