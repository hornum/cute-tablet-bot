from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from cute_tablet_bot.config import settings


engine = create_async_engine(
    settings.database_url,
    echo=False,
)

async_session_maker = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)
