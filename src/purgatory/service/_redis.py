from typing import Any

try:
    from redis.asyncio import Redis as AioRedis

    AsyncRedis = AioRedis
except ImportError:
    AsyncRedis = Any

try:
    from redis import Redis

    class SyncRedis(Redis):
        def initialize(self) -> None:
            """Implement a dummy initialize to be compatible with the async version."""
except ImportError:
    SyncRedis = Any
