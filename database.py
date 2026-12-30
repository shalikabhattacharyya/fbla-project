import sqlite3
from models import Volunteer
from typing import Optional 

DB_PATH = "volunteer.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS volunteers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            skills TEXT,
            availability TEXT,
            emergency_contact TEXT,
            is_active INTEGER DEFAULT 1,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS opportunities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            location TEXT,
            category TEXT,
            required_skills TEXT,
            is_active INTEGER DEFAULT 1,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP       
        )
    """)
    conn.execute(""" 
        CREATE TABLE IF NOT EXISTS shifts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            opportunity_id INTEGER NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            capacity INTEGER NOT NULL,
            FOREIGN KEY (opportunity_id) REFERENCES opportunities(id)        
        ) 
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS signups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            volunteer_id INTEGER NOT NULL,
            shift_id INTEGER NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(volunteer_id, shift_id),
            FOREIGN KEY(volunteer_id) REFERENCES volunteers(id),
            FOREIGN KEY (shift_id) REFERENCES shifts (id)       
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS hours_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            signup_id INTEGER NOT NULL,
            attended INTEGER DEFAULT 0,
            hours REAL NOT NULL,
            notes TEXT,
            logged_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (signup_id) REFERENCES signups(id)        
        )
    """)

    conn.commit()
    conn.close()

def add_volunteer(v: Volunteer) -> int:
    conn = get_connection()
    cursor = conn.execute("""
        INSERT INTO volunteers
            (first_name, last_name, email, phone, skills,
            availability, emergency_contact, is_active)
        VALUES (?,?,?,?,?,?,?,?)
    """,
        (v.first_name, v.last_name, v.email, v.phone, v.skills, 
        v.availability, v.emergency_contact, int(v.is_active))
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def _row_to_volunteer(row) -> Volunteer:
    return Volunteer(
        id = row["id"],
        first_name=row["first_name"],
        last_name=row["last_name"],
        email=row["email"],
        phone=row["phone"],
        skills=row["skills"],
        availability=row["availability"],
        emergency_contact=row["emergency_contact"],
        is_active=bool(row["is_active"]),
        created_at=row["created_at"],        
    )

def get_all_volunteers(active_only:bool = True) -> list[Volunteer]:
    conn  = get_connection()
    if active_only:
        rows = conn.execute(
            "SELECT * FROM volunteers WHERE is_active = 1 ORDER BY last_name, first_name"
        ).fetchall()
    else:
        rows=conn.execute(
            "SELECT * FROM volunteers ORDER BY last_name, first_name"
        ).fetchall()
    conn.close()
    return [_row_to_volunteer(r) for r in rows]

def update_volunteer(v: Volunteer) -> None:
    conn = get_connection()
    conn.execute("""
        UPDATE volunteers 
        SET first_name = ?, last_name = ?, email = ?, phone = ?, skills = ?, availability = ?, emergency_contact = ?, is_active = ?
        WHERE id = ?
        """, (v.first_name, v.last_name, v.email, v.phone, v.skills,
          v.availability, v.emergency_contact, int(v.is_active), v.id))
    conn.commit()
    conn.close()

def archive_volunteer(volunteer_id: int) -> None:
    conn = get_connection()
    conn.execute("""
        UPDATE volunteers SET is_active = 0 WHERE id = ?
    """, (volunteer_id,))
    conn.commit()
    conn.close()
    
def get_volunteer(volunteer_id: int) -> Optional[Volunteer]:
    conn = get_connection()
    row = conn.execute("""
        SELECT * FROM volunteers WHERE id = ?

    """, (volunteer_id,)).fetchone()
    conn.close()

    if row:
        return _row_to_volunteer(row)
    else:
        return None
    

if __name__ == "__main__":
    create_tables()
    print("Tables created")