"""Régénère les documents Word de l'atelier, les exporte en PDF et les range dans docs/ du site.

    python outils/regenerer_documents.py            # tout : Word, PDF, copie dans docs/
    python outils/regenerer_documents.py --sans-word  # seulement les PDF et la copie
    python outils/regenerer_documents.py --seulement Fiche_A   # documents dont le nom commence ainsi

Les dépôts (tp-r, e-campus, evaluation, programme, projet-groupe-template) sont attendus à côté de site-ressources.
Les PDF sont produits par Microsoft Word (Windows) : langue, titre, signets des titres et balises d'accessibilité.
Le cahier de TP n'est pas recalculé ici : voir tp-r/fiches/resultats_cahier_tp.R (vraies données, dans une copie).
"""
import filecmp
import shutil
import subprocess
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
RACINE = SITE.parent
DOCS = SITE / "docs"

GENERATEURS = [
    "tp-r/fiches/generer_fiches.py", "tp-r/fiches/generer_fiches_synthese.py", "tp-r/fiches/generer_aide_memoire.py",
    "tp-r/fiches/generer_exercices_a12_a21.py", "tp-r/fiches/generer_items_cours1.py",
    "tp-r/fiches/generer_lecture_critique.py", "tp-r/fiches/generer_outils_animation.py",
    "tp-r/fiches/generer_references.py", "tp-r/fiches/generer_guide_facilitateur.py",
    "tp-r/fiches/generer_note_methodes.py",
    "e-campus/outils/generer_documents.py", "e-campus/outils/generer_fiches_synthese.py",
    "e-campus/outils/generer_fiche_moyennes.py", "e-campus/outils/generer_glossaire.py",
    "e-campus/outils/generer_guide_tuteurs.py", "e-campus/outils/generer_module2.py",
    "e-campus/outils/generer_ressources_complementaires.py", "e-campus/defi-groupe/generer_defi.py",
    "e-campus/quiz/generer_gift.py", "e-campus/quiz/generer_corriges.py",
    "e-campus/quiz/generer_quiz_word.py",
    "evaluation/grilles/generer_defi.py", "evaluation/grilles/generer_jury.py", "evaluation/grilles/generer_note_a35.py",
    "evaluation/pre-post-test/generer.py", "evaluation/satisfaction/generer_satisfaction.py",
    "evaluation/suivi/generer_suivi.py", "evaluation/attestation/generer_attestation.py",
    "programme/donnees/generer_documents_donnees.py", "programme/exploitation/generer_guide_exploitation.py",
]
# Fichiers du site dont le nom diffère de celui de leur source
AUTRES_NOMS = {
    "Grille_evaluation_note_A35.pdf": "evaluation/grilles/sorties/grille_note_a35.docx",
    "Lecture_critique_note_analyse.pdf": "tp-r/fiches/sorties/Lecture_critique_rapport_national.docx",
    "Exemple_note_de_politique_Senegal.pdf": "projet-groupe-template/exemple/note-exemple-senegal.docx",
    "Plan_action_individuel.docx": "evaluation/suivi/sorties/plan_action.docx",
    "Grille_defi_replication_A13a.docx": "evaluation/grilles/sorties/grille_defi_replication.docx",
}
SORTIES = ["tp-r/fiches/sorties", "e-campus/sorties"]


def source(nom):
    if nom in AUTRES_NOMS:
        return RACINE / AUTRES_NOMS[nom]
    for d in SORTIES:
        p = RACINE / d / (Path(nom).stem + ".docx")
        if p.exists():
            return p
    return None


def generer():
    echecs = []
    for g in GENERATEURS:
        p = RACINE / g
        r = subprocess.run([sys.executable, p.name], cwd=p.parent, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
        print("OK    " if r.returncode == 0 else "ÉCHEC ", g)
        if r.returncode:
            echecs.append(g); print(r.stderr[-900:])
    return echecs


def exporter(paires):
    """Exporte chaque .docx en PDF avec Word : balises, signets des titres, propriétés du document."""
    import win32com.client as w32
    word = w32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        for src, dest in paires:
            d = word.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
            d.ExportAsFixedFormat(OutputFileName=str(dest), ExportFormat=17, OptimizeFor=0, Item=0,
                                  IncludeDocProps=True, CreateBookmarks=1, DocStructureTags=True)
            print(f"{d.ComputeStatistics(2):>3} p.  {dest.name}")
            d.Close(False)
    finally:
        word.Quit()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    debut = sys.argv[sys.argv.index("--seulement") + 1] if "--seulement" in sys.argv else ""
    echecs = [] if "--sans-word" in sys.argv or debut else generer()
    pdf = []
    for f in sorted(DOCS.iterdir()):
        if not f.name.startswith(debut):
            continue
        s = source(f.name)
        if s is None or not s.exists():
            print("SANS SOURCE", f.name); continue
        if f.suffix == ".pdf":
            pdf.append((s, f))
        elif not filecmp.cmp(s, f, shallow=False):
            shutil.copy2(s, f); print("copié ", f.name)
    exporter(pdf)
    if echecs:
        sys.exit("Générateurs en échec : " + ", ".join(echecs))
