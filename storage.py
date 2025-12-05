import sqlite3
from typing import List, Dict, Optional

DB_PATH = "tickets.db"

def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS tickets ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "customer_name TEXT,"
        "customer_email TEXT,"
        "subject TEXT,"
        "message TEXT,"
        "category TEXT,"
        "priority TEXT,"
        "ai_reply TEXT"
        ");"
    )
    conn.commit()
    conn.close()

def insert_ticket(data: Dict) -> int:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO tickets ("
        "customer_name, customer_email, subject, message, category, priority, ai_reply"
        ") VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            data["customer_name"],
            data["customer_email"],
            data["subject"],
            data["message"],
            data["category"],
            data["priority"],
            data["ai_reply"],
        ),
    )
    conn.commit()
    ticket_id = cur.lastrowid
    conn.close()
    return ticket_id

def list_tickets() -> List[Dict]:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM tickets ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    keys = [
        "id",
        "customer_name",
        "customer_email",
        "subject",
        "message",
        "category",
        "priority",
        "ai_reply",
    ]
    return [dict(zip(keys, row)) for row in rows]

def get_ticket(ticket_id: int) -> Optional[Dict]:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,))
    row = cur.fetchone()
    conn.close()
    if not row:
        return None
    keys = [
        "id",
        "customer_name",
        "customer_email",
        "subject",
        "message",
        "category",
        "priority",
        "ai_reply",
    ]
    return dict(zip(keys, row))
