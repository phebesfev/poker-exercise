# db pool init
import os
import asyncpg
from typing import Optional

POOL: Optional[asyncpg.Pool] = None

async def init_db_pool(dsn: str):
    global POOL
    if POOL is None:
        POOL = await asyncpg.create_pool(dsn)

async def get_pool():
    if POOL is None:
        raise RuntimeError("DB pool not initialized")
    return POOL
