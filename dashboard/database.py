
import pandas as pd
from sqlalchemy import text

from src.database.connection import get_engine


def get_jobs():
    engine = get_engine()

    query = text("""
        SELECT *
        FROM jobs
    """)

    try:
        with engine.connect() as connection:
            df = pd.read_sql(query, connection)
        return df
    finally:
        engine.dispose()
