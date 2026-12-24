import datetime

import sqlalchemy

from farenus_api import database

api_keys = sqlalchemy.Table(
    "auth_api_keys",
    database.metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("name", sqlalchemy.String(64), nullable=False, unique=True),
    sqlalchemy.Column("key_hash", sqlalchemy.String(64), nullable=False, unique=True),
    sqlalchemy.Column("created_at", sqlalchemy.DateTime, nullable=False),
)

api_key_scopes = sqlalchemy.Table(
    "auth_api_key_scopes",
    database.metadata,
    sqlalchemy.Column(
        "key_id",
        sqlalchemy.Integer,
        sqlalchemy.ForeignKey("auth_api_keys.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    sqlalchemy.Column("scope", sqlalchemy.String(64), primary_key=True),
)


def create_key(con: sqlalchemy.Connection, name: str, key_hash: str) -> int:
    created_at = datetime.datetime.now(datetime.UTC)
    statement = sqlalchemy.insert(api_keys).values(
        name=name, key_hash=key_hash, created_at=created_at
    )
    result = con.execute(statement)
    return result.inserted_primary_key[0]


def add_scopes(con: sqlalchemy.Connection, key_id: int, scopes: list[str]) -> None:
    for scope in scopes:
        statement = sqlalchemy.insert(api_key_scopes).values(key_id=key_id, scope=scope)
        con.execute(statement)


def get_by_hash(con: sqlalchemy.Connection, key_hash: str) -> sqlalchemy.Row | None:
    statement = sqlalchemy.select(api_keys).where(api_keys.c.key_hash == key_hash)
    result = con.execute(statement)
    return result.one_or_none()


def list_scopes(con: sqlalchemy.Connection, key_id: int) -> list[str]:
    statement = sqlalchemy.select(api_key_scopes.c.scope).where(
        api_key_scopes.c.key_id == key_id
    )
    result = con.execute(statement)
    return list(result.scalars().all())
