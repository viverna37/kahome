from typing import Any, Sequence

from sqlalchemy import select, update, delete, and_, Row, RowMapping
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from database.models import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_user_by_telegram_id(self, telegram_id: int) -> User | None:
        """Найти пользователя по telegram_id"""
        result = await self.session.execute(
            select(User).where(User.user_id == telegram_id)
        )
        return result.scalar_one_or_none()

    async def get_user_by_username(self, username: str) -> User | None:
        """Найти пользователя по telegram_id"""
        result = await self.session.execute(
            select(User).where(User.username == username)
        )
        return result.scalar_one_or_none()

    async def get_users(self) -> Sequence[Row[Any] | RowMapping | Any]:
        """Весь массив пользователей"""
        result = await self.session.execute(
            select(User)
        )
        return result.scalars().all()

    async def create_user(self, telegram_id: int, full_name: str, username: str = None) -> User:
        """Создать нового пользователя"""

        user = User(
            user_id=int(telegram_id),
            username=username,
            full_name=full_name
        )
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user
