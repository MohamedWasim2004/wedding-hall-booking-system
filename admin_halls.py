#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgitb
cgitb.enable()

from http import cookies
import os
from config import get_connection

# Admin auth check (keep consistent with your admin_login.py)
cookie = cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
if "admin" not in cookie:   # change to admin_id if that's what you use everywhere
    print("<h3>Access denied. Please login as admin.</h3>")
    print('<a href="/cgi-bin/wedding/admin_login.py">Go to Admin Login</a>')
    exit()

conn = get_connection()
cur = conn.cursor()

cur.execute("""
    SELECT h.id, h.hall_name, h.location, h.price, h.capacity, o.name AS owner_name
    FROM halls h
    JOIN owners o ON h.owner_id = o.id
""")

halls = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>View All Halls</title>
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
<h2>All Halls</h2>

<table class="table table-bordered table-striped">
<tr>
    <th>ID</th>
    <th>Hall Name</th>
    <th>Location</th>
    <th>Price</th>
    <th>Capacity</th>
    <th>Owner</th>
</tr>
""")

for h in halls:
    print(f"""
    <tr>
        <td>{h['id']}</td>
        <td>{h['hall_name']}</td>
        <td>{h['location']}</td>
        <td>₹ {h['price']}</td>
        <td>{h['capacity']}</td>
        <td>{h['owner_name']}</td>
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
