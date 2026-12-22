import sqlalchemy

from farenus_api import config


def create_engine():
    if config.DATABASE_BACKEND == "sqlite":
        config.SQLITE_PATH.parent.mkdir(parents=True, exist_ok=True)
        engine = sqlalchemy.create_engine(f"sqlite:///{config.SQLITE_PATH}")
        return engine
    if config.DATABASE_BACKEND == "mariadb":
        url = sqlalchemy.engine.URL.create(
            drivername="mariadb+pymysql",
            username=config.MARIADB_USER,
            password=config.MARIADB_PASSWORD,
            host=config.MARIADB_HOST,
            port=config.MARIADB_PORT,
            database=config.MARIADB_DATABASE,
        )
        engine = sqlalchemy.create_engine(url)
        return engine
    raise ValueError(f"nieobsługiwany backend: {config.DATABASE_BACKEND}")


engine = create_engine()
metadata = sqlalchemy.MetaData()


def get_connection():
    with engine.begin() as con:
        yield con


def init():
    metadata.create_all(engine)
