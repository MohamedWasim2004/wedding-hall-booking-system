#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgitb
cgitb.enable()

from http import cookies
import os
from config import get_connection

# 🔐 Safe cookie handling
cookie = cookies.SimpleCookie()
raw_cookie = os.environ.get("HTTP_COOKIE")
if raw_cookie:
    cookie.load(raw_cookie)

if "admin" not in cookie:
    print("<h3>Access denied. Please login as admin.</h3>")
    print('<a href="/cgi-bin/wedding/admin_login.py">Go to Admin Login</a>')
    exit()

try:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) AS total_users FROM users")
    total_users = cur.fetchone()["total_users"]

    cur.execute("SELECT COUNT(*) AS total_owners FROM owners WHERE status='Approved'")
    total_owners = cur.fetchone()["total_owners"]

    cur.execute("SELECT COUNT(*) AS total_halls FROM halls")
    total_halls = cur.fetchone()["total_halls"]

    cur.execute("SELECT COUNT(*) AS total_bookings FROM bookings")
    total_bookings = cur.fetchone()["total_bookings"]

    cur.execute("SELECT COUNT(*) AS paid_bookings FROM bookings WHERE status='Paid'")
    paid_bookings = cur.fetchone()["paid_bookings"]

    cur.execute("SELECT COUNT(*) AS pending_bookings FROM bookings WHERE status='Pending'")
    pending_bookings = cur.fetchone()["pending_bookings"]

    cur.execute("SELECT COUNT(*) AS rejected_bookings FROM bookings WHERE status='Rejected'")
    rejected_bookings = cur.fetchone()["rejected_bookings"]

    cur.execute("""
        SELECT IFNULL(SUM(h.price), 0) AS revenue
        FROM bookings b
        JOIN halls h ON b.hall_id = h.id
        WHERE b.status = 'Paid'
    """)
    revenue = cur.fetchone()["revenue"]

    cur.close()
    conn.close()

except Exception as e:
    print("<h3>Analytics Error</h3>")
    print("<pre>", e, "</pre>")
    exit()

print(f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Admin Analytics</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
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
<h2>Admin Analytics Dashboard</h2>

<div class="row g-3 mt-3">
    <div class="col-md-4"><div class="card p-3 shadow-sm"><h6>Total Users</h6><h3>{total_users}</h3></div></div>
    <div class="col-md-4"><div class="card p-3 shadow-sm"><h6>Approved Owners</h6><h3>{total_owners}</h3></div></div>
    <div class="col-md-4"><div class="card p-3 shadow-sm"><h6>Total Halls</h6><h3>{total_halls}</h3></div></div>
    <div class="col-md-4"><div class="card p-3 shadow-sm"><h6>Total Bookings</h6><h3>{total_bookings}</h3></div></div>
    <div class="col-md-4"><div class="card p-3 shadow-sm"><h6>Paid Bookings</h6><h3>{paid_bookings}</h3></div></div>
    <div class="col-md-4"><div class="card p-3 shadow-sm"><h6>Total Revenue (Demo)</h6><h3>₹ {revenue}</h3></div></div>
</div>

<hr class="my-4">

<div class="row">
    <div class="col-md-6">
        <h5>System Overview</h5>
        <canvas id="overviewChart"></canvas>
    </div>
    <div class="col-md-6">
        <h5>Booking Status Distribution</h5>
        <canvas id="bookingChart"></canvas>
    </div>
</div>

<a href="/cgi-bin/wedding/admin_dashboard.py" class="btn btn-secondary mt-4">Back to Dashboard</a>
</div>

<script>
new Chart(document.getElementById('overviewChart'), {{
    type: 'bar',
    data: {{
        labels: ['Users', 'Owners', 'Halls', 'Bookings'],
        datasets: [{{ data: [{total_users}, {total_owners}, {total_halls}, {total_bookings}] }}]
    }}
}});

new Chart(document.getElementById('bookingChart'), {{
    type: 'pie',
    data: {{
        labels: ['Paid', 'Pending', 'Rejected'],
        datasets: [{{ data: [{paid_bookings}, {pending_bookings}, {rejected_bookings}] }}]
    }}
}});
</script>

</body>
</html>
""")
