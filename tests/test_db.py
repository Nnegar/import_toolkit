import sqlite3, pytest
from toolkit.db import insert_records, create_schema
from toolkit.models import UserRecord,Role


@pytest.fixture
def conn():
    conn = sqlite3.connect(":memory:")
    create_schema(conn)
    return conn


RECORDS = [
    UserRecord(email="marco@x.com", first_name="Marco", last_name="Rossi", role=Role("admin")),
    UserRecord(email="anna@x.com", first_name="Anna", last_name="Bianchi", role=Role("viewer")),
    UserRecord(email="luca@x.com", first_name="Luca", last_name="Verdi", role=Role("viewer")),
]

def test_data_saves(tmp_path):
    db_path = tmp_path / "users.db"
    conn = sqlite3.connect(db_path)
    create_schema(conn)
    insert_records(conn, RECORDS)
    conn.close()
    conn = sqlite3.connect(db_path)
    assert conn.execute("SELECT email FROM users ORDER BY email").fetchall() == [("anna@x.com",),("luca@x.com",),("marco@x.com",)]
    conn.close()

def test_insert_users_stores_exact_rows(conn):
    row_num = insert_records(conn,RECORDS)
    assert row_num == 3
    user_list = conn.execute("""
                 SELECT email, first_name, last_name, role FROM users ORDER BY email
                 """).fetchall()
    assert user_list == [
    ("anna@x.com", "Anna", "Bianchi", "viewer"),
    ("luca@x.com", "Luca", "Verdi", "viewer"),
    ("marco@x.com", "Marco", "Rossi", "admin"),
    ]
    
def test_duplicate_email_raises(conn):
    insert_records(conn,RECORDS)
    with pytest.raises(sqlite3.IntegrityError):
        insert_records(conn, [UserRecord(email="marco@x.com", first_name="Marco", last_name="Rossi", role=Role("admin"))])