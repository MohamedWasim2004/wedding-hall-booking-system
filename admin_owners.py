#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgitb
cgitb.enable()

from http import cookies
import os
import cgi
from config import get_connection

# 🔐 Admin authentication check
cookie = cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
if "admin" not in cookie:
    print("<h3>Access denied. Please login as admin.</h3>")
    print('<a href="/cgi-bin/wedding/admin_login.py">Go to Admin Login</a>')
    exit()

form = cgi.FieldStorage()
action = form.getvalue("action")
owner_id = form.getvalue("owner_id")

conn = get_connection()
cur = conn.cursor()

# ✅ Handle approve / reject actions
if action and owner_id:
    if action == "approve":
        cur.execute("UPDATE owners SET status='Approved' WHERE id=%s", (owner_id,))
    elif action == "reject":
        cur.execute("UPDATE owners SET status='Rejected' WHERE id=%s", (owner_id,))
    conn.commit()

# 📥 Fetch all owners
cur.execute("SELECT id, name, email, status FROM owners ORDER BY id DESC")
owners = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Manage Owners</title>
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

<h2>Manage Owners</h2>

<table class="table table-bordered table-striped">
<tr>
    <th>ID</th>
    <th>Name</th>
    <th>Email</th>
    <th>Status</th>
    <th>Action</th>
</tr>
""")

for o in owners:
    status = o.get("status", "Pending")

    badge_class = "secondary"
    if status == "Approved":
        badge_class = "success"
    elif status == "Rejected":
        badge_class = "danger"
    elif status == "Pending":
        badge_class = "warning"

    print(f"""
    <tr>
        <td>{o['id']}</td>
        <td>{o['name']}</td>
        <td>{o['email']}</td>
        <td><span class="badge bg-{badge_class}">{status}</span></td>
        <td>
            <form method="post" style="display:inline;">
                <input type="hidden" name="owner_id" value="{o['id']}">
                <button name="action" value="approve" class="btn btn-success btn-sm">Approve</button>
            </form>
            <form method="post" style="display:inline;">
                <input type="hidden" name="owner_id" value="{o['id']}">
                <button name="action" value="reject" class="btn btn-danger btn-sm">Reject</button>
            </form>
        </td>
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
