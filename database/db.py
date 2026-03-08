
# Placeholder database connection (PostgreSQL example)

import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="appointments",
        user="postgres",
        password="password"
    )
