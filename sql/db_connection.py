import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()


def get_engine():
    """Create a SQLAlchemy engine from environment configuration.

    Set DATABASE_URL in a local .env file, for example:
    DATABASE_URL=mysql+pymysql://your_user:your_password@localhost/olist_ecommerce

    Never commit real credentials.
    """
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise RuntimeError(
            "DATABASE_URL is not set. Copy .env.example to .env and fill it in locally."
        )
    return create_engine(database_url)
