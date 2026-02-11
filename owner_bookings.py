#!/usr/local/bin/python3
import cgitb
cgitb.enable()

print("Content-Type: text/html\n")

import pymysql
import http.cookies
import os
import cgi
from config import get_connection

# Read cookies
cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE", ""))
owner_id = cookie.get("owner_id")

if not owner_id:
    print("<h2>Please login as owner to view bookings.</h2>")
    exit()

owner_id = owner_id.value

form = cgi.FieldStorage()
action = form.getvalue("action")
booking_id = form.getvalue("booking_id")

try:
    conn = get_connection()
    cur = conn.cursor()

    if action and booking_id:
        if action == "approve":
            cur.execute("UPDATE bookings SET status='Approved' WHERE id=%s", (booking_id,))
        elif action == "reject":
            cur.execute("UPDATE bookings SET status='Rejected' WHERE id=%s", (booking_id,))
        conn.commit()

    cur.execute("""
        SELECT b.id, h.hall_name, b.event_date, b.status
        FROM bookings b
        JOIN halls h ON b.hall_id = h.id
        WHERE h.owner_id = %s
        ORDER BY b.event_date DESC
    """, (owner_id,))
    bookings = cur.fetchall()

    conn.close()

except Exception as e:
    print("<h3>Database Error:</h3>")
    print(e)
    exit()

print("""
<!DOCTYPE html>
<html>
<head>
    <title>Owner Dashboard</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-dark bg-primary mb-4">
  <div class="container">
    <a class="navbar-brand" href="/cgi-bin/wedding/owner_dashboard.py">Owner Panel</a>
    <div class="ms-auto">
      <a href="/cgi-bin/wedding/owner_dashboard.py" class="btn btn-outline-light btn-sm me-2">Dashboard</a>
      <a href="/cgi-bin/wedding/halls.py" class="btn btn-outline-light btn-sm me-2">Halls</a>
      <a href="/cgi-bin/wedding/owner_logout.py" class="btn btn-danger btn-sm">Logout</a>
    </div>
  </div>
</nav>
<div class="container mt-4">
    <h2>Bookings for Your Halls</h2>
    <table class="table table-bordered mt-3">
        <thead class="table-dark">
            <tr>
                <th>Hall</th>
                <th>Date</th>
                <th>Status</th>
                <th>Action</th>
            </tr>
        </thead>
        <tbody>
""")

if bookings:
    for b in bookings:
        print(f"""
        <tr>
            <td>{b['hall_name']}</td>
            <td>{b['event_date']}</td>
            <td>{b['status']}</td>
            <td>
                <form method="post" style="display:inline;">
                    <input type="hidden" name="booking_id" value="{b['id']}">
                    <button name="action" value="approve" class="btn btn-success btn-sm">Approve</button>
                </form>
                <form method="post" style="display:inline;">
                    <input type="hidden" name="booking_id" value="{b['id']}">
                    <button name="action" value="reject" class="btn btn-danger btn-sm">Reject</button>
                </form>
            </td>
        </tr>
        """)
else:
    print("<tr><td colspan='4' class='text-center'>No bookings found</td></tr>")

print("""
        </tbody>
    </table>
</div>
</body>
</html>
""")
