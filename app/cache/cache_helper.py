import logging
from app.redis_client import redis_client

logger = logging.getLogger(__name__)
CACHE_TTL = 300  # 5 minutes


async def get_cached_product(product_id: int):
    key = f"product:{product_id}"
    try:
        return await redis_client.get(key)
    except Exception as e:
        logger.error(f"Redis GET error for {key}: {e}")
        return None


async def set_cached_product(product_id: int, data: str):
    key = f"product:{product_id}"
    try:
        await redis_client.set(key, data, ex=CACHE_TTL)
    except Exception as e:
        logger.error(f"Redis SET error for {key}: {e}")


async def invalidate_cached_product(product_id: int):
    key = f"product:{product_id}"
    try:
        await redis_client.delete(key)
    except Exception as e:
        logger.error(f"Redis DELETE error for {key}: {e}")
