import sqlite3
import pandas as pd
from config import DATABASE_FILE, EXPORT_FILE


def create_database():
    """
    สร้าง database และ table leads
    """

    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER,
            name TEXT,
            email TEXT UNIQUE,
            phone TEXT,
            interest TEXT,
            budget REAL,
            urgency TEXT,
            message TEXT,
            source TEXT,
            lead_status TEXT
        )
    """)

    conn.commit()
    conn.close()

    print("Database checked/created successfully")


def save_leads_to_database(df):
    """
    บันทึกข้อมูล leads ลง database
    """

    if df.empty:
        print("No leads to save")
        return

    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()

    inserted_count = 0

    for _, row in df.iterrows():
        try:
            cursor.execute("""
                INSERT OR IGNORE INTO leads
                (lead_id, name, email, phone, interest, budget, urgency, message, source, lead_status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row["lead_id"],
                row["name"],
                row["email"],
                row["phone"],
                row["interest"],
                row["budget"],
                row["urgency"],
                row["message"],
                row["source"],
                row["lead_status"]
            ))

            if cursor.rowcount > 0:
                inserted_count += 1

        except sqlite3.Error as error:
            print(f"Database insert error: {error}")

    conn.commit()
    conn.close()

    print(f"Saved {inserted_count} new leads to database")


def export_leads_to_csv():
    """
    Export ข้อมูล lead ทั้งหมดจาก database เป็น CSV
    """

    conn = sqlite3.connect(DATABASE_FILE)

    df = pd.read_sql_query(
        "SELECT * FROM leads ORDER BY lead_status DESC, budget DESC",
        conn
    )

    conn.close()

    df.to_csv(EXPORT_FILE, index=False, encoding="utf-8-sig")

    print(f"Leads exported to CSV: {EXPORT_FILE}")