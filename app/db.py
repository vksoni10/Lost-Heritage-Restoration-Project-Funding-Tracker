# app/db.py
import os
from dotenv import load_dotenv
import psycopg2
from psycopg2 import pool

load_dotenv()

DB_HOST = os.getenv('DATABASE_HOST', 'localhost')
DB_PORT = os.getenv('DATABASE_PORT', '5432')
DB_NAME = os.getenv('DATABASE_NAME', 'HeritageRestoration')
DB_USER = os.getenv('DATABASE_USER', 'postgres')
DB_PASSWORD = os.getenv('DATABASE_PASSWORD', 'Postgres')

_pool = None

def init_db_pool(minconn=1, maxconn=10):
    global _pool
    if _pool is None:
        _pool = psycopg2.pool.SimpleConnectionPool(
            minconn,
            maxconn,
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
    return _pool

def get_conn():
    global _pool
    if _pool is None:
        init_db_pool()
    return _pool.getconn()

def put_conn(conn):
    global _pool
    if _pool:
        _pool.putconn(conn)

def query(sql, params=None, fetchone=False, fetchall=False, commit=False):
    """
    Helper to run queries.
    Set fetchone or fetchall to get data.
    Set commit=True for INSERT/UPDATE/DELETE.
    """
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params or ())
            if commit:
                conn.commit()
            if fetchone:
                return cur.fetchone()
            if fetchall:
                return cur.fetchall()
    finally:
        put_conn(conn)

def call_sql(sql, params=None, commit=False):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params or ())
            if commit:
                conn.commit()
            try:
                return cur.fetchall()
            except Exception:
                return None
    finally:
        put_conn(conn)
