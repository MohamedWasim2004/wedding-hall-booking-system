#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgi
import cgitb
cgitb.enable()

from config import get_connection
from http import cookies
import os

form = cgi.FieldStorage()
hall_id = form.getvalue("hall_id")
event_date = form.getvalue("event_date")

# Get user_id from cookie
cookie = cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user_id = None
if "user_id" in cookie:
    user_id = cookie["user_id"].value

if not user_id:
    print("<h3>Please login to book a hall.</h3>")
    exit()

try:
    conn = get_connection()
    cur = conn.cursor()

    # 🔴 CHECK: Is this hall already approved for this date?
    cur.execute("""
        SELECT COUNT(*) AS cnt 
        FROM bookings 
        WHERE hall_id = %s 
          AND event_date = %s 
          AND status = 'Approved'
    """, (hall_id, event_date))

    result = cur.fetchone()

    if result["cnt"] > 0:
        print("""
        <h2 style="color:red;">This hall is already booked for this date.</h2>
        <a href="/cgi-bin/wedding/halls.py">Back to halls</a>
        """)
    else:
        # ✅ Insert as Pending
        cur.execute("""
                    INSERT INTO bookings (user_id, hall_id, event_date, status)
                    VALUES (%s, %s, %s, 'Pending')
                    """, (user_id, hall_id, event_date))
        conn.commit()

        booking_id = cur.lastrowid

        print(f"""
        <script>
            window.location.href = "/cgi-bin/wedding/payment.py?booking_id={booking_id}";
        </script>
        """)


except Exception as e:
    print("<h3>Error saving booking</h3>")
    print("<pre>", e, "</pre>")

finally:
    try:
        cur.close()
        conn.close()
    except:
        pass
