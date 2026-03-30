from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from src.utils.config import settings

DATABASE_URL = (
    f"postgresql+asyncpg://{settings.DB_USERNAME}:{settings.DB_PASSWORD}"
    f"@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
)

print(f"Connecting to database at {DATABASE_URL}")  # Debug log for connection string

engine = create_async_engine(DATABASE_URL, echo=False, pool_pre_ping=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def init_db():
    """Create all tables — in production use Alembic migrations instead."""
    async with engine.begin() as conn:
        # await conn.run_sync(Base.metadata.create_all)  # uncomment for dev auto-create
        pass


async def get_db() -> AsyncSession: # type: ignore
    """FastAPI dependency — equivalent to TypeORM's EntityManager injection."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
