from sqlalchemy.ext.asyncio import AsyncSession


from .user_repository import UserRepository
from .utm_repository import UtmRepository

class Repository:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repository = UserRepository(session)
        self.utm_repository = UtmRepository(session)

