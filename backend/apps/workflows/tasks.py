from __future__ import annotations

from celery import shared_task


@shared_task
def replay_pending_workflows() -> dict[str, int]:
    return {"replayed": 0}
