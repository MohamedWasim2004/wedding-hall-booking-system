#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgi
import cgitb
cgitb.enable()

from config import get_connection
from http import cookies
import os

form = cgi.FieldStorage()
booking_id = form.getvalue("booking_id")

cookie = cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user_id = None
if "user_id" in cookie:
    user_id = cookie["user_id"].value

if not user_id or not booking_id:
    print("<h3>Invalid payment request.</h3>")
    exit()

try:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE bookings 
        SET status = 'Paid'
        WHERE id = %s AND user_id = %s
    """, (booking_id, user_id))

    conn.commit()

    print("""
    <h2 style="color:green;">Payment Successful!</h2>
    <a href="/cgi-bin/wedding/my_bookings.py">Go to My Bookings</a>
    """)

except Exception as e:
    print("<h3>Payment failed</h3>")
    print("<pre>", e, "</pre>")

finally:
    try:
        cur.close()
        conn.close()
    except:
        pass
