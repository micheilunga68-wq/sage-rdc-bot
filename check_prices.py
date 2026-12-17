import requests
import smtplib
import json
import os
from email.mime.text import MIMEText

# TON EMAIL
MON_EMAIL = "micheilunga68@gmail.com"
# MOT DE PASSE D'APPLICATION GMAIL - tu vas le créer, ne mets jamais ton vrai mot de passe ici
MOT_DE_PASSE_APP = os.environ.get("GMAIL_APP_PASSWORD")

# PRIX D'AUJOURD'HUI - si ça change, le bot t'envoie un email
PRIX_ACTUELS = {
    "Orange 1Go": "100 U",
    "Orange 5Go": "300-500 U",
    "Airtel 1Go": "100 U",
    "Airtel 3Go": "500 U",
    "Vodacom 1Go": "100 U",
    "Vodacom 10Go": "1000 U",
    "Africell 1Go": "100 U",
    "Africell 5Go": "500 U",
}

# SITES A SURVEILLER LE MATIN
SITES = [
    "https://www.orange.cd",
    "https://www.airtel.cd",
    "https://www.vodacom.cd",
    "https://www.africell.cd",
]

def envoyer_email(sujet, message):
    msg = MIMEText(message)
    msg['Subject'] = sujet
    msg['From'] = MON_EMAIL
    msg['To'] = MON_EMAIL
    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(MON_EMAIL, MOT_DE_PASSE_APP)
        server.sendmail(MON_EMAIL, MON_EMAIL, msg.as_string())
        server.quit()
        print("Email envoyé !")
    except Exception as e:
        print("Erreur email:", e)

def verifier():
    changements = []
    for site in SITES:
        try:
            r = requests.get(site, timeout=15)
            # On sauvegarde la page pour comparer demain
            nom_fichier = site.replace("https://www.", "").replace(".cd", "") + ".txt"
            nouveau_texte = r.text[:5000]
            try:
                with open(nom_fichier, "r", encoding="utf-8") as f:
                    ancien = f.read()
                if ancien != nouveau_texte:
                    changements.append(f"⚠️ Le site {site} a changé ! Vérifie les prix avec *101# *425# *111# *123#")
            except FileNotFoundError:
                pass
            with open(nom_fichier, "w", encoding="utf-8") as f:
                f.write(nouveau_texte)
        except Exception as e:
            print(f"Impossible de joindre {site}: {e}")

    if changements:
        message = "Bonjour Miché,\n\nLe bot SAGE RDC s'est réveillé ce matin et a vu un changement :\n\n" + "\n".join(changements) + "\n\nVa vérifier les prix sur ton téléphone et mets à jour ton site sage-rdc.netlify.app\n\n- Ton Bot SAGE RDC"
        envoyer_email("🚨 SAGE RDC - Un prix a peut-être changé !", message)
    else:
        print("Aucun changement ce matin.")

if __name__ == "__main__":
    verifier()
