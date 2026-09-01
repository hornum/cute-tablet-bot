from sqlalchemy.orm import DeclarativeBase

from cute_tablet_bot.config import settings


DATABASE_URL = settings.database_url

class Base(DeclarativeBase):
    pass
