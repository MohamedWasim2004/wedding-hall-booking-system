#!/usr/local/bin/python3
import cgitb
cgitb.enable()

import cgi
from config import get_connection

form = cgi.FieldStorage()
msg = ""

if "email" in form:
    email = form.getvalue("email")
    password = form.getvalue("password")

    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM users WHERE email=%s AND password=%s", (email, password))
    user = cur.fetchone()
    con.close()

    if user:
        print("Set-Cookie: user_id=%s; Path=/" % user['id'])
        print("Content-Type: text/html\n")
        print("<script>window.location='halls.py';</script>")
        exit()
    else:
        msg = "<div class='alert alert-danger'>Invalid login details</div>"

print("Content-Type: text/html\n")

print(f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>User Login</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<div class="container mt-5 col-md-5">
  <h3>User Login</h3>
  {msg}
  <form method="post">
    <input class="form-control mb-2" type="email" name="email" placeholder="Email" required>
    <input class="form-control mb-2" type="password" name="password" placeholder="Password" required>
    <button class="btn btn-success w-100">Login</button>
  </form>
  <p class="mt-3">New user? <a href="user_register.py">Register here</a></p>
</div>
</body>
</html>
""")
