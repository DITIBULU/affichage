"""Récupère le « Hadis-i Şerif » du jour publié par Diyanet (diyanet.gov.tr) dans hadis-du-jour.js.

Texte turc uniquement : Diyanet ne publie ni l'arabe, ni le français. Ne pas traduire automatiquement.
Lancé plusieurs fois par jour par .github/workflows/hadis-du-jour.yml ; ne garde que les derniers jours.
"""
import datetime
import json
import re
import urllib.request

URL = "https://www.diyanet.gov.tr/proxy/home/daily-content?lang=tr-TR"
FICHIER = "hadis-du-jour.js"
GARDER = 4


def lire():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (affichage DITIB Montargis)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def date_de(numero):
    """Diyanet donne le numéro du jour dans l'année, à l'heure turque (UTC+3)."""
    turquie = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date()
    for ecart in (0, -1, 1):
        d = turquie + datetime.timedelta(days=ecart)
        if d.timetuple().tm_yday == numero:
            return d.isoformat()
    raise ValueError(f"jour {numero} incohérent avec le {turquie}")


def propre(t):
    return re.sub(r"\s+", " ", t or "").strip()


def main():
    donnees = lire()
    hadis = next(i for i in donnees["items"] if i["contentTypeCode"] == "hadis")
    texte, source = propre(hadis["title"]), propre(hadis["source"]).strip("()")
    if len(texte) < 10 or not source:
        raise ValueError("hadis vide ou sans source")
    jours = {}
    try:
        with open(FICHIER, encoding="utf-8") as f:
            jours = json.loads(re.search(r"=\s*(\{.*\});", f.read(), re.S).group(1))
    except (FileNotFoundError, AttributeError, ValueError):
        pass
    date = date_de(donnees["dayOfYear"])
    jours[date] = {"tr": texte, "source": source}
    jours = {d: jours[d] for d in sorted(jours)[-GARDER:]}
    contenu = json.dumps(jours, ensure_ascii=False, indent=2).replace("</", "<\\/")
    with open(FICHIER, "w", encoding="utf-8", newline="\n") as f:
        f.write("/* Hadis du jour — source : diyanet.gov.tr. Fichier mis à jour automatiquement (outils/hadis_du_jour.py). */\n"
                "window.HADIS_DU_JOUR = " + contenu + ";\n")
    print(f"Hadis du {date} enregistré ({source}).")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # l'écran garde le dernier hadis connu ; prochain essai dans quelques heures
        print(f"::warning::Hadis du jour non récupéré : {e}")
