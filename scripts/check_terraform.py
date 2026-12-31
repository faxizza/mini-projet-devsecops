import json
import sys

with open(sys.argv[1]) as fichier:
    plan = json.load(fichier)

conteneurs = [
    r["values"]
    for r in plan["planned_values"]["root_module"]["resources"]
    if r["type"] == "docker_container"
]

erreurs = []

if not conteneurs:
    erreurs.append("Aucun conteneur dans le plan")

for c in conteneurs:
    if c.get("privileged"):
        erreurs.append("Mode privilegie")

    if c.get("user") in (None, "", "0", "root"):
        erreurs.append("Utilisateur root")

    if not c.get("read_only"):
        erreurs.append("Systeme de fichiers non protege")

    if not any(
        "ALL" in (cap.get("drop") or [])
        for cap in c.get("capabilities") or []
    ):
        erreurs.append("Capacites non retirees")

    if "no-new-privileges:true" not in (c.get("security_opts") or []):
        erreurs.append("Nouveaux privileges autorises")

    ports = c.get("ports") or []

    if not ports:
        erreurs.append("Aucun port configure")
    elif any(p.get("ip") != "127.0.0.1" for p in ports):
        erreurs.append("Port expose hors 127.0.0.1")

print("\n".join(erreurs) if erreurs else "Controles complementaires : OK")

sys.exit(1 if erreurs else 0)
