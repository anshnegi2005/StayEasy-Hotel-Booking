from database.config import CONFIG
import mysql.connector


DB_NAME = "hotel_db"
TABLE = "destination_bookings"


def run(query, values=None, fetch=False):
    conn = mysql.connector.connect(**CONFIG)
    cur = conn.cursor()
    try:
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cur.execute(f"USE {DB_NAME}")
        cur.execute(f"""
            CREATE TABLE IF NOT EXISTS {TABLE} (
                booking_id INT AUTO_INCREMENT PRIMARY KEY,
                customer_name VARCHAR(100), phone VARCHAR(10),
                city VARCHAR(50), destination VARCHAR(50),
                room_no INT, room_type VARCHAR(20),
                check_in DATE, check_out DATE, price_per_night INT,
                total_amount INT,
                status VARCHAR(20) DEFAULT 'Booked'
            )
        """)
        cur.execute(query, values or ())
        if fetch:
            return cur.fetchall()
        conn.commit()
    finally:
        cur.close()
        conn.close()


def insert(values):
    run(f"""INSERT INTO {TABLE} (customer_name, phone, city, destination,
            room_no, room_type, check_in, check_out, price_per_night, total_amount)
            VALUES ({", ".join(["%s"] * 10)})""", values)


def fetch_record():
    return run(f"SELECT * FROM {TABLE} ORDER BY booking_id", fetch=True)


def cancel_booking(booking_id):
    run(f"UPDATE {TABLE} SET status='Cancelled' WHERE booking_id=%s", (int(booking_id),))


def delete_all():
    run(f"TRUNCATE TABLE {TABLE}")
