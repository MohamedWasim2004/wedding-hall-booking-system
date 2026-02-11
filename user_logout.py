#!/usr/local/bin/python3
print("Content-Type: text/html\n")

from http import cookies

cookie = cookies.SimpleCookie()
cookie["user_id"] = ""
cookie["user_id"]["expires"] = "Thu, 01 Jan 1970 00:00:00 GMT"
cookie["user_id"]["path"] = "/"

print(cookie.output())
print("""
<script>
  window.location.href = "/cgi-bin/wedding/login.py";
</script>
""")
