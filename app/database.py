import os   

import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection() -> psycopg.Connection:
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5,
    )

# if __name__ == "__main__":
#     with get_connection() as conn:
#         with conn.cursor() as cur:
#             cur.execute("SELECT current_database(), current_user;")
#             result = cur.fetchone()

#             print("Database connected successfully!")
#             print(f"Database: {result[0]}")
#             print(f"User: {result[1]}")