#!/usr/local/bin/python3
import cgitb
cgitb.enable()

import cgi
from config import get_connection

form = cgi.FieldStorage()

message = ""

if "name" in form:
    name = form.getvalue("name")
    loc = form.getvalue("location")
    desc = form.getvalue("description")
    price = form.getvalue("price")
    cap = form.getvalue("capacity")
    img = form.getvalue("image")

    try:
        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            INSERT INTO halls (owner_id, hall_name, location, description, price, capacity, image)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (1, name, loc, desc, price, cap, img))

        con.commit()
        con.close()

        message = "<div class='alert alert-success'>Hall added successfully!</div>"
    except Exception as e:
        message = f"<div class='alert alert-danger'>DB Error: {e}</div>"

print("Content-Type: text/html\n")

print(f"""
<!DOCTYPE html>
<html>
<head>
  <title>Add Hall</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-dark bg-primary mb-4">
  <div class="container">
    <a class="navbar-brand" href="/cgi-bin/wedding/owner_dashboard.py">Owner Panel</a>
    <div class="ms-auto">
      <a href="/cgi-bin/wedding/owner_dashboard.py" class="btn btn-outline-light btn-sm me-2">Dashboard</a>
      <a href="/cgi-bin/wedding/halls.py" class="btn btn-outline-light btn-sm me-2">Halls</a>
      <a href="/cgi-bin/wedding/owner_logout.py" class="btn btn-danger btn-sm">Logout</a>
    </div>
  </div>
</nav>
<div class="container mt-5 col-md-6">
  <h3>Add New Hall</h3>
  {message}
  <form method="post">
    <input class="form-control mb-2" name="name" placeholder="Hall Name" required>
    <input class="form-control mb-2" name="location" placeholder="Location" required>
    <textarea class="form-control mb-2" name="description" placeholder="Description"></textarea>
    <input class="form-control mb-2" name="price" placeholder="Price">
    <input class="form-control mb-2" name="capacity" placeholder="Capacity">
    <input class="form-control mb-2" name="image" placeholder="Image URL">
    <button class="btn btn-primary">Save Hall</button>
  </form>
</div>
</body>
</html>
""")
