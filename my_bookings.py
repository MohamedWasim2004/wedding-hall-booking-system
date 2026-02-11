#!/usr/local/bin/python3
print("Content-Type: text/html\n")

import pymysql
import cgi
from http import cookies
from config import get_connection

# Get user id from cookie
cookie = cookies.SimpleCookie()
cookie.load(cgi.os.environ.get("HTTP_COOKIE", ""))

user_id = cookie.get("user_id")
if not user_id:
    print("<h2>Please login to view your bookings.</h2>")
    exit()

user_id = user_id.value

con = get_connection()
cur = con.cursor()

query = """
SELECT b.id, h.hall_name, b.event_date, b.status
FROM bookings b
JOIN halls h ON b.hall_id = h.id
WHERE b.user_id = %s
ORDER BY b.event_date DESC
"""
cur.execute(query, (user_id,))
bookings = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
    <title>My Bookings</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<div class="container mt-5">
    <h2>My Bookings</h2>
    <table class="table table-bordered mt-3">
        <thead class="table-dark">
            <tr>
                <th>Hall</th>
                <th>Date</th>
                <th>Status</th>
            </tr>
        </thead>
        <tbody>
""")

if bookings:
    for b in bookings:
        print(f"""
        <tr>
            <td>{b['hall_name']}</td>
            <td>{b['event_date']}</td>
            <td>{b['status']}</td>
        </tr>
        """)
else:
    print("""
        <tr>
            <td colspan="3" class="text-center">No bookings found</td>
        </tr>
    """)

print("""
        </tbody>
    </table>
    <a href="/cgi-bin/wedding/halls.py" class="btn btn-primary">Back to Halls</a>
</div>
</body>
</html>
""")

cur.close()
con.close()
