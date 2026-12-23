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
