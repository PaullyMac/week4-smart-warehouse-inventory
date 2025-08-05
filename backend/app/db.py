import os, psycopg2, psycopg2.extras

def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        dbname=os.getenv("DB_NAME", "warehouse"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "pass"),
    )

def fetch_inventory():
    with get_conn() as conn, conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
        cur.execute("SELECT * FROM inventory ORDER BY id;")
        return cur.fetchall()

def insert_scan(sku: str, status: str, quantity: int):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO inventory (sku, product_name, quantity, last_scanned, status)
            VALUES (%s, %s, %s, NOW(), %s)
            """,
            (sku, "Unknown", quantity, status.upper()),
        )
        conn.commit()