#!/usr/bin/python3
import cgi
import cgitb
from datetime import date


def easter(y):
    a = y % 19
    b = y // 100
    c = y % 100
    d = (19 * a + b - b // 4 - ((b - (b + 8) // 25 + 1) // 3) + 15) % 30
    e = (32 + 2 * (b % 4) + 2 * (c // 4) - d - (c % 4)) % 7
    f = d + e - 7 * ((a + 11 * d + 22 * e) // 451) + 114
    month = f // 31
    day = f % 31 + 1
    return date(y, month, day)


def ordinal(n):
    ord_day = '%d<sup>th</sup>'
    if n.day <= 10 or n.day >= 21:
        ord_day = '%d<sup>st</sup>' if n.day % 10 == 1 else ord_day
        ord_day = '%d<sup>nd</sup>' if n.day % 10 == 2 else ord_day
        ord_day = '%d<sup>rd</sup>' if n.day % 10 == 3 else ord_day

    return ord_day % n.day


cgitb.enable()
form = cgi.FieldStorage()
year = form.getvalue('Year')
layout = form.getvalue('Format')
result = easter(int(year))

if layout == "Numerically":
    result = result.strftime("%d/%m/%Y")
elif layout == "Verbosely":
    result = result.strftime(f"{ordinal(result)} %B %Y")
elif layout == "Both":
    result = result.strftime("%d/%m/%Y") + " or " + result.strftime(f"{ordinal(result)} %B %Y")

print("Content-Type: text/html; charset=utf-8")
print("")
print("<!DOCTYPE html>")
print("<html>")
print("<head>")
print("<link rel=stylesheet href=../CourseworkPart2/css/style.css>")
print("<title>Results</title>")
print("</head>")
print("<body>")
print("<header><h1>Easter Date Calculator</h1></header>")
print("<div class=result>")
print("<h3>Result</h3>")
print("<p>The date of Easter in the year you entered is: %s " % result)
print("<p>")
print("<a href=../CourseworkPart2/html/easter.html>Go back</a>")
print("</div>")
print("<footer><p>By Sam Maslen</p></footer>")
print("</body>")
print("</html>")
