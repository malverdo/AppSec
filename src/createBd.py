import os
import psycopg
from psycopg.rows import dict_row
from datetime import datetime


def get_connection() -> psycopg.Connection:
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ.get("DB_PORT", "5432"),
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        row_factory=dict_row,
        connect_timeout=5,
    )

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS security_vulnerabilities (
    vuln_id         TEXT PRIMARY KEY,
    title           TEXT NOT NULL,
    cwe_id          TEXT NOT NULL,
    vuln_type       TEXT NOT NULL,
    component       TEXT NOT NULL,
    endpoint        TEXT NOT NULL,
    classification  TEXT NOT NULL,
    discovered_at   TIMESTAMP NOT NULL,
    severity        SMALLINT NOT NULL,
    is_fixed        BOOLEAN NOT NULL DEFAULT FALSE,
    is_exploited    BOOLEAN NOT NULL DEFAULT FALSE,
    owner_team      TEXT
);
"""

def main():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(CREATE_TABLE_SQL)


main()