from models import get_db_connection

def get_all_services():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM services")
    services = cursor.fetchall()
    conn.close()
    return services

def get_service_by_id(service_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM services WHERE id = ?", (service_id,))
    service = cursor.fetchone()
    conn.close()
    return service

def add_service(service_name, description, price):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO services (service_name, description, price) VALUES (?, ?, ?)",
            (service_name, description, float(price))
        )
        conn.commit()
        return cursor.lastrowid
    except Exception as e:
        print(f"Error adding service: {e}")
        return None
    finally:
        conn.close()

def update_service(service_id, service_name, description, price):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE services SET service_name = ?, description = ?, price = ? WHERE id = ?",
            (service_name, description, float(price), service_id)
        )
        conn.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Error updating service: {e}")
        return False
    finally:
        conn.close()

def delete_service(service_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM services WHERE id = ?", (service_id,))
        conn.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Error deleting service: {e}")
        return False
    finally:
        conn.close()
