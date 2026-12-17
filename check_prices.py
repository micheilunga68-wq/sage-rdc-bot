import datetime

today = datetime.datetime.now().strftime("%d/%m/%Y à %H:%M")

prix_orange = "1 $ pona 1 Go / 24h"
prix_airtel = "100 U (~1 $) pona 1 Go / 24h"
prix_vodacom = "1 $ pona 1 Go"
prix_africell = "20 Go / 30j, environ 10 $"

html = f"""<!DOCTYPE html>
<html lang="fr">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SAGE Gestion - RDC</title>
<style>body{{font-family:Arial;background:#f2f2f2;padding:20px;text-align:center}}
.box{{background:white;padding:20px;border-radius:15px;max-width:500px;margin:auto}}
h1{{color:#0a7a42}}.card{{background:#e8f5e9;padding:15px;margin:10px 0;border-radius:10px}}
button{{background:#0a7a42;color:white;border:none;padding:12px 20px;border-radius:10px}}</style>
</head>
<body><div class="box">
<h1>🌍 SAGE GESTION - RDC</h1>
<p>Mbote ! Ba prix ya internet na Kinshasa<br>Mis à jour : {today}</p>
<div class="card"><b>Orange - 1 Go</b><br>{prix_orange}<br>Code : *144#</div>
<div class="card"><b>Airtel - 1 Go</b><br>{prix_airtel}<br>Code : *501#</div>
<div class="card"><b>Vodacom - 1 Go</b><br>{prix_vodacom}<br>Code : *1141*1#</div>
<div class="card"><b>Africell</b><br>{prix_africell}<br>Code : *1020#</div>
<p>Bot ezosala musala chaque jour à 6h - Kinshasa<br>Yo osala eloko te, bot nde asali nionso !</p>
</div></body></html>"""

with open("Sage-gestion-77.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Page mise à jour le " + today)
