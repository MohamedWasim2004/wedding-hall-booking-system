#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgitb
cgitb.enable()

from http import cookies
import os
from config import get_connection

# 🔐 Admin auth check
cookie = cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
if "admin" not in cookie:
    print("<h3>Access denied. Please login as admin.</h3>")
    print('<a href="/cgi-bin/wedding/admin_login.py">Go to Admin Login</a>')
    exit()

conn = get_connection()
cur = conn.cursor()

cur.execute("""
    SELECT 
        b.id AS booking_id,
        u.name AS user_name,
        u.email AS user_email,
        h.hall_name,
        h.location,
        b.event_date,
        b.status,
        o.name AS owner_name
    FROM bookings b
    JOIN users u ON b.user_id = u.id
    JOIN halls h ON b.hall_id = h.id
    JOIN owners o ON h.owner_id = o.id
    ORDER BY b.event_date DESC
""")

bookings = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>All Bookings (Admin)</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
<nav class="navbar navbar-expand-lg navbar-dark bg-dark mb-4">
  <div class="container">
    <a class="navbar-brand" href="/cgi-bin/wedding/admin_dashboard.py">Admin Panel</a>
    <div class="ms-auto">
      <a href="/cgi-bin/wedding/admin_dashboard.py" class="btn btn-outline-light btn-sm me-2">Dashboard</a>
      <a href="/cgi-bin/wedding/index.py" class="btn btn-outline-light btn-sm me-2">Home</a>
      <a href="/cgi-bin/wedding/admin_logout.py" class="btn btn-danger btn-sm">Logout</a>
    </div>
  </div>
</nav>
<div class="container mt-5">
<h2>All Bookings</h2>

<table class="table table-bordered table-striped">
<tr>
    <th>ID</th>
    <th>User</th>
    <th>Email</th>
    <th>Hall</th>
    <th>Location</th>
    <th>Owner</th>
    <th>Date</th>
    <th>Status</th>
</tr>
""")

for b in bookings:
    print(f"""
    <tr>
        <td>{b['booking_id']}</td>
        <td>{b['user_name']}</td>
        <td>{b['user_email']}</td>
        <td>{b['hall_name']}</td>
        <td>{b['location']}</td>
        <td>{b['owner_name']}</td>
        <td>{b['event_date']}</td>
        <td>{b['status']}</td>
    </tr>
    """)

print("""
</table>

<a href="/cgi-bin/wedding/admin_dashboard.py" class="btn btn-secondary">Back to Dashboard</a>
</div>
</body>
</html>
""")

cur.close()
conn.close()
