import datetime

import sqlalchemy

from farenus_api import database

readings = sqlalchemy.Table(
    "weather_readings",
    database.metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("station_id", sqlalchemy.String(32), nullable=False),
    sqlalchemy.Column("read_at", sqlalchemy.String(32), nullable=False),
    sqlalchemy.Column("temperature", sqlalchemy.Float, nullable=False),
    sqlalchemy.Column("humidity", sqlalchemy.Float, nullable=False),
    sqlalchemy.Column("pressure", sqlalchemy.Float, nullable=False),
)

sqlalchemy.Index(
    "idx_weather_readings_station_time",
    readings.c.station_id,
    readings.c.read_at.desc(),
)


def insert_reading(con, station_id, temperature, humidity, pressure):
    read_at = datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds")

    result = con.execute(
        sqlalchemy.text(
            "INSERT INTO weather_readings "
            "(station_id, read_at, temperature, humidity, pressure) "
            "VALUES (:station_id, :read_at, :temperature, :humidity, :pressure)"
        ),
        {
            "station_id": station_id,
            "read_at": read_at,
            "temperature": temperature,
            "humidity": humidity,
            "pressure": pressure,
        },
    )
    return {
        "id": result.lastrowid,
        "station_id": station_id,
        "read_at": read_at,
        "temperature": temperature,
        "humidity": humidity,
        "pressure": pressure,
    }


def list_readings(con, station_id, limit):
    rows = (
        con.execute(
            sqlalchemy.text(
                "SELECT * FROM weather_readings WHERE station_id = :station_id "
                "ORDER BY read_at DESC LIMIT :limit"
            ),
            {"station_id": station_id, "limit": limit},
        )
        .mappings()
        .all()
    )
    return [dict(row) for row in rows]
