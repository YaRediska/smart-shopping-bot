"""
Заглушка для Redis: хранит данные в памяти.
В продакшене заменить на реальный redis.asyncio.
"""

from typing import Any, Optional


class RedisStub:
    """In-memory заглушка с интерфейсом set/get для сессий и кэша."""

    def __init__(self) -> None:
        self._store: dict[str, str] = {}

    async def set(self, key: str, value: str, ex: Optional[int] = None) -> None:
        self._store[key] = value
        # ex (ttl) игнорируем в заглушке

    async def get(self, key: str) -> Optional[str]:
        return self._store.get(key)

    async def delete(self, key: str) -> None:
        self._store.pop(key, None)


# Синглтон для использования в боте
redis_stub = RedisStub()
