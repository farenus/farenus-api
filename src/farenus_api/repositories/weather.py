import datetime

import sqlalchemy

from farenus_api import database

measurements = sqlalchemy.Table(
    "weather_measurements",
    database.metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("station_id", sqlalchemy.String(32), nullable=False),
    sqlalchemy.Column("measured_at", sqlalchemy.String(32), nullable=False),
    sqlalchemy.Column("temperature", sqlalchemy.Float, nullable=False),
    sqlalchemy.Column("humidity", sqlalchemy.Float, nullable=False),
    sqlalchemy.Column("pressure", sqlalchemy.Float, nullable=False),
)

sqlalchemy.Index(
    "idx_weather_measurements_station_time",
    measurements.c.station_id,
    measurements.c.measured_at.desc(),
)


def insert_measurement(con, station_id, temperature, humidity, pressure):
    measured_at = datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds")

    result = con.execute(
        sqlalchemy.text(
            "INSERT INTO weather_measurements "
            "(station_id, measured_at, temperature, humidity, pressure) "
            "VALUES (:station_id, :measured_at, :temperature, :humidity, :pressure)"
        ),
        {
            "station_id": station_id,
            "measured_at": measured_at,
            "temperature": temperature,
            "humidity": humidity,
            "pressure": pressure,
        },
    )
    return {
        "id": result.lastrowid,
        "station_id": station_id,
        "measured_at": measured_at,
        "temperature": temperature,
        "humidity": humidity,
        "pressure": pressure,
    }


def list_measurements(con, station_id, limit):
    rows = (
        con.execute(
            sqlalchemy.text(
                "SELECT * FROM weather_measurements WHERE station_id = :station_id "
                "ORDER BY measured_at DESC LIMIT :limit"
            ),
            {"station_id": station_id, "limit": limit},
        )
        .mappings()
        .all()
    )
    return [dict(row) for row in rows]
