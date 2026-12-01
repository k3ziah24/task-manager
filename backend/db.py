import os
from pathlib import Path

import psycopg #postgres driver
from dotenv import load_dotenv #reads .env file
from psycopg.rows import dict_row #formats rows (in repsonse)

#read .env & get database to put in the enrionment
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://localhost/taskmanager")
SCHEMA_FILE = Path(__file__).with_name("schema.sql")

#open a connection
def get_conn():
    # opens postgres, returns each row as a tuple
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)

def init_db():
    with get_conn() as conn:
        conn.execute(SCHEMA_FILE.read_text())


