#!/usr/local/bin/python3
print("Content-Type: text/html\n")

print("""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Wedding Hall Booking</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>

<nav class="navbar navbar-expand-lg navbar-dark bg-dark mb-4">
  <div class="container">
    <a class="navbar-brand" href="/cgi-bin/wedding/index.py">Blissful Venues</a>
    <div class="ms-auto">
      <a href="/cgi-bin/wedding/halls.py" class="btn btn-outline-light btn-sm me-2">Browse Halls</a>
      <a href="user_login.py" class="btn btn-warning ms-2">User Login</a>      
      <a href="owner_login.py" class="btn btn-warning ms-2">Owner Login</a> 
      <a href="admin_login.py" class="btn btn-warning ms-2">Admin Login</a>   
  
    </div>
  </div>
</nav>


<div class="container text-center mt-5">
  <h1>Find Your Perfect Wedding Hall 💍</h1>
  <p class="lead">Search and book wedding halls easily</p>
  <a href="halls.py" class="btn btn-primary btn-lg">Browse Halls</a>
</div>

</body>
</html>
""")
