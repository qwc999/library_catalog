from typing import Generic, TypeVar, Type
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

T = TypeVar('T')


class BaseRepository(Generic[T]):
    def __init__(self, session: AsyncSession, model: Type[T]):
        self.session = session
        self.model = model

    async def create(self, **kwargs) -> T:
        """Создать запись."""
        data = self.model(**kwargs)
        self.session.add(data)
        await self.session.commit()
        return data

    async def get_by_id(self, id: UUID) -> T | None:
        """
        Получить по ID.

        📝 Примечание: session.get() автоматически работает с primary key модели,
        независимо от его названия (id, book_id, user_id и т.д.)
        """
        return await self.session.get(self.model, id)

    async def update(self, id: UUID, **kwargs) -> T | None:
        """Обновить запись."""
        data = await self.get_by_id(id)
        if not data:
            return None
        for k, v in kwargs.items():
            if hasattr(data, k):
                setattr(data, k, v)
        await self.session.commit()
        return data

    async def delete(self, id: UUID) -> bool:
        """Удалить запись."""
        data = await self.get_by_id(id)
        if not data:
            return False
        await self.session.delete(data)
        await self.session.commit()
        return True

    async def get_all(
            self,
            limit: int = 100,
            offset: int = 0,
    ) -> list[T]:
        """Получить все записи с пагинацией."""
        statement = select(self.model).limit(limit).offset(offset)
        result = await self.session.execute(statement)
        return list(result.scalars().all())