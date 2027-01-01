"""Régénère data.js (lu par le site) depuis coins.json et catalogue.json, après contrôle.

À lancer depuis la racine du dépôt après chaque modification : python3 generer.py
"""
import json
import sys
from pathlib import Path

racine = Path(__file__).parent
coins = json.loads((racine / "coins.json").read_text(encoding="utf-8"))
catalogue = json.loads((racine / "catalogue.json").read_text(encoding="utf-8"))

ids = {c["id"] for c in catalogue}
erreurs = []
for c in coins:
    if c["cat"] not in ids:
        erreurs.append(f"{c['f']} : « {c['cat']} » absent du catalogue")
    if not (racine / "img" / f"{c['f']}.webp").exists():
        erreurs.append(f"{c['f']} : photo manquante dans img/")
    if c.get("etat") not in (None, 1, 2, 3, 4, 5):
        erreurs.append(f"{c['f']} : état « {c['etat']} » invalide (1 à 5)")
if erreurs:
    sys.exit("data.js non modifié :\n" + "\n".join(erreurs))

(racine / "data.js").write_text(
    f"window.COINS={json.dumps(coins, ensure_ascii=False)};\n"
    f"window.CATALOG={json.dumps(catalogue, ensure_ascii=False)};\n",
    encoding="utf-8",
)
print(f"data.js à jour : {len(coins)} pièces, {len(catalogue)} au catalogue")
