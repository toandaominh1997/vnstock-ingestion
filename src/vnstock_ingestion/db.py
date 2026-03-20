from sqlalchemy import create_engine, text

from vnstock_ingestion.config import settings


def get_engine():
    return create_engine(settings.sqlalchemy_url, pool_pre_ping=True)


def check_connection() -> tuple[bool, str]:
    try:
        engine = get_engine()
        with engine.connect() as conn:
            version = conn.execute(text('select version()')).scalar_one()
        return True, str(version)
    except Exception as exc:
        return False, str(exc)
