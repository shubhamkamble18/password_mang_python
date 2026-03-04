import sqlite3

DB_NAME = "passwords.db"


def connect_db():
    """Create connection to SQLite database"""
    conn = sqlite3.connect(DB_NAME)
    return conn


def create_tables():
    """Create required tables if not exists"""
    conn = connect_db()
    cursor = conn.cursor()

    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            master_password_hash TEXT NOT NULL
        )
    """)

    # Passwords table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            website TEXT NOT NULL,
            email TEXT NOT NULL,
            encrypted_password TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


# USER FUNCTIONS

def register_user(username, master_password_hash):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, master_password_hash) VALUES (?, ?)",
            (username, master_password_hash)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def login_user(username, master_password_hash):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM users WHERE username=? AND master_password_hash=?",
        (username, master_password_hash)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return user[0]  # return user_id
    return None


# PASSWORD FUNCTIONS

def add_password(user_id, website, email, encrypted_password):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO passwords (user_id, website, email, encrypted_password)
        VALUES (?, ?, ?, ?)
    """, (user_id, website, email, encrypted_password))

    conn.commit()
    conn.close()


def get_passwords(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, website, email, encrypted_password
        FROM passwords
        WHERE user_id=?
    """, (user_id,))

    data = cursor.fetchall()
    conn.close()
    return data


def delete_password(password_id, user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM passwords WHERE id=? AND user_id=?",
        (password_id, user_id)
    )

    conn.commit()
    conn.close()