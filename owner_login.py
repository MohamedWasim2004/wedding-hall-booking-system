#!/usr/local/bin/python3
import cgi
import pymysql
from config import get_connection

form = cgi.FieldStorage()
error = ""

if "email" in form and "password" in form:
    email = form.getvalue("email")
    password = form.getvalue("password")

    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM owners WHERE email=%s AND password=%s AND status='Approved'", (email, password))
    owner = cur.fetchone()

    if owner:
        print("Set-Cookie: owner_id={}; path=/".format(owner["id"]))
        print("Content-Type: text/html\n")
        print("<script>window.location.href='/cgi-bin/wedding/owner_dashboard.py'</script>")
        exit()
    else:
        error = "Invalid owner credentials"

print("Content-Type: text/html\n")
print(f"""
<!DOCTYPE html>
<html>
<head>
    <title>Owner Login</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
<nav class="navbar navbar-expand-lg navbar-dark bg-primary mb-4">
  <div class="container">
    <a class="navbar-brand" href="/cgi-bin/wedding/owner_dashboard.py">Owner Panel</a>
    <div class="ms-auto">
      <a href="index.py" class="btn btn-outline-light btn-sm me-2">Home</a>
    </div>
  </div>
</nav>
<div class="container mt-5 col-md-4">
    <h3>Owner Login</h3>
    <form method="post">
        <input class="form-control mb-2" name="email" placeholder="Email" required>
        <input type="password" class="form-control mb-2" name="password" placeholder="Password" required>
        <button class="btn btn-dark">Login</button>
    </form>
    <p class="text-danger mt-2">{error}</p>
    <p class="mt-3 text-center">
    New hall owner? 
    <a href="/cgi-bin/wedding/owner_register.py">Register here</a>
    </p>
</div>
</body>
</html>
""")
