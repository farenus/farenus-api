import datetime
import typing

import fastapi
import pydantic

from farenus_api import auth
from farenus_api import database
from farenus_api import repositories

router = fastapi.APIRouter(prefix="/weather", tags=["weather"])

Connection = typing.Annotated[typing.Any, fastapi.Depends(database.get_connection)]


class ReadingBase(pydantic.BaseModel):
    temperature: float
    humidity: float
    pressure: float


class ReadingRequest(ReadingBase):
    pass


class ReadingResponse(ReadingBase):
    station_id: str
    id: int
    read_at: datetime.datetime


@router.get("")
def root():
    pass


@router.post(
    "/stations/{station_id}/readings",
    status_code=201,
    response_model=ReadingResponse,
    dependencies=[fastapi.Depends(auth.require_scope("weather:write"))],
)
def create_reading(
    station_id: str,
    reading: ReadingRequest,
    con: Connection,
):
    return repositories.weather.insert_reading(con, station_id, **reading.model_dump())


@router.get(
    "/stations/{station_id}/readings",
    response_model=list[ReadingResponse],
)
def list_readings(
    station_id: str,
    con: Connection,
    limit: int = 60,
):
    return repositories.weather.list_readings(con, station_id, limit)
