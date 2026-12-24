import datetime
import typing

import fastapi
import pydantic

from farenus_api import auth
from farenus_api import database
from farenus_api import repositories

router = fastapi.APIRouter(prefix="/weather", tags=["weather"])

Connection = typing.Annotated[typing.Any, fastapi.Depends(database.get_connection)]


class MeasurementBase(pydantic.BaseModel):
    temperature: float
    humidity: float
    pressure: float


class MeasurementRequest(MeasurementBase):
    pass


class MeasurementResponse(MeasurementBase):
    station_id: str
    id: int
    measured_at: datetime.datetime


@router.get("")
def root():
    pass


@router.post(
    "/stations/{station_id}/measurements",
    status_code=201,
    response_model=MeasurementResponse,
    dependencies=[fastapi.Depends(auth.require_scope("weather:write"))],
)
def create_measurement(
    station_id: str,
    measurement: MeasurementRequest,
    con: Connection,
):
    return repositories.weather.insert_measurement(
        con, station_id, **measurement.model_dump()
    )


@router.get(
    "/stations/{station_id}/measurements",
    response_model=list[MeasurementResponse],
)
def list_measurements(
    station_id: str,
    con: Connection,
    limit: int = 60,
):
    return repositories.weather.list_measurements(con, station_id, limit)
