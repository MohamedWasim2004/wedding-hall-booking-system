#!/usr/local/bin/python3
print("Content-Type: text/html\n")

from http import cookies

cookie = cookies.SimpleCookie()
cookie["admin"] = ""
cookie["admin"]["expires"] = "Thu, 01 Jan 1970 00:00:00 GMT"
cookie["admin"]["path"] = "/"

print(cookie.output())
print("""
<script>
  window.location.href = "/cgi-bin/wedding/admin_login.py";
</script>
""")
