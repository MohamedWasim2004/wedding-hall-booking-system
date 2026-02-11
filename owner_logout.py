#!/usr/local/bin/python3
print("Content-Type: text/html\n")

from http import cookies

cookie = cookies.SimpleCookie()
cookie["owner_id"] = ""
cookie["owner_id"]["expires"] = "Thu, 01 Jan 1970 00:00:00 GMT"
cookie["owner_id"]["path"] = "/"

print(cookie.output())
print("""
<script>
  window.location.href = "/cgi-bin/wedding/owner_login.py";
</script>
""")
