#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import cgi
import cgitb
cgitb.enable()

from config import get_connection

form = cgi.FieldStorage()
msg = ""

if form.getvalue("name"):
    name = form.getvalue("name")
    email = form.getvalue("email")
    password = form.getvalue("password")

    try:
        conn = get_connection()
        cur = conn.cursor()

        # Insert owner with Pending status
        cur.execute("""
            INSERT INTO owners (name, email, password, status)
            VALUES (%s, %s, %s, 'Pending')
        """, (name, email, password))

        conn.commit()
        cur.close()
        conn.close()

        msg = "<div class='alert alert-success'>Registration successful! Your account is pending admin approval.</div>"

    except Exception as e:
        msg = f"<div class='alert alert-danger'>Error: {e}</div>"

print(f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Owner Registration</title>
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
<div class="container mt-5 col-md-5">
    <h3>Register as Hall Owner</h3>
    {msg}
    <form method="post">
        <input type="text" name="name" class="form-control mb-2" placeholder="Full Name" required>
        <input type="email" name="email" class="form-control mb-2" placeholder="Email" required>
        <input type="password" name="password" class="form-control mb-3" placeholder="Password" required>
        <button class="btn btn-primary w-100">Register</button>
    </form>

    <p class="mt-3">
        Already an owner? <a href="/cgi-bin/wedding/owner_login.py">Login here</a>
    </p>
</div>

</body>
</html>
""")
