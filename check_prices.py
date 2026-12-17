import hashlib
import os
import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SITES = {
    "Orange": "https://www.orange.cd/",
    "Airtel": "https://www.airtel.cd/",
    "Vodacom": "https://www.vodacom.cd/",
    "Africell": "https://www.africell.cd/",
}

MON_EMAIL = "micheilunga68@gmail.com"
MOT_DE_PASSE = os.environ.get("GMAIL_APP_PASSWORD")

def get_hash(url):
    try:
        r = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
        return hashlib.md5(r.text.encode()).hexdigest()
    except Exception as e:
        return f"ERREUR: {e}"

def envoyer_email(sujet, message):
    msg = MIMEMultipart()
    msg["From"] = MON_EMAIL
    msg["To"] = MON_EMAIL
    msg["Subject"] = sujet
    msg.attach(MIMEText(message, "plain"))
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(MON_EMAIL, MOT_DE_PASSE)
        server.send_message(msg)
    print("Email envoyé à", MON_EMAIL)

nouveau = {}
changements = []

for nom, url in SITES.items():
    h = get_hash(url)
    nouveau[nom] = h
    try:
        with open(f"{nom}.txt", "r") as f:
            ancien = f.read()
        if ancien != h:
            changements.append(nom)
    except FileNotFoundError:
        changements.append(f"{nom} (1ere fois)")
    with open(f"{nom}.txt", "w") as f:
        f.write(h)

if changements:
    envoyer_email("ALERTE SAGE RDC - Changement détecté", "Sites qui ont changé :\n" + "\n".join(changements))
else:
    envoyer_email("Test Bot SAGE RDC - Ca marche !", "Bonjour, ton bot SAGE RDC marche bien. Aucun site n'a changé aujourd'hui.\n\nSites surveillés : Orange, Airtel, Vodacom, Africell.")
