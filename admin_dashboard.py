#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgitb
cgitb.enable()
from http import cookies
import os

cookie = cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))

if "admin" not in cookie:
    print("<h3>Access denied. Please login as admin.</h3>")
    print('<a href="/cgi-bin/wedding/admin_login.py">Go to Admin Login</a>')
    exit()

print("""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Admin Dashboard</title>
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
<div class="container mt-4">
    <h3>Admin Controls</h3>
    <div class="list-group">
       <a class="list-group-item list-group-item-action" href="/cgi-bin/wedding/admin_owners.py">
        👨‍💼Manage Owners (Approve / Reject)
       </a>
       <a class="list-group-item list-group-item-action" href="/cgi-bin/wedding/admin_users.py">
        👤View Users
       </a>
        <a class="list-group-item list-group-item-action" href="/cgi-bin/wedding/admin_halls.py">
          🏢View All Halls
       </a>

        <a class="list-group-item list-group-item-action" href="/cgi-bin/wedding/admin_bookings.py">
          📅View All Bookings
        </a>
        <a class="list-group-item list-group-item-action" href="/cgi-bin/wedding/admin_analytics.py">
          📊 Admin Analytics
        </a>
        
    </div>
</div>

</body>

</html>
""")
