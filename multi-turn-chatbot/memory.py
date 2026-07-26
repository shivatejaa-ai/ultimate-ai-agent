import sqlite3

DB_NAME = "memory.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user TEXT,
            memory TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_memory(user, memory):
    conn = sqlite3.connect(DB_NAME)

    conn.execute(
        "INSERT INTO memories (user, memory) VALUES (?, ?)",
        (user, memory),
    )

    conn.commit()
    conn.close()


def get_memories(user):
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.execute(
        "SELECT memory FROM memories WHERE user=?",
        (user,),
    )

    memories = [row[0] for row in cursor.fetchall()]

    conn.close()

    return memories