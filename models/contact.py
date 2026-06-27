from models import get_db_connection

def create_contact(name, email, message):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )
        conn.commit()
        return cursor.lastrowid
    except Exception as e:
        print(f"Error creating contact message: {e}")
        return None
    finally:
        conn.close()

def get_all_contacts():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contacts ORDER BY id DESC")
    contacts = cursor.fetchall()
    conn.close()
    return contacts
