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

# Get logged-in user
cookie = cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user_id = None
if "user_id" in cookie:
    user_id = cookie["user_id"].value

if not user_id or not booking_id:
    print("<h3>Invalid access. Please login and try again.</h3>")
    exit()

try:
    conn = get_connection()
    cur = conn.cursor()

    # ✅ Correct column: hall_name
    cur.execute("""
        SELECT 
            b.id, 
            h.hall_name, 
            b.event_date, 
            h.price
        FROM bookings b
        JOIN halls h ON b.hall_id = h.id
        WHERE b.id = %s AND b.user_id = %s
    """, (booking_id, user_id))

    booking = cur.fetchone()

    if not booking:
        print("<h3>Booking not found.</h3>")
        exit()

    print(f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Payment</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body class="bg-light">
        <div class="container mt-5">
            <div class="card p-4 shadow">
                <h2>Payment Page</h2>
                <hr>
                <p><b>Hall:</b> {booking['hall_name']}</p>
                <p><b>Date:</b> {booking['event_date']}</p>
                <p><b>Amount:</b> ₹ {booking['price']}</p>

                <form method="post" action="/cgi-bin/wedding/process_payment.py">
                    <input type="hidden" name="booking_id" value="{booking_id}">
                    <button class="btn btn-success">Pay Now</button>
                </form>

                <br>
                <a href="/cgi-bin/wedding/my_bookings.py">Cancel</a>
            </div>
        </div>
    </body>
    </html>
    """)

except Exception as e:
    print("<h3>Error loading payment page</h3>")
    print("<pre>", e, "</pre>")

finally:
    try:
        cur.close()
        conn.close()
    except:
        pass
