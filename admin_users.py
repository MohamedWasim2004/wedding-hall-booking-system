#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgitb
cgitb.enable()

from http import cookies
import os
from config import get_connection

# Admin auth check
cookie = cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
if "admin" not in cookie:
    print("<h3>Access denied. Please login as admin.</h3>")
    print('<a href="/cgi-bin/wedding/admin_login.py">Go to Admin Login</a>')
    exit()

conn = get_connection()
cur = conn.cursor()

cur.execute("SELECT id, name, email FROM users")
users = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>View Users</title>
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
<h2>All Users</h2>

<table class="table table-bordered table-striped">
<tr>
    <th>ID</th>
    <th>Name</th>
    <th>Email</th>
</tr>
""")

for u in users:
    print(f"""
    <tr>
        <td>{u['id']}</td>
        <td>{u['name']}</td>
        <td>{u['email']}</td>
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
