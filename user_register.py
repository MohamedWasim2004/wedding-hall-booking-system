#!/usr/local/bin/python3
import cgitb
cgitb.enable()

import cgi
from config import get_connection

form = cgi.FieldStorage()
msg = ""

if "email" in form:
    name = form.getvalue("name")
    email = form.getvalue("email")
    password = form.getvalue("password")

    try:
        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                    (name, email, password))
        con.commit()
        con.close()
        msg = "<div class='alert alert-success'>Registration successful. <a href='user_login.py'>Login</a></div>"
    except Exception as e:
        msg = f"<div class='alert alert-danger'>Error: {e}</div>"

print("Content-Type: text/html\n")

print(f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>User Register</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<div class="container mt-5 col-md-5">
  <h3>Create Account</h3>
  {msg}
  <form method="post">
    <input class="form-control mb-2" name="name" placeholder="Full Name" required>
    <input class="form-control mb-2" type="email" name="email" placeholder="Email" required>
    <input class="form-control mb-2" type="password" name="password" placeholder="Password" required>
    <button class="btn btn-primary w-100">Register</button>
  </form>
  <p class="mt-3">Already have an account? <a href="user_login.py">Login</a></p>
</div>
</body>
</html>
""")
