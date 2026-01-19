from typing import Any, Sequence, Coroutine

from sqlalchemy import select, update, delete, and_, Row, RowMapping
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from database.models import Utm


class UtmRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_utm_by_id(self, id: int) -> Utm | None:
        """Найти пользователя по telegram_id"""
        result = await self.session.execute(
            select(Utm).where(Utm.id == int(id))
        )
        return result.scalar_one_or_none()

    async def update_statistics_by_id(self, id: int) -> Utm | None:
        """Найти пользователя по telegram_id"""
        result = await self.session.execute(
            select(Utm).where(Utm.id == int(id))
        )
        utm = result.scalar_one_or_none()
        utm.statistics = int(utm.statistics) + 1
        await self.session.commit()
        await self.session.refresh(utm)
        return utm

    async def create_utm(self, name: str) -> Utm:
        """Создать нового пользователя"""
        utm = Utm(
            name = name,
        )
        self.session.add(utm)
        await self.session.commit()
        await self.session.refresh(utm)
        return utm

    async def get_utms(self) -> Sequence[Row[Any] | RowMapping | Any]:
        """Найти пользователя по telegram_id"""
        result = await self.session.execute(
            select(Utm)
        )
        return result.scalars().all()

    async def delete_utm(self, utm_id: int) -> bool:
        """Удалить запись UTM по её идентификатору."""
        async with self.session.begin():
            result = await self.session.execute(
                select(Utm).where(Utm.id == int(utm_id))
            )
            utm = result.scalar_one_or_none()

            if utm is None:
                return False

            await self.session.delete(utm)
            return True