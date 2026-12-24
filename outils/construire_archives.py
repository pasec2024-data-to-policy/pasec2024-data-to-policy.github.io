"""Construit les archives de scripts/ : projet R des TP, projet R du manuel, manuel hors ligne, modèle de note, capsules.

    python outils/construire_archives.py            # toutes
    python outils/construire_archives.py projet_manuel modele_note

Les dépôts sont attendus à côté de site-ressources. Aucune archive ne contient de micro-donnée ni de corrigé des TP :
les bases .rds jointes au projet des TP sont vérifiées (jeu simulé, pays « Pays A »).
"""
import gzip
import subprocess
import sys
import zipfile
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
RACINE = SITE.parent
SCRIPTS = SITE / "scripts"
DATE = (2026, 12, 24, 8, 0, 0)         # date fixe : une archive ne change que si son contenu change

LISEZMOI_MANUEL = """Projet R du manuel « Apprendre R pour analyser les données PASEC »
Atelier régional PASEC2024

1. Extraire ce dossier hors de OneDrive, Google Drive ou Dropbox.
2. Ouvrir formation-r.Rproj dans RStudio (packages du chapitre 1 installés).
3. Ouvrir un script du dossier scripts/ et l'exécuter ligne par ligne : la première ligne charge les fonctions de
   l'atelier et crée le jeu simulé dans data/simule/.

Le jeu simulé reproduit la structure et les noms de variables du fichier PASEC2024 ; ses chiffres ne sont pas des
résultats PASEC2024. Le manuel en ligne, lui, affiche des résultats agrégés calculés sur les vraies données : il est
donc normal que vos chiffres diffèrent.

Manuel : https://pasec2024-data-to-policy.github.io/manuel-r/
"""


def suivis(depot):
    r = subprocess.run(["git", "-C", str(RACINE / depot), "ls-files", "-z", "-c", "-o", "--exclude-standard"],
                       capture_output=True, check=True)
    return sorted({f for f in r.stdout.decode("utf-8").split("\0") if f and (RACINE / depot / f).exists()})


def verifier_simule(p):
    b = p.read_bytes()
    b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b
    if b"Pays A" not in b or b"SENEGAL" in b:
        sys.exit(f"ARRÊT : {p} n'est pas le jeu simulé.")


def ecrire(nom, contenu):
    """contenu : liste de (chemin dans l'archive, Path ou texte)."""
    dest = SCRIPTS / nom
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for arc, src in contenu:
            info = zipfile.ZipInfo(arc, DATE); info.compress_type = zipfile.ZIP_DEFLATED; info.external_attr = 0o644 << 16
            z.writestr(info, src.encode("utf-8") if isinstance(src, str) else src.read_bytes())
    print(f"{nom} : {len(contenu)} fichiers, {dest.stat().st_size / 1e6:.2f} Mo")


def projet_tp():
    d = RACINE / "tp-r"
    garder = []
    for f in suivis("tp-r"):
        p = f.split("/")
        ok = (f in (".Renviron.example", "README.md", "tp-r.Rproj", "installation/verif_installation.R", "data/README.md",
                    "tp/06_rapports/corrige/rapport_quarto.qmd", "tp/06_rapports/corrige/rapport_rmarkdown.Rmd")
              or p[0] == "R"
              or (p[0] == "ecampus" and p[1] == "exercices")
              or (p[0] == "activites" and len(p) > 2 and (p[2] == "participant" or p[-1] == "README.md"))
              or (p[0] == "tp" and len(p) > 2 and (p[2] in ("essentiel", "avance") or p[2] == "README.md")))
        if ok:
            garder.append((f"TP_R_PASEC2024/{f}", d / f))
    for r in ("base_analytique.rds", "base_analytique_ses.rds"):
        verifier_simule(d / "data" / r)
        garder.append((f"TP_R_PASEC2024/data/{r}", d / "data" / r))
    ecrire("TP_R_PASEC2024_participants.zip", garder)


def projet_manuel():
    d = RACINE / "formation-r"
    c = [("formation-r/LISEZMOI.txt", LISEZMOI_MANUEL), ("formation-r/formation-r.Rproj", d / "formation-r.Rproj"),
         ("formation-r/sorties/LISEZMOI.txt", "Tableaux, graphiques et documents produits par les scripts.\n")]
    c += [(f"formation-r/_commun/{f}", d / "_commun" / f) for f in ("setup.R", "base.R", "base16.R")]
    c += [(f"formation-r/{f}", d / f) for f in suivis("formation-r") if f.startswith(("R/", "scripts/"))]
    ecrire("Scripts_manuel_R.zip", c)


def manuel_html():
    d = RACINE / "manuel-r"
    c = [(f"Manuel_HTML/{f}", d / f) for f in suivis("manuel-r") if not f.startswith(".") and f != "README.md"]
    ecrire("Manuel_R_PASEC2024_HTML.zip", c)


def modele_note():
    d = RACINE / "projet-groupe-template"
    ecrire("Modele_note_politique_PASEC2024.zip",
           [(f"Modele_note_politique/{f}", d / f) for f in suivis("projet-groupe-template")])


def capsules():
    d = RACINE / "supports/_output/faible-debit"
    ecrire("Capsules_faible_debit.zip",
           [(f"Capsules_faible_debit/{p.name}", p) for p in sorted(d.iterdir()) if p.suffix in (".pdf", ".docx")
            and not p.name.startswith("~$")])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    toutes = {"projet_tp": projet_tp, "projet_manuel": projet_manuel, "manuel_html": manuel_html,
              "modele_note": modele_note, "capsules": capsules}
    for n in sys.argv[1:] or toutes:
        toutes[n]()
