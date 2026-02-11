#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgitb
cgitb.enable()

from http import cookies
import os
from config import get_connection

# 🔐 Owner auth check
cookie = cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
owner_id = None
if "owner_id" in cookie:
    owner_id = cookie["owner_id"].value

if not owner_id:
    print("<h3>Please login as owner.</h3>")
    print('<a href="/cgi-bin/wedding/owner_login.py">Go to Owner Login</a>')
    exit()

try:
    conn = get_connection()
    cur = conn.cursor()

    # Stats for this owner
    cur.execute("SELECT COUNT(*) AS total_halls FROM halls WHERE owner_id=%s", (owner_id,))
    total_halls = cur.fetchone()["total_halls"]

    cur.execute("""
        SELECT COUNT(*) AS total_bookings
        FROM bookings b
        JOIN halls h ON b.hall_id = h.id
        WHERE h.owner_id=%s
    """, (owner_id,))
    total_bookings = cur.fetchone()["total_bookings"]

    cur.execute("""
        SELECT COUNT(*) AS pending_bookings
        FROM bookings b
        JOIN halls h ON b.hall_id = h.id
        WHERE h.owner_id=%s AND b.status='Pending'
    """, (owner_id,))
    pending_bookings = cur.fetchone()["pending_bookings"]

    cur.execute("""
        SELECT COUNT(*) AS paid_bookings
        FROM bookings b
        JOIN halls h ON b.hall_id = h.id
        WHERE h.owner_id=%s AND b.status='Paid'
    """, (owner_id,))
    paid_bookings = cur.fetchone()["paid_bookings"]

    cur.execute("""
        SELECT IFNULL(SUM(h.price), 0) AS revenue
        FROM bookings b
        JOIN halls h ON b.hall_id = h.id
        WHERE h.owner_id=%s AND b.status='Paid'
    """, (owner_id,))
    revenue = cur.fetchone()["revenue"]

    cur.close()
    conn.close()

except Exception as e:
    print("<h3>Dashboard Error</h3>")
    print("<pre>", e, "</pre>")
    exit()

print(f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Owner Dashboard</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">

<!-- Owner Navbar -->
<nav class="navbar navbar-expand-lg navbar-dark bg-primary mb-4">
  <div class="container">
    <a class="navbar-brand" href="/cgi-bin/wedding/owner_dashboard.py">Owner Panel</a>
    <div class="ms-auto">
      <a href="/cgi-bin/wedding/owner_dashboard.py" class="btn btn-outline-light btn-sm me-2">Dashboard</a>
      <a href="/cgi-bin/wedding/owner_halls.py" class="btn btn-outline-light btn-sm me-2">My Halls</a>
      <a href="/cgi-bin/wedding/owner_bookings.py" class="btn btn-outline-light btn-sm me-2">Bookings</a>
      <a href="/cgi-bin/wedding/owner_add_hall.py" class="btn btn-outline-light btn-sm me-2">Add Halls</a>
      <a href="/cgi-bin/wedding/index.py" class="btn btn-outline-light btn-sm me-2">Home</a>
      <a href="/cgi-bin/wedding/owner_logout.py" class="btn btn-danger btn-sm">Logout</a>
    </div>
  </div>
</nav>

<div class="container">
  <h2 class="mb-4">Welcome to Your Dashboard</h2>

  <div class="row g-3">
    <div class="col-md-3">
      <div class="card p-3 shadow-sm">
        <h6>Total Halls</h6>
        <h3>{total_halls}</h3>
      </div>
    </div>
    <div class="col-md-3">
      <div class="card p-3 shadow-sm">
        <h6>Total Bookings</h6>
        <h3>{total_bookings}</h3>
      </div>
    </div>
    <div class="col-md-3">
      <div class="card p-3 shadow-sm">
        <h6>Pending Bookings</h6>
        <h3>{pending_bookings}</h3>
      </div>
    </div>
    <div class="col-md-3">
      <div class="card p-3 shadow-sm">
        <h6>Paid Bookings</h6>
        <h3>{paid_bookings}</h3>
      </div>
    </div>
    <div class="col-md-3 mt-3">
      <div class="card p-3 shadow-sm">
        <h6>Total Revenue (Demo)</h6>
        <h3>₹ {revenue}</h3>
      </div>
    </div>
  </div>
</div>

</body>
</html>
""")
