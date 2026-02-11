#!/usr/local/bin/python3

import cgi
import cgitb
cgitb.enable()
from http import cookies

form = cgi.FieldStorage()
email = form.getvalue("email")
password = form.getvalue("password")

ADMIN_EMAIL = "admin@wedding.com"
ADMIN_PASSWORD = "admin123"

# If login submitted
if email and password:
    if email == ADMIN_EMAIL and password == ADMIN_PASSWORD:
        cookie = cookies.SimpleCookie()
        cookie["admin"] = "true"
        cookie["admin"]["path"] = "/"

        # 🔥 IMPORTANT: Print cookie BEFORE Content-Type
        print(cookie.output())
        print("Content-Type: text/html\n")

        print("""
        <script>
            window.location.href = "/cgi-bin/wedding/admin_dashboard.py";
        </script>
        """)
        exit()
    else:
        error = "Invalid admin credentials"
else:
    error = ""

# Normal page load
print("Content-Type: text/html\n")
print(f"""
<!DOCTYPE html>
<html>
<head>
    <title>Admin Login</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
<nav class="navbar navbar-expand-lg navbar-dark bg-dark mb-4">
  <div class="container">
    <a class="navbar-brand" href="/cgi-bin/wedding/admin_dashboard.py">Admin Panel</a>
    <div class="ms-auto">
      <a href="/cgi-bin/wedding/index.py" class="btn btn-outline-light btn-sm me-2">Home</a>
      <a href="/cgi-bin/wedding/admin_logout.py" class="btn btn-danger btn-sm">Logout</a>
    </div>
  </div>
</nav>
<div class="container mt-5">
    <div class="row justify-content-center">
        <div class="col-md-4">
            <div class="card shadow">
                <div class="card-body">
                    <h4 class="text-center mb-3">Admin Login</h4>
                    <form method="post">
                        <div class="mb-3">
                            <label>Email</label>
                            <input type="email" name="email" class="form-control" required>
                        </div>
                        <div class="mb-3">
                            <label>Password</label>
                            <input type="password" name="password" class="form-control" required>
                        </div>
                        <button class="btn btn-dark w-100">Login</button>
                        <p class="text-danger mt-2">{error}</p>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
</body>
</html>
""")
