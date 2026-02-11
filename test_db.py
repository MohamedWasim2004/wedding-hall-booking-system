#!/usr/local/bin/python3
import cgitb
cgitb.enable()

print("Content-Type: text/html\n")

from config import get_connection

try:
    con = get_connection()
    print("<h3>DB connection OK</h3>")
    con.close()
except Exception as e:
    print("<pre>", e, "</pre>")
