
import sqlite3
from toolkit.models import UserRecord

def create_schema(conn: sqlite3.Connection) -> None:
    conn.execute('''
        CREATE TABLE users(
        email TEXT PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        role TEXT NOT NULL
    )''')
    
    
def insert_records(conn: sqlite3.Connection, records: list[UserRecord])-> int:
    user_list = [(record.email, record.first_name,record.last_name,record.role.value) for record in records]
    cur= conn.executemany("INSERT INTO users(email,first_name,last_name,role) VALUES (?,?,?,?)",
                    user_list)
    conn.commit()
    return cur.rowcount
    

