import time

import fastapi
import pydantic

from farenus_api import auth
from farenus_api import config

router = fastapi.APIRouter(prefix="/health", tags=["health"])


class HealthResponse(pydantic.BaseModel):
    status: str
    uptime_seconds: int


@router.get(
    "",
    response_model=HealthResponse,
    dependencies=[fastapi.Depends(auth.require_scope("health:read"))],
)
def root() -> HealthResponse:
    return HealthResponse(
        status="ok",
        uptime_seconds=round(time.time() - config.START_TIME),
    )
