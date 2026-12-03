import os
import psycopg
from psycopg.rows import dict_row
from datetime import datetime
import security_vulnerabilities_100 as sv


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


bd = get_connection()
cur = bd.cursor()

query = """
INSERT INTO security_vulnerabilities (
    vuln_id,
    title,
    cwe_id,
    vuln_type,
    component,
    endpoint,
    classification,
    discovered_at,
    severity,
    is_fixed,
    is_exploited,
    owner_team
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

for vulnerabilities in sv.security_vulnerabilities:
    a = cur.execute(query, vulnerabilities)

bd.commit()


