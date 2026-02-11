#!/usr/local/bin/python3
import cgitb
cgitb.enable()

import cgi, os
from config import get_connection

form = cgi.FieldStorage()

import http.cookies
import os

cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user_id = cookie.get("user_id").value if cookie.get("user_id") else None


# Get hall id
hall_id = form.getvalue("id")

# Read cookie
user_id = None
if "HTTP_COOKIE" in os.environ:
    cookies = os.environ["HTTP_COOKIE"]
    for c in cookies.split(";"):
        if "user_id=" in c:
            user_id = c.strip().split("=")[1]

msg = ""

# Handle booking
if "booking_date" in form:
    if not user_id:
        msg = "<div class='alert alert-danger'>Please login to book this hall.</div>"
    else:
        booking_date = form.getvalue("booking_date")
        con = get_connection()
        cur = con.cursor()

        # Check if already booked
        cur.execute("""
            SELECT * FROM bookings 
            WHERE hall_id=%s AND booking_date=%s
        """, (hall_id, booking_date))

        existing = cur.fetchone()

        if existing:
            msg = "<div class='alert alert-warning'>This hall is already booked for this date.</div>"
        else:
            cur.execute("""
                INSERT INTO bookings (user_id, hall_id, booking_date)
                VALUES (%s, %s, %s)
            """, (user_id, hall_id, booking_date))
            con.commit()
            msg = "<div class='alert alert-success'>Booking confirmed!</div>"

        con.close()

# Fetch hall details
con = get_connection()
cur = con.cursor()
cur.execute("SELECT * FROM halls WHERE id=%s", (hall_id,))
hall = cur.fetchone()
con.close()

print("Content-Type: text/html\n")

print(f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>{hall['hall_name']}</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<div class="container mt-4 col-md-8">
  <h2>{hall['hall_name']}</h2>
  <img src="{hall['image']}" class="img-fluid rounded mb-3">
  <p><strong>Location:</strong> {hall['location']}</p>
  <p>{hall['description']}</p>
  <p><strong>Capacity:</strong> {hall['capacity']}</p>
  <p><strong>Price:</strong> ₹ {hall['price']}</p>

  {msg}
""")
print(f"""
<form method="post" action="book_hall.py">
    <input type="hidden" name="hall_id" value="{hall_id}">
    <input type="hidden" name="user_id" value="{user_id}">
    <input type="date" name="event_date" class="form-control mb-3" required>
    <button type="submit" class="btn btn-success">Reserve</button>
</form>
""")

print(f""" 
  <a href="halls.py" class="btn btn-link mt-3">← Back to halls</a>
</div>
</body>
</html>
""")
