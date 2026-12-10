from arq.connections import RedisSettings

from app.core.config import settings
from app.workers.tasks import run_judge


class WorkerSettings:
    functions = [run_judge]
    redis_settings = RedisSettings.from_dsn(settings.redis_url)
    max_jobs = 4
    job_timeout = 180
