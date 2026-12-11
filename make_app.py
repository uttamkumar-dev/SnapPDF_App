html = """<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SnapPDF & KB Lite</title>
<style>
body{font-family:sans-serif;background:#f4f6f9;margin:0;padding:15px;color:#222}
.card{background:#fff;padding:18px;border-radius:12px;box-shadow:0 2px 8px rgba(0,0,0,0.1);margin-bottom:15px}
h2{margin-top:0;color:#1a73e8;font-size:20px}
input,select,button{width:100%;padding:12px;margin-top:10px;border-radius:8px;border:1px solid #ccc;font-size:15px;box-sizing:border-box}
button{background:#1a73e8;color:#fff;border:none;font-weight:bold;cursor:pointer}
button:active{background:#1557b0}
#status{margin-top:10px;font-weight:bold;color:#0d652d;font-size:14px}
</style>
</head>
<body>
"""
with open("www/index.html", "w") as f:
    f.write(html)
print("Part 1 Ready!")
