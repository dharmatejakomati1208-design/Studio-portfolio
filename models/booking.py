from datetime import date
from models import get_db_connection

TIME_SLOTS = [
    "09:00 AM - 11:00 AM",
    "11:00 AM - 01:00 PM",
    "02:00 PM - 04:00 PM",
    "04:00 PM - 06:00 PM"
]

def get_all_slots():
    return TIME_SLOTS

def get_booked_slots(event_date):
    """
    Returns a list of time slots that are already booked for the given date.
    Excludes cancelled or rejected bookings.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT time_slot FROM bookings WHERE event_date = ? AND status NOT IN ('Rejected', 'Cancelled')",
        (event_date,)
    )
    booked = [row['time_slot'] for row in cursor.fetchall()]
    conn.close()
    return booked

def is_slot_available(event_date, time_slot):
    booked = get_booked_slots(event_date)
    return time_slot not in booked

def create_booking(user_id, service_id, event_date, time_slot):
    if not is_slot_available(event_date, time_slot):
        return None  # Slot double-booked prevention!
        
    conn = get_db_connection()
    cursor = conn.cursor()
    booking_date_str = date.today().strftime("%Y-%m-%d")
    try:
        cursor.execute(
            """INSERT INTO bookings (user_id, service_id, booking_date, event_date, time_slot, status) 
               VALUES (?, ?, ?, ?, ?, 'Pending')""",
            (user_id, service_id, booking_date_str, event_date, time_slot)
        )
        conn.commit()
        return cursor.lastrowid
    except Exception as e:
        print(f"Error creating booking: {e}")
        return None
    finally:
        conn.close()

def get_bookings_by_user(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """SELECT b.id, b.booking_date, b.event_date, b.time_slot, b.status, 
                  s.service_name, s.price, s.description
           FROM bookings b
           JOIN services s ON b.service_id = s.id
           WHERE b.user_id = ?
           ORDER BY b.event_date DESC, b.time_slot DESC""",
        (user_id,)
    )
    bookings = cursor.fetchall()
    conn.close()
    return bookings

def get_all_bookings():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """SELECT b.id, b.booking_date, b.event_date, b.time_slot, b.status, 
                  s.service_name, s.price, 
                  u.name as customer_name, u.email as customer_email
           FROM bookings b
           JOIN services s ON b.service_id = s.id
           JOIN users u ON b.user_id = u.id
           ORDER BY b.event_date DESC, b.time_slot DESC"""
    )
    bookings = cursor.fetchall()
    conn.close()
    return bookings

def get_booking_by_id(booking_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """SELECT b.id, b.user_id, b.booking_date, b.event_date, b.time_slot, b.status, 
                  s.service_name, s.price, s.description,
                  u.name as customer_name, u.email as customer_email
           FROM bookings b
           JOIN services s ON b.service_id = s.id
           JOIN users u ON b.user_id = u.id
           WHERE b.id = ?""",
        (booking_id,)
    )
    booking = cursor.fetchone()
    conn.close()
    return booking

def update_booking_status(booking_id, status):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE bookings SET status = ? WHERE id = ?",
            (status, booking_id)
        )
        conn.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Error updating booking status: {e}")
        return False
    finally:
        conn.close()
