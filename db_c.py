import psycopg2
from psycopg2.extras import RealDictCursor
import streamlit as st

try:
    conn_obj = psycopg2.connect(
        host=st.secrets["host"],
        database=st.secrets["database"],
        port=int(st.secrets["port"]),
        user=st.secrets["user"],
        password=st.secrets["password"],
        sslmode="require"
    )

    cursor_obj = conn_obj.cursor(
        cursor_factory=RealDictCursor
    )

    cursor_obj.execute("""
    CREATE TABLE IF NOT EXISTS users3(
        id SERIAL PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        password VARCHAR(100) NOT NULL
    )
    """)

    cursor_obj.execute("""
    CREATE TABLE IF NOT EXISTS files3(
        id SERIAL PRIMARY KEY,
        user_id INTEGER,
        file_name VARCHAR(255),
        file_type VARCHAR(100),
        file_url TEXT,
        upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id)
        REFERENCES users3(id)
        ON DELETE CASCADE
    )
    """)

    conn_obj.commit()

except Exception as e:
    st.error(f"Database Error: {e}")
    st.stop()