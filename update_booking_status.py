#!/usr/bin/env python3
print("Content-Type: text/html\n")

import cgi
import pymysql
from config import get_connection

form = cgi.FieldStorage()
booking_id = form.getvalue("booking_id")
status = form.getvalue("status")

conn = get_connection()
cur = conn.cursor()

# Update selected booking
cur.execute("UPDATE bookings SET status=%s WHERE id=%s", (status, booking_id))

# If approved → auto reject other bookings for same hall & date
if status == "Approved":
    cur.execute("""
        UPDATE bookings b1
        JOIN bookings b2 
        ON b1.hall_id = b2.hall_id 
        AND b1.event_date = b2.event_date
        SET b1.status = 'Rejected'
        WHERE b2.id = %s AND b1.id != %s
    """, (booking_id, booking_id))

conn.commit()
cur.close()
conn.close()

print("""
<script>
alert("Booking status updated successfully!");
window.location.href = "owner_bookings.py";
</script>
""")
