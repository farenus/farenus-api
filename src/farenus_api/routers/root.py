import fastapi
import pydantic

from farenus_api import config

router = fastapi.APIRouter(tags=["root"])


class RootResponse(pydantic.BaseModel):
    name: str
    version: str
    source: str


@router.get(
    "/",
    response_model=RootResponse,
)
def root() -> RootResponse:
    return RootResponse(
        name=config.META["name"],
        version=config.META["version"],
        source=config.META["urls"]["repository"],
    )
