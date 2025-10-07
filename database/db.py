from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# sqllite
DATABASE_URL = "sqlite+aiosqlite:///./test.db"

# DATABASE_URL = "postgresql+asyncpg://postgres:mysecretepassword@127.0.0.1/templatedbfastapi"

engine = create_async_engine(DATABASE_URL)

async_session = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()


async def get_session():
    async with async_session as session:
        yield session
