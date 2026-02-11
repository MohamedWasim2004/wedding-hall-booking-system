#!/usr/local/bin/python3
import cgitb
cgitb.enable()

print("Content-Type: text/html\n")

import cgi
from config import get_connection

form = cgi.FieldStorage()
location = form.getvalue("location")
min_price = form.getvalue("min_price")
max_price = form.getvalue("max_price")

try:
    con = get_connection()
    cur = con.cursor()

    # 🔎 Build dynamic query for filters
    query = "SELECT * FROM halls WHERE 1=1"
    params = []

    if location:
        query += " AND location LIKE %s"
        params.append(f"%{location}%")

    if min_price:
        query += " AND price >= %s"
        params.append(min_price)

    if max_price:
        query += " AND price <= %s"
        params.append(max_price)

    cur.execute(query, params)
    halls = cur.fetchall()
    con.close()

except Exception as e:
    print("<h3>DB Error:</h3>")
    print("<pre>", e, "</pre>")
    halls = []

print("""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Wedding Halls</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
  <style>
    .hall-card img { height: 200px; object-fit: cover; }
  </style>
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-dark bg-dark mb-4">
  <div class="container">
    <a class="navbar-brand" href="/cgi-bin/wedding/index.py">Blissful Venues</a>
    <div class="ms-auto">
      <a href="/cgi-bin/wedding/my_bookings.py" class="btn btn-outline-light btn-sm me-2">My Bookings</a>  
      <a href="user_login.py" class="btn btn-danger btn-sm">Logout</a>    
    </div>
  </div>
</nav>

<div class="container mt-4">
  <h2 class="mb-4">Available Wedding Halls</h2>

  <!-- 🔍 Filter Form -->
  <form method="get" class="row g-2 mb-4">
    <div class="col-md-4">
      <input type="text" name="location" class="form-control" placeholder="Location"
             value="{location or ''}">
    </div>
    <div class="col-md-3">
      <input type="number" name="min_price" class="form-control" placeholder="Min Price"
             value="{min_price or ''}">
    </div>
    <div class="col-md-3">
      <input type="number" name="max_price" class="form-control" placeholder="Max Price"
             value="{max_price or ''}">
    </div>
    <div class="col-md-2">
      <button class="btn btn-primary w-100">Filter</button>
    </div>
  </form>

  <div class="row">
""")

for h in halls:
    img = h.get('image') or "https://picsum.photos/600/400"
    print(f"""
    <div class="col-md-4 mb-4">
      <div class="card hall-card shadow-sm">
        <img src="{img}" class="card-img-top" alt="Hall image">
        <div class="card-body">
          <h5 class="card-title">{h['hall_name']}</h5>
          <p class="card-text">{h['location']}</p>
          <p>Capacity: {h['capacity']}</p>
          <p><strong>₹ {h['price']}</strong></p>
          <a href="hall_details.py?id={h['id']}" class="btn btn-primary w-100">View Details</a>
        </div>
      </div>
    </div>
    """)

print("""
  </div>
</div>
</body>
</html>
""")
