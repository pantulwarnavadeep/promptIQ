from arq import create_pool
from arq.connections import RedisSettings

from app.core.config import settings


async def enqueue_judge(interaction_id: str | None) -> str | None:
    if interaction_id is None:
        return None
    pool = await create_pool(RedisSettings.from_dsn(settings.redis_url))
    job = await pool.enqueue_job("run_judge", interaction_id)
    return job.job_id if job else None
