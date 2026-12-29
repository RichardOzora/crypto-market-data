import os

from app.database import get_connection


def test_database_connection():
    """Verify that the application connects to the intended database."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT current_database(), current_user;")
            result = cur.fetchone()

    assert result is not None
    assert result[0] == "crypto_market_data"
    assert result[1] == os.environ["DB_USER"]

