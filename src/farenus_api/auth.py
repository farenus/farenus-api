import hashlib
import typing

import fastapi
import fastapi.security
import pydantic
import sqlalchemy

from farenus_api import database
from farenus_api import repositories

_api_key_header = fastapi.security.APIKeyHeader(name="X-API-Key")

ApiKey = typing.Annotated[str, fastapi.Depends(_api_key_header)]

Connection = typing.Annotated[
    sqlalchemy.Connection, fastapi.Depends(database.get_connection)
]


class Caller(pydantic.BaseModel):
    id: int
    name: str


def _hash_key(raw_key: str) -> str:
    return hashlib.sha256(raw_key.encode()).hexdigest()


def require_api_key(con: Connection, api_key: ApiKey) -> Caller:
    key_hash = _hash_key(api_key)
    row = repositories.auth.get_by_hash(con=con, key_hash=key_hash)
    if row is None:
        raise fastapi.HTTPException(
            status_code=fastapi.status.HTTP_401_UNAUTHORIZED,
            headers={"WWW-Authenticate": "X-API-Key"},
        )
    return Caller(id=row.id, name=row.name)


AuthCaller = typing.Annotated[Caller, fastapi.Depends(require_api_key)]


def require_scope(scope: str):
    def check(con: Connection, caller: AuthCaller) -> Caller:
        scopes = repositories.auth.list_scopes(con=con, key_id=caller.id)
        if scope not in scopes and "*" not in scopes:
            raise fastapi.HTTPException(status_code=403)
        return caller

    return check
