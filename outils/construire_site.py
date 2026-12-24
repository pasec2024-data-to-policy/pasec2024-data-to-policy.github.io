# -*- coding: utf-8 -*-
"""Construit les pages du site des ressources de l'atelier PASEC2024.

Usage (depuis la racine du dépôt site-ressources) :
    python outils/construire_site.py

Pages produites : index.html, apprendre-r.html, ecampus.html, dakar.html,
documents.html, 404.html (et site.css).
L'organisation suit la maquette de la page de formation (version f) :
un accès permanent « Apprendre et pratiquer R », puis 5 séquences pour
l'E-Campus et 5 journées pour l'atelier de Dakar, chacune avec
« Ressources » et « Activités et productions ».

Le script vérifie que chaque lien local existe et que chaque fichier de
docs/, diaporamas/ et scripts/ est relié à au moins une page.
"""
import datetime
import html
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANUEL = "https://pasec2024-data-to-policy.github.io/manuel-r/"
INTITULE = ("Atelier régional de renforcement des capacités sur l’analyse "
            "et l’utilisation des micro données PASEC2024")
NBSP = "\u00a0"
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]


# ---------------------------------------------------------------- typographie
def typo(s):
    """Typographie française sur du texte déjà échappé (jamais sur une URL)."""
    s = s.replace("'", "’")
    s = re.sub(r" ([:])", "\u00a0\\1", s)
    s = re.sub(r" ([;?!])", "\u202f\\1", s)
    s = s.replace("« ", "«\u00a0").replace(" »", "\u00a0»")
    s = re.sub(r"(\d) (h|min|Mo|Ko|pages?|janv\.|janvier|décembre|TP|chapitres|termes|sections)\b",
               "\\1\u00a0\\2", s)
    s = re.sub(r"\b(J\d+|TP|A\d+\w?) · ", "\\1\u00a0· ", s)
    return s


def t(s):
    return typo(html.escape(s, quote=False))


# ------------------------------------------------------------- les ressources
R = {}  # clé -> ressource


def res(cle, titre, href, desc="", cat=""):
    assert cle not in R, cle
    R[cle] = dict(titre=titre, href=href, desc=desc, cat=cat)


# Apprendre et pratiquer R (accès permanent)
res("guide", "Guide d'installation de R et RStudio", "docs/Guide_installation_R_RStudio.pdf",
    "Préparer son ordinateur, étape par étape.", "r")
res("livret", "Livret d'initiation à R", "docs/Module2_Initiation_R_livret.pdf",
    "Cours préparatoire 3 (module 2) : le livret des premiers pas.", "r")
res("remed", "Parcours de remise à niveau en R", "docs/Parcours_remediation_R.pdf",
    "Pour ceux qui ont besoin de plus de temps.", "r")
res("manuel", "Manuel R", MANUEL,
    "18 chapitres et des annexes : importer, pondérer, comparer, tableaux, graphiques, autres niveaux.", "r")
res("manuel_zip", "Manuel R hors ligne", "scripts/Manuel_R_PASEC2024_HTML.zip",
    "Le même manuel, pour une connexion lente : extraire le dossier, puis ouvrir index.html.", "r")
res("scripts_manuel", "Projet R du manuel", "scripts/Scripts_manuel_R.zip",
    "Le code des 18 chapitres, prêt à exécuter sur le jeu simulé : extraire le dossier, "
    "puis ouvrir formation-r.Rproj.", "r")
res("projet", "Projet R des travaux pratiques", "scripts/TP_R_PASEC2024_participants.zip",
    "Les 11 TP, les exercices A12 et A21 et ceux de l'E-Campus, sans les corrigés. "
    "Extraire le dossier, puis ouvrir tp-r.Rproj. Avant l'atelier, le projet crée lui-même "
    "un jeu simulé pour s'entraîner.", "r")
res("cahier", "Cahier de TP", "docs/Cahier_de_TP_PASEC2024.pdf",
    "Les 11 TP : objectifs, étapes, résultats attendus, questions.", "r")
res("aide", "Aide-mémoire R", "docs/Aide-memoire_R_PASEC2024.pdf",
    "Les commandes utiles, sur 2 pages.", "r")
res("autoeval", "Auto-évaluation", MANUEL + "g-auto-evaluation.html",
    "Des questions pour savoir où vous en êtes.", "r")
res("erreurs", "Erreurs fréquentes", MANUEL + "b-erreurs.html",
    "Comprendre et corriger un message d'erreur.", "r")
res("ia", "Aller plus loin avec l'IA", "docs/Module2_Aller_plus_loin_IA.pdf",
    "Utiliser un assistant d'IA sans risque pour les données.", "r")
res("glossaire", "Glossaire français, anglais, portugais", "docs/Glossaire_FR_EN_PT_PASEC2024.pdf",
    "42 termes de la mesure des acquis, de l'analyse et de la communication.", "ref")
res("refs", "Références bibliographiques", "docs/References_bibliographiques_PASEC2024.pdf",
    "Les lectures, par cours et par activité.", "ref")
res("capsules", "Capsules en version faible débit", "scripts/Capsules_faible_debit.zip",
    "Chaque capsule de l'E-Campus en PDF (diapositives et graphiques) et en texte "
    "(diapositives et script du présentateur).", "deck_e")
res("modele_note", "Modèle de la note de politique", "scripts/Modele_note_politique_PASEC2024.zip",
    "Note en 8 sections (Quarto ou R Markdown, sortie Word au style du CRES), note de cadrage, "
    "kit de l'étude de cas A33-A34 et note d'exemple. Extraire, copier le dossier R/ du projet "
    "des TP à la racine, puis ouvrir note-politique.qmd.", "modele")

# E-Campus
res("d_cp1", "Cours préparatoire 1 · Les évaluations des apprentissages en Afrique francophone",
    "diaporamas/ecampus-cp1.html", cat="deck_e")
res("syn_cp1", "Fiche de synthèse · Les sources de données", "docs/Fiche_synthese_CP1_sources.pdf",
    "Cours préparatoire 1.", "syn")
res("d_comm", "Capsules du jour 2 · Penser au décideur dès le départ : de la question à la note de politique",
    "diaporamas/ecampus-communication.html", cat="deck_e")
res("syn_j2", "Fiche de synthèse · Parler au décideur", "docs/Fiche_synthese_capsules_J2_decideur.pdf",
    "Capsules du jour 2.", "syn")
res("modele_cadrage", "Modèle de note de cadrage", "docs/Modele_note_de_cadrage.docx",
    "À remplir au fil de l'E-Campus ; c'est le jalon 4.", "modele")
res("ex_cadrage", "Exemple de note de cadrage : Sénégal", "docs/Exemple_note_de_cadrage_Senegal.pdf",
    "Un exemple pour s'inspirer. Les parties entre crochets restent à compléter.", "modele")
res("f_ej2", "Fiche E-J2 · Du chiffre à la phrase pour un décideur", "docs/Fiche_E-J2.pdf", cat="fiche")
res("jalon1", "Jalon 1 · Fiche « question »", "docs/Fiche_jalon1_question.docx",
    "À remplir. À déposer le mardi 12 janvier.", "jalon")
res("d_cp2", "Cours préparatoire 2 · Le PASEC et ses données", "diaporamas/ecampus-cp2.html", cat="deck_e")
res("d_irt", "Capsules des jours 3 et 4 · Comprendre les scores PASEC : IRT, valeurs plausibles, niveaux",
    "diaporamas/ecampus-irt.html", cat="deck_e")
res("syn_cp2", "Fiche de synthèse · Les indicateurs PASEC", "docs/Fiche_synthese_CP2_indicateurs_PASEC.pdf",
    "Cours préparatoire 2.", "syn")
res("syn_irt", "Fiche de synthèse · Comprendre l'échelle de scores (IRT)",
    "docs/Fiche_synthese_capsules_J3-J4_IRT.pdf", "Capsules des jours 3 et 4.", "syn")
res("ex_cp2", "Exercice pratique · Fichiers et variables", "docs/Exercice_CP2_fichiers_variables.docx",
    "À remplir avec le dictionnaire des variables.", "exo")
res("f_ej4", "Fiche E-J4 · Comprendre les scores par la simulation", "docs/Fiche_E-J4.pdf", cat="fiche")
res("jalon2", "Jalon 2 · Fiche « données et variables »", "docs/Fiche_jalon2_donnees_variables.docx",
    "À remplir. À déposer le jeudi 14 janvier.", "jalon")
res("d_w1", "Webinaire 1 · Bilan de la semaine 1 et installation de R",
    "diaporamas/ecampus-webinaire-1.html", cat="deck_e")
res("d_cp3", "Cours préparatoire 3 · Initiation à R pour l'analyse des données PASEC",
    "diaporamas/ecampus-cp3.html", cat="deck_e")
res("syn_cp3", "Fiche de synthèse · Commandes R et glossaire",
    "docs/Fiche_synthese_CP3_commandes_R_glossaire.pdf", "Cours préparatoire 3.", "syn")
res("d_w2", "Webinaire 2 · Questions sur R", "diaporamas/ecampus-webinaire-2.html", cat="deck_e")
res("d_analyse", "Capsules du jour 8 · Raisonner comme un analyste : incertitude, écarts, comparaisons",
    "diaporamas/ecampus-analyse.html", cat="deck_e")
res("syn_j8", "Fiche de synthèse · Raisonner en analyste", "docs/Fiche_synthese_capsules_J8_analyse.pdf",
    "Capsules du jour 8.", "syn")
res("d_w3", "Webinaire 3 · Clinique de finalisation du script R",
    "diaporamas/ecampus-webinaire-3.html", cat="deck_e")
res("defi_cons", "Défi d'analyse en groupe : consignes", "docs/Defi_groupe_consignes.pdf",
    "J7 à J9. Groupes de 5, une page à rendre le J9.", "exo")
res("defi_rendu", "Défi d'analyse en groupe : modèle de rendu", "docs/Defi_groupe_modele_rendu.docx",
    "J7 à J9.", "exo")
res("defi_grille", "Défi d'analyse en groupe : grille du commentaire croisé",
    "docs/Defi_groupe_grille_commentaire_croise.docx", "J7 à J9.", "exo")
res("f_ej8", "Fiche E-J8 · Raisonner comme un analyste", "docs/Fiche_E-J8.pdf", cat="fiche")
res("j9script", "J9 · Pré-analyse d'un indice de contexte : script R", "scripts/j9_graphique_et_livrable.R",
    "Partie 6 du script (aussi dans le projet R des TP, dossier ecampus/exercices).", "exo")
res("jalon3", "Jalon 3 · Consignes du script R commenté", "docs/Consignes_livrable_jalon3_script_R.pdf",
    "À déposer le jeudi 21 janvier au plus tard.", "jalon")
res("d_w4", "Webinaire 4 · Préparer l'atelier de Dakar", "diaporamas/ecampus-webinaire-4.html", cat="deck_e")
res("d_qualite", "Capsules du jour 10 · Qualité des données : ce que les résultats PASEC décrivent, "
    "et ce qu'ils ne décrivent pas", "diaporamas/ecampus-qualite.html", cat="deck_e")
res("syn_j10", "Fiche de synthèse · La qualité des données", "docs/Fiche_synthese_capsules_J10_qualite.pdf",
    "Capsules du jour 10.", "syn")
res("f_ej10", "Fiche E-J10 · Contrôler la qualité de ses données", "docs/Fiche_E-J10.pdf", cat="fiche")

# Atelier de Dakar : diaporamas des journées, des cours et des TP
for i, titre in enumerate([
        "Cadrage, mesure et prise en main de la base", "Indicateurs pondérés (OS1)",
        "Désagrégation et inégalités (OS2)", "Facteurs associés, qualité des données et comparaisons",
        "Communication, études de cas, évaluation et clôture"], 1):
    res(f"d_j{i}", f"Jour {i} · {titre}", f"diaporamas/jour-{i}.html", cat="deck_j")
for cle, titre, f in [
        ("d_c1", "Cours 1 · Fondements méthodologiques de la mesure des acquis", "cours-1"),
        ("d_c2os1", "Cours 2 · OS1 · Calculer des indicateurs pondérés à partir des données du PASEC",
         "cours-2-os1-indicateurs"),
        ("d_c2os2", "Cours 2 · OS2 · Désagréger les résultats et identifier les facteurs associés",
         "cours-2-os2-facteurs"),
        ("d_c2comp", "Cours 2 · OS3 · Réaliser des comparaisons entre pays rigoureuses",
         "cours-2-comparaisons"),
        ("d_c3", "Cours 3 · Qualité des données et lecture critique des résultats PASEC", "cours-3"),
        ("d_c4", "Cours 4 · Communiquer les résultats aux décideurs", "cours-4")]:
    res(cle, titre, f"diaporamas/{f}.html", cat="deck_c")
for i, titre in enumerate([
        "Importer, comprendre et préparer le fichier PASEC2024",
        "Poids, valeurs plausibles et erreurs-types",
        "Indice socio-économique et inégalités d'apprentissage",
        "Facteurs associés : régressions avec valeurs plausibles",
        "Visualiser les résultats pour les décideurs",
        "Tableaux de publication et documents Word",
        "Comparer les pays avec rigueur",
        "Contrôler la qualité des données",
        "Tableaux et graphiques de publication, 16 pays",
        "Trois niveaux, trois échelles : début de scolarité et fin de collège",
        "Enseignants, parents et contexte de l'école"], 1):
    res(f"d_tp{i}", f"TP {i} · {titre}", f"diaporamas/tp-{i}.html", cat="deck_tp")

# Atelier de Dakar : fiches, exercices, synthèses, modèles
res("syn_c1", "Fiche de synthèse · Cours 1 : mesure des acquis",
    "docs/Fiche_synthese_cours1_mesure_des_acquis.pdf", cat="syn")
res("syn_c2", "Fiche de synthèse · Cours 2 : analyse des acquis",
    "docs/Fiche_synthese_cours2_analyse_des_acquis.pdf", cat="syn")
res("syn_c3", "Fiche de synthèse · Cours 3 : qualité des données",
    "docs/Fiche_synthese_cours3_qualite_des_donnees.pdf", cat="syn")
res("syn_c4", "Fiche de synthèse · Cours 4 : communication",
    "docs/Fiche_synthese_cours4_communication.pdf", cat="syn")
for cle, code, titre in [
        ("f_c1", "C1", "La mesure des acquis (cours 1)"),
        ("f_a11", "A11", "Présentation guidée de la base"),
        ("f_a12", "A12", "Fondements de la pondération : le JK2 à la main"),
        ("f_ac", "AC", "Atelier de cadrage : revue des notes et équipes"),
        ("f_a13a", "A13a", "Indicateurs de résultats pondérés"),
        ("f_a13b", "A13b", "Indicateurs de contexte et de moyens"),
        ("f_a14", "A14", "Restitution et section 3 de la note"),
        ("f_a21", "A21", "Mesurer les inégalités : écarts et tests"),
        ("f_a22", "A22", "Indicateurs par sous-groupes"),
        ("f_a23", "A23", "Facteurs associés : régression"),
        ("f_c3", "C3", "Qualité des données (cours 3)"),
        ("f_c3b", "C3b", "Lecture critique d'un rapport national"),
        ("f_a24", "A24", "Visualisation et revue croisée"),
        ("f_a32", "A32", "Comparaison entre pays"),
        ("f_a33", "A33", "Étude de cas comparative"),
        ("f_c4", "C4", "Communiquer aux décideurs (cours 4)"),
        ("f_a34", "A34", "Présentation des études de cas"),
        ("f_a35", "A35", "Évaluation finale : remise de la note")]:
    res(cle, f"Fiche {code} · {titre}", f"docs/Fiche_{code}.pdf", cat="fiche")
res("items_c1", "C1 · Neuf items du PASEC : support de l'exercice", "docs/Items_PASEC_cours1.pdf", cat="exo")
res("items_c1_corr", "C1 · Neuf items du PASEC : corrigé et guide d'animation", "docs/Items_PASEC_cours1_corrige.docx",
    "Réponses, processus et niveau PASEC de chaque item. À ouvrir après avoir répondu aux items.", "exo")
res("ex_a12", "A12 · Exercice : le JK2 à la main", "docs/Exercice_A12_JK2_a_la_main.docx", cat="exo")
res("grille_cadrage", "AC · Grille de revue d'une note de cadrage", "docs/Grille_revue_cadrage.pdf",
    "Une page par note relue, avec la règle de constitution des équipes.", "exo")
res("grille_a13a", "A13a · Grille du défi de réplication", "docs/Grille_defi_replication_A13a.docx",
    "À remplir pendant le défi.", "exo")
res("grille_prec", "Grille des précautions méthodologiques", "docs/Grille_precautions.pdf",
    "Une page pour relire un paragraphe ou un graphique de la note (A14, A24, A32, A35).", "modele")
res("ex_a21", "A21 · Exercice : lire un tableau d'écarts (Sénégal)", "docs/Exercice_A21_lecture_ecarts.docx",
    cat="exo")
res("lect_c3b", "C3b · L'extrait de rapport à relire", "docs/Lecture_critique_note_analyse.pdf",
    "Rédigée pour l'exercice, sur les chiffres réels du Sénégal ; ce n'est pas un document officiel.", "exo")
res("ex_politique", "Exemple de note de politique : Sénégal", "docs/Exemple_note_de_politique_Senegal.pdf",
    "La forme attendue, construite sur les chiffres publiés du rapport PASEC2024 ; "
    "options et arbitrages, sans recommandation.", "modele")
res("grille_a35", "A35 · Grille d'évaluation de la note", "docs/Grille_evaluation_note_A35.pdf",
    "Les critères sur lesquels la note de politique est évaluée.", "modele")
res("plan_action", "Mon plan d'action individuel", "docs/Plan_action_individuel.docx",
    "À remplir le vendredi 29 janvier. Suivi à 3 et 6 mois.", "jalon")


# Éléments sans fichier sur le site (quiz Moodle, liens de séance, données)
def sans(titre, note):
    return dict(titre=titre, note=note)


QUIZ = "Sur la plateforme E-Campus."
LIEN = "Le lien est donné sur la plateforme E-Campus."
LICENCE = "Non publié sur ce site : données sous licence du PASEC."


def ref(cle, titre=None, desc=None):
    """Une ressource du catalogue, avec un intitulé propre à la séquence si besoin."""
    d = dict(R[cle])
    d["cle"] = cle
    if titre:
        d["titre"] = titre
    if desc is not None:
        d["desc"] = desc
    return d


# ------------------------------------------------------------- les séquences
ECAMPUS = [
    dict(id="s1", num=1, titre="Les évaluations des apprentissages en Afrique francophone",
         quand="Lundi 11 et mardi 12 janvier", duree="3 h", jours="J1-J2",
         rendu="Jalon 1 : fiche « question », mardi 12 janvier",
         ressources=[ref("d_cp1"), ref("syn_cp1"), ref("d_comm"), ref("syn_j2"),
                     ref("modele_cadrage"), ref("ex_cadrage")],
         activites=[sans("Quiz diagnostique", QUIZ), ref("f_ej2"),
                    sans("Quiz de compréhension : cours préparatoire 1 et capsules du jour 2", QUIZ),
                    ref("jalon1")]),
    dict(id="s2", num=2, titre="Introduction au PASEC et à ses données",
         quand="Mercredi 13 et jeudi 14 janvier", duree="4 h", jours="J3-J4",
         rendu="Jalon 2 : fiche « données et variables », jeudi 14 janvier",
         ressources=[ref("d_cp2"), ref("d_irt"), ref("syn_cp2"), ref("syn_irt"),
                     sans("Dictionnaire des variables", LICENCE),
                     sans("Extrait du rapport technique", "À venir.")],
         activites=[sans("Quiz : cours préparatoire 2 et capsules sur l'IRT", QUIZ),
                    ref("ex_cp2"), ref("f_ej4"), ref("jalon2")]),
    dict(id="s3", num=3, titre="Webinaire 1 : bilan et présentation de R",
         quand="Vendredi 15 janvier", duree="1 h", jours="J5", rendu="",
         ressources=[sans("Lien de la séance et enregistrement", LIEN), ref("d_w1"), ref("guide")],
         activites=[sans("Questions sur les fiches « question »", "Pendant la séance."),
                    sans("Installation de R et RStudio", "Pendant la séance, avec le guide d'installation.")]),
    dict(id="s4", num=4, titre="Initiation à R pour l'analyse des données PASEC",
         quand="Du vendredi 15 au jeudi 21 janvier", duree="10 h", jours="J5-J9",
         rendu="Défi en groupe, J9 ; jalon 3 : script R commenté, jeudi 21 janvier",
         ressources=[ref("d_cp3"), ref("syn_cp3"), ref("d_w2"), ref("d_analyse"), ref("syn_j8"),
                     ref("d_w3")],
         activites=[ref("defi_cons"), ref("defi_rendu"), ref("defi_grille"), ref("f_ej8"),
                    ref("j9script"), ref("jalon3"),
                    sans("Mini-quiz des jours 5 à 8, quiz du cours préparatoire 3 et des capsules du jour 8",
                         QUIZ)]),
    dict(id="s5", num=5, titre="Préparation de l'atelier et note de cadrage",
         quand="Vendredi 22 janvier", duree="2 h 30", jours="J10",
         rendu="Jalon 4 : note de cadrage, vendredi 22 janvier",
         ressources=[sans("Webinaire 4 : lien et enregistrement", LIEN), ref("d_w4"), ref("d_qualite"),
                     ref("syn_j10"), ref("ex_cadrage")],
         activites=[ref("f_ej10"),
                    ref("modele_cadrage", "Jalon 4 · Modèle de note de cadrage",
                        "À remplir. À assembler le vendredi 22 janvier."),
                    sans("Quiz des capsules du jour 10", QUIZ)]),
]

DAKAR = [
    dict(id="j1", num=1, titre="Cadrage, mesure et prise en main de la base",
         quand="Lundi 25 janvier", duree="", jours="J1", rendu="",
         ressources=[ref("d_j1"), ref("d_c1"), ref("syn_c1"), ref("f_c1"), ref("items_c1"), ref("items_c1_corr"),
                     ref("d_tp1"), ref("d_tp2"), sans("Base de données PASEC2024", LICENCE)],
         activites=[ref("f_a12"), ref("ex_a12"), ref("f_a11"), ref("f_ac"), ref("grille_cadrage")]),
    dict(id="j2", num=2, titre="Indicateurs pondérés (OS1)",
         quand="Mardi 26 janvier", duree="", jours="J2", rendu="Section 3 de la note (A14)",
         ressources=[ref("d_j2"), ref("d_c2os1"), ref("syn_c2"), ref("d_tp6"), ref("d_tp11"),
                     ref("modele_note"), ref("grille_prec")],
         activites=[ref("f_a13a"), ref("grille_a13a"), ref("f_a13b"), ref("f_a14")]),
    dict(id="j3", num=3, titre="Désagrégation et inégalités (OS2)",
         quand="Mercredi 27 janvier", duree="", jours="J3", rendu="",
         ressources=[ref("d_j3"), ref("d_c2os2"), ref("d_tp3"), ref("d_tp4")],
         activites=[ref("f_a21"), ref("ex_a21"), ref("f_a22"), ref("f_a23")]),
    dict(id="j4", num=4, titre="Facteurs associés, qualité des données et comparaisons (OS2-OS3)",
         quand="Jeudi 28 janvier", duree="", jours="J4", rendu="",
         ressources=[ref("d_j4"), ref("d_c2comp"), ref("d_c3"), ref("f_c3"), ref("syn_c3"),
                     ref("d_tp5"), ref("d_tp7"), ref("d_tp8")],
         activites=[ref("f_a24"), ref("f_a32"), ref("f_a33"), ref("f_c3b"), ref("lect_c3b")]),
    dict(id="j5", num=5, titre="Communication, études de cas, évaluation et clôture",
         quand="Vendredi 29 janvier", duree="", jours="J5",
         rendu="Note de politique (A35) ; plan d'action individuel",
         ressources=[ref("d_j5"), ref("d_c4"), ref("f_c4"), ref("syn_c4"), ref("ex_politique"),
                     ref("d_tp9"), ref("d_tp10"), ref("grille_a35")],
         activites=[ref("f_a33", "Fiche A33 · Finalisation, sections 5 à 7"), ref("f_a34"), ref("f_a35"),
                    ref("plan_action")]),
]

APPRENDRE = [
    ("demarrer", "Démarrer", "Vous débutez ? Suivez cet ordre.",
     ["guide", "livret", "remed"]),
    ("manuel", "Le manuel R", "La référence pendant toute la formation.",
     ["manuel", "manuel_zip", "scripts_manuel"]),
    ("pratiquer", "Pratiquer", "À garder à côté de soi pendant les exercices.",
     ["projet", "cahier", "aide", "modele_note"]),
    ("tester", "Se tester et se dépanner", "",
     ["autoeval", "erreurs", "ia"]),
    ("references", "Références", "",
     ["glossaire", "refs"]),
    ("faible-debit", "Connexion lente", "Des versions légères, à télécharger une fois.",
     ["manuel_zip", "capsules"]),
]

CATALOGUE = [
    ("r", "Apprendre et pratiquer R"),
    ("deck_e", "Diaporamas de l'E-Campus"),
    ("deck_j", "Diaporamas de l'atelier : les journées"),
    ("deck_c", "Diaporamas de l'atelier : les cours"),
    ("deck_tp", "Diaporamas de l'atelier : les TP"),
    ("jalon", "Jalons et productions individuelles"),
    ("fiche", "Fiches de consigne"),
    ("exo", "Exercices, grilles et supports d'activité"),
    ("modele", "Note de cadrage et note de politique : modèles, exemples, grilles"),
    ("syn", "Fiches de synthèse"),
    ("ref", "Références"),
]


# ------------------------------------------------------------------ rendu HTML
def taille(href):
    if href.startswith("http"):
        return ""
    o = os.path.getsize(os.path.join(RACINE, href))
    if o < 1024 * 1024:
        return f"{max(1, round(o / 1024))} Ko"
    return f"{o / 1024 / 1024:.1f} Mo".replace(".", ",")


def type_de(href):
    if href.startswith("http"):
        return "Site"
    ext = href.rsplit(".", 1)[-1].lower()
    if href.startswith("diaporamas/"):
        return "Diaporama"
    return {"pdf": "PDF", "docx": "Word", "zip": "ZIP", "r": "Script R"}.get(ext, ext.upper())


def pptx_de(href):
    """La version PowerPoint d'un diaporama, si elle est sur le site."""
    if href.startswith("diaporamas/") and href.endswith(".html"):
        pp = href[:-5] + ".pptx"
        if os.path.exists(os.path.join(RACINE, pp)):
            return pp
    return ""


def li(d, desc=True):
    if "href" not in d:
        return (f'<li class="sans"><span class="tt">{t(d["titre"])}</span>'
                f'<span class="d">{t(d["note"])}</span></li>')
    ty = type_de(d["href"])
    tl = taille(d["href"])
    badge = f'<span class="t">{ty}{" · " + tl if tl else ""}</span>'
    ext = ' target="_blank" rel="noopener"' if ty == "Diaporama" else ""
    s = f'<li><a href="{html.escape(d["href"])}"{ext}>{t(d["titre"])}</a> {badge}'
    pp = pptx_de(d["href"])
    if pp:
        s += f' <a class="t alt" href="{pp}" download>PowerPoint · {taille(pp)}</a>'
    if desc and d.get("desc"):
        s += f'<span class="d">{t(d["desc"])}</span>'
    return s + "</li>"


PAGES = [("index.html", "Accueil"), ("apprendre-r.html", "Apprendre R"),
         ("ecampus.html", "E-Campus"), ("dakar.html", "Atelier de Dakar"),
         ("documents.html", "Tous les documents")]


def page(nom, titre, corps, script=""):
    courant = ' aria-current="page"'
    nav = "".join(
        f'<a href="{f}"{courant if f == nom else ""}>{t(lib)}</a>' for f, lib in PAGES)
    maj = datetime.date.today()
    maj = f"{maj.day} {MOIS[maj.month - 1]} {maj.year}"
    titre_onglet = "Ressources de l'atelier PASEC2024" if nom == "index.html" else \
        f"{titre} · Ressources de l'atelier PASEC2024"
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t(titre_onglet)}</title>
<meta name="author" content="HEMA Aboubacar">
<meta name="description" content="{t("Ressources de l'atelier PASEC2024 : diaporamas, fiches, manuel R et projets R, séquence par séquence.")}">
<link rel="icon" href="logos/logo-cres.svg">
<link rel="stylesheet" href="site.css">
</head>
<body>
<a class="saut" href="#contenu">Aller au contenu</a>
<header>
<div class="in">
<div class="logos"><img src="logos/logo-cres.svg" alt="CRES" height="64"><img src="logos/logo-gates.png" alt="Fondation Gates" height="40"><img src="logos/logo-confemen-pasec.png" alt="CONFEMEN-PASEC" height="64"></div>
<p class="sur-titre">{t("Ressources de l'atelier PASEC2024")}</p>
<p class="titre-officiel">{t(INTITULE)}</p>
<p class="dates">{t("E-Campus : 11 au 22 janvier 2027 · Atelier à Dakar : 25 au 29 janvier 2027")}</p>
</div>
<nav aria-label="Pages du site"><div class="in">{nav}</div></nav>
</header>
<main id="contenu" class="in">
{corps}
</main>
<footer><div class="in">
<p><strong>{t(INTITULE)}</strong></p>
<p>{t("Atelier organisé par le CRES et le PASEC-CONFEMEN, en collaboration avec la Fondation Gates et AFLEARN")}</p>
<p>{t("HEMA Aboubacar, formateur principal · Mise à jour : " + maj)}</p>
</div></footer>
{script}
</body>
</html>
"""


NOTE_CHIFFRES = ("Les diaporamas et le manuel R présentent des résultats calculés par l'atelier sur les "
                 "micro-données PASEC2024 : ce ne sont pas les chiffres officiels, qui se trouvent dans les "
                 "rapports PASEC2024. Le projet R des TP crée aussi un jeu simulé de même structure, qui permet "
                 "de faire tourner le code avant de recevoir les micro-données : ses résultats ne sont pas des "
                 "résultats PASEC et ne se citent pas.")


def bloc_sequence(s, prefixe, lib):
    meta = s["quand"] + (f" · {s['duree']}" if s["duree"] else "") + (f" · {s['jours']}" if prefixe == "S" else "")
    rendu = f'<p class="rendu"><strong>{t("À rendre :")}</strong> {t(s["rendu"])}</p>' if s["rendu"] else ""
    return f"""<section class="seq" id="{s['id']}">
<h2><span class="num">{prefixe}{s['num']}</span> {t(s['titre'])}</h2>
<p class="meta">{t(meta)}</p>
{rendu}
<div class="cols">
<div><h3>{t(lib[0])}</h3><ul>{"".join(li(d) for d in s["ressources"])}</ul></div>
<div><h3>{t(lib[1])}</h3><ul>{"".join(li(d) for d in s["activites"])}</ul></div>
</div>
</section>"""


def sommaire(seqs, page_html, prefixe):
    return '<nav class="sommaire" aria-label="Sommaire"><ol>' + "".join(
        f'<li><a href="{page_html}#{s["id"]}"><span class="num">{prefixe}{s["num"]}</span> '
        f'{t(s["titre"])}<span class="d">{t(s["quand"])}</span></a></li>' for s in seqs) + "</ol></nav>"


def p_accueil():
    def carte(href, titre, txt):
        return f'<a class="carte" href="{href}"><strong>{t(titre)}</strong><span>{t(txt)}</span></a>'
    lignes = []
    for s in ECAMPUS:
        lignes.append(("E-Campus", f"ecampus.html#{s['id']}", s))
    for s in DAKAR:
        lignes.append(("Dakar", f"dakar.html#{s['id']}", s))
    tab = "".join(
        f'<tr><td>{t(ph)}</td><td>{t(s["quand"])}</td><td><a href="{h}">{t(s["titre"])}</a></td>'
        f'<td>{t(s["rendu"]) if s["rendu"] else "—"}</td></tr>' for ph, h, s in lignes)
    corps = f"""<h1>{t("Exploiter les données du PASEC : de l'analyse à la note de politique")}</h1>
<p class="intro">{t("Toutes les ressources de la formation, rangées dans l'ordre du programme : 10 jours d'E-Campus à distance, puis 5 jours d'atelier à Dakar. Les diaporamas s'ouvrent dans le navigateur ; avancez avec les flèches du clavier. Chacun existe aussi en PowerPoint, à télécharger.")}</p>
<h2>{t("Par où commencer ?")}</h2>
<div class="cartes">
{carte("apprendre-r.html#demarrer", "1. Installer R et RStudio", "Le guide d'installation, le livret des premiers pas et le manuel R, accessibles à tout moment.")}
{carte("ecampus.html", "2. E-Campus", "11 au 22 janvier, à distance : 5 séquences, 4 jalons, 4 webinaires.")}
{carte("dakar.html", "3. Atelier de Dakar", "25 au 29 janvier : une section par journée, avec ses cours, ses TP et ses activités.")}
{carte("documents.html", "Tous les documents", "Le catalogue complet, avec une recherche par mot-clé.")}
</div>
<h2>{t("Le programme en un coup d'œil")}</h2>
<div class="tab"><table>
<thead><tr><th>{t("Phase")}</th><th>{t("Quand")}</th><th>{t("Séquence")}</th><th>{t("À rendre")}</th></tr></thead>
<tbody>{tab}</tbody></table></div>
<h2>{t("Connexion lente ?")}</h2>
<ul class="simple">{li(ref("manuel_zip"))}{li(ref("capsules"))}<li class="sans"><span class="tt">{t("Diaporamas hors connexion")}</span><span class="d">{t("Chaque diaporama est un fichier unique : ouvrez-le une fois, puis enregistrez la page (Ctrl+S) pour le relire sans connexion.")}</span></li></ul>
<h2>{t("À propos des chiffres")}</h2>
<p class="note">{t(NOTE_CHIFFRES)}</p>"""
    # Les anciens liens (#r1 à #r4) mènent vers les nouvelles pages.
    script = ('<script>(function(){var m={"#r1":"apprendre-r.html","#r2":"documents.html",'
              '"#r3":"documents.html#syn","#r4":"documents.html#deck_e"};'
              'if(m[location.hash])location.replace(m[location.hash]);})();</script>')
    return page("index.html", "Accueil", corps, script)


def p_apprendre():
    blocs = "".join(
        f'<section id="{i}"><h2>{t(tt)}</h2>{"<p>" + t(intro) + "</p>" if intro else ""}'
        f'<ul class="simple">{"".join(li(ref(c)) for c in cles)}</ul></section>'
        for i, tt, intro, cles in APPRENDRE)
    corps = f"""<h1>{t("Apprendre et pratiquer" + NBSP + "R")}</h1>
<p class="intro">{t("Accès permanent, avant, pendant et après l'atelier. Le manuel R et le projet des TP accompagnent toute la formation.")}</p>
<nav class="ancres" aria-label="Sur cette page">{"".join(f'<a href="#{i}">{t(tt)}</a>' for i, tt, _, _ in APPRENDRE)}</nav>
{blocs}"""
    return page("apprendre-r.html", "Apprendre R", corps)


JALONS = [("jalon1", "Mardi 12 janvier"), ("jalon2", "Jeudi 14 janvier"),
          ("jalon3", "Jeudi 21 janvier"), ("modele_cadrage", "Vendredi 22 janvier")]


def p_ecampus():
    lib = ("Ressources", "Activités et productions")
    jal = "".join(
        f'<li><span class="quand">{t(q)}</span> '
        f'<a href="{R[c]["href"]}">{t("Jalon 4 · Note de cadrage" if c == "modele_cadrage" else R[c]["titre"])}</a> '
        f'<span class="t">{type_de(R[c]["href"])} · {taille(R[c]["href"])}</span></li>' for c, q in JALONS)
    corps = f"""<h1>{t("Phase 1 · E-Campus")}</h1>
<p class="intro">{t("Du lundi 11 au vendredi 22 janvier 2027, à distance, 1 h 30 à 2 h par jour. Les quiz se font sur la plateforme E-Campus.")}</p>
{sommaire(ECAMPUS, "", "S")}
<div class="encadre"><h2>{t("Les 4 jalons")}</h2><p>{t("Ils construisent pas à pas la note de cadrage, qui sert de point de départ à l'atelier de Dakar.")}</p><ul class="jalons">{jal}</ul></div>
{"".join(bloc_sequence(s, "S", lib) for s in ECAMPUS)}"""
    return page("ecampus.html", "E-Campus", corps)


def p_dakar():
    lib = ("Ressources", "Activités et productions")
    fil = "".join(li(ref(c)) for c in ["modele_note", "grille_prec", "ex_politique", "grille_a35"])
    corps = f"""<h1>{t("Phase 2 · Atelier présentiel à Dakar")}</h1>
<p class="intro">{t("Du lundi 25 au vendredi 29 janvier 2027, 6 h 30 en salle par jour. Chaque journée a son diaporama ; les cours, les TP et les fiches d'activité suivent l'ordre de la journée. Apportez votre ordinateur avec R, RStudio et le projet des TP installés.")}</p>
{sommaire(DAKAR, "", "J")}
<div class="encadre"><h2>{t("Le fil rouge : la note de politique")}</h2><p>{t("Chaque participant rédige une note de politique sur une question et un pays, section par section, et la remet le vendredi (A35). L'étude de cas comparative (A33 et A34) se prépare, elle, en équipe.")}</p><ul class="simple">{fil}</ul></div>
{"".join(bloc_sequence(s, "J", lib) for s in DAKAR)}"""
    return page("dakar.html", "Atelier de Dakar", corps)


def p_documents():
    vus, par_cat = set(), {c: [] for c, _ in CATALOGUE}
    ordre = [d for s in ECAMPUS + DAKAR for d in s["ressources"] + s["activites"] if "cle" in d]
    ordre = ordre + [ref(c) for _, _, _, cles in APPRENDRE for c in cles] + [ref(c) for c in R]
    for d in ordre:
        if d["cle"] in vus:
            continue
        vus.add(d["cle"])
        par_cat[R[d["cle"]]["cat"]].append(ref(d["cle"]))
    sections = "".join(
        f'<section id="{c}" class="cat"><h2>{t(lib)} <span class="nb">({len(par_cat[c])})</span></h2>'
        f'<ul class="simple">{"".join(li(d) for d in par_cat[c])}</ul></section>'
        for c, lib in CATALOGUE if par_cat[c])
    total = sum(len(v) for v in par_cat.values())
    corps = f"""<h1>{t("Tous les documents")}</h1>
<p class="intro">{t(f"Les {total} ressources du site, rangées par type. Pour les retrouver dans l'ordre du programme, voir les pages E-Campus et Atelier de Dakar.")}</p>
<div class="filtre"><label for="q">{t("Rechercher")}</label><input id="q" type="search" placeholder="{t("Ex. : pondération, TP 4, A21, Sénégal")}" autocomplete="off"><p id="res" class="d" aria-live="polite"></p></div>
<nav class="ancres" aria-label="Sur cette page">{"".join(f'<a href="#{c}">{t(lib)}</a>' for c, lib in CATALOGUE if par_cat[c])}</nav>
{sections}"""
    script = """<script>(function(){
var q=document.getElementById('q'),res=document.getElementById('res');
function norm(s){return s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
var items=[].slice.call(document.querySelectorAll('.cat li'));
items.forEach(function(li){li._t=norm(li.textContent);});
q.addEventListener('input',function(){
 var m=norm(q.value.trim()).split(/\\s+/).filter(Boolean),n=0;
 items.forEach(function(li){var ok=m.every(function(w){return li._t.indexOf(w)>=0;});li.hidden=!ok;if(ok)n++;});
 [].forEach.call(document.querySelectorAll('.cat'),function(s){s.hidden=!s.querySelector('li:not([hidden])');});
 res.textContent=m.length?(n+(n>1?' ressources trouvées':' ressource trouvée')):'';
});})();</script>"""
    return page("documents.html", "Tous les documents", corps, script)


def p_404():
    corps = f"""<h1>{t("Page introuvable")}</h1>
<p>{t("Cette adresse n'existe pas ou plus. Le site a été réorganisé selon le programme de la formation.")}</p>
<ul class="simple"><li><a href="index.html">{t("Accueil")}</a></li><li><a href="documents.html">{t("Tous les documents, avec recherche")}</a></li></ul>"""
    s = page("404.html", "Page introuvable", corps)
    # GitHub Pages sert 404.html à n'importe quelle profondeur : liens absolus.
    base = "https://pasec2024-data-to-policy.github.io/"
    return re.sub(r'(href|src)="(?!https?:|#)([^"]+)"', lambda m: f'{m.group(1)}="{base}{m.group(2)}"', s)


CSS = """*{box-sizing:border-box}
html{scroll-padding-top:64px}
body{margin:0;border-top:5px solid #d38d2d;font:17px/1.6 "Segoe UI",system-ui,sans-serif;color:#262321;background:#fff}
.in{max-width:1000px;margin:auto;padding:0 20px}
a{color:#8a5512}
a:focus-visible{outline:3px solid #d38d2d;outline-offset:2px}
.saut{position:absolute;left:-999px}.saut:focus{left:12px;top:12px;background:#fff;padding:8px 12px;z-index:9}
header{background:#faf7f1;border-bottom:1px solid #e6dfd1}
header>.in{padding-top:22px;padding-bottom:16px}
.logos{display:flex;gap:28px;align-items:center;flex-wrap:wrap;margin-bottom:10px}
.logos img{height:56px;width:auto}.logos img[alt="Fondation Gates"]{height:34px}
.sur-titre{margin:0;font-size:.9rem;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:#8a5512}
.titre-officiel{margin:.15rem 0 0;font-size:1.15rem;font-weight:600;line-height:1.35}
.dates{margin:.3rem 0 0;color:#57514b}
nav[aria-label="Pages du site"]{position:sticky;top:0;z-index:5;background:#fff;border-top:1px solid #e6dfd1;box-shadow:0 1px 0 #e6dfd1}
nav[aria-label="Pages du site"] .in{display:flex;gap:4px;flex-wrap:wrap;padding-top:6px;padding-bottom:6px}
nav[aria-label="Pages du site"] a{padding:7px 14px;border-radius:5px;text-decoration:none;font-weight:600}
nav[aria-label="Pages du site"] a:hover{background:#faf7f1}
nav[aria-label="Pages du site"] a[aria-current]{background:#8a5512;color:#fff}
main{padding-bottom:20px}
h1{font-size:1.9rem;line-height:1.25;margin:1.6rem 0 .4rem}
h2{border-bottom:1px solid #e6dfd1;margin-top:2.2rem;font-size:1.4rem}
h3{margin:.8rem 0 .2rem;font-size:1rem;text-transform:uppercase;letter-spacing:.03em;color:#57514b}
.intro{font-size:1.05rem;color:#3d3833}
.note{background:#faf7f1;border-left:4px solid #d38d2d;padding:10px 16px}
ul{list-style:none;padding:0;margin:0}
li{padding:9px 0;border-bottom:1px solid #f0eadf}
li a{font-weight:600}
li.sans .tt{font-weight:600;color:#57514b}
a.t.alt{font-weight:600;text-decoration:none;border-color:#8a5512;color:#8a5512}a.t.alt:hover{background:#faf7f1}
.t{display:inline-block;font-size:.72rem;border:1px solid #c2b59b;border-radius:3px;padding:0 6px;margin-left:4px;color:#57514b;white-space:nowrap;vertical-align:1px}
.d{display:block;color:#57514b;font-size:.93rem}
.cartes{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}
.carte{display:block;border:1px solid #e6dfd1;border-top:4px solid #d38d2d;border-radius:6px;padding:14px 16px;text-decoration:none;color:inherit;background:#fff}
.carte:hover{background:#faf7f1}.carte strong{display:block;color:#8a5512;font-size:1.05rem;margin-bottom:4px}.carte span{font-size:.93rem;color:#3d3833}
.tab{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:.94rem}
th,td{text-align:left;padding:7px 10px;border-bottom:1px solid #e6dfd1;vertical-align:top}
th{background:#f2f2f2}
.encadre{background:#faf7f1;border:1px solid #e6dfd1;border-radius:6px;padding:4px 18px 12px;margin-top:1.6rem}
.encadre h2{border:0;margin-top:.8rem}
.jalons li{display:flex;gap:10px;flex-wrap:wrap;align-items:baseline}
.quand{min-width:150px;color:#57514b}
.sommaire ol{list-style:none;padding:0;margin:1.4rem 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:8px}
.sommaire li{border:0;padding:0}
.sommaire a{display:block;border:1px solid #e6dfd1;border-radius:6px;padding:8px 12px;text-decoration:none}
.sommaire a:hover{background:#faf7f1}
.num{display:inline-block;min-width:2.3em;background:#8a5512;color:#fff;border-radius:4px;padding:0 6px;text-align:center;font-size:.85em;margin-right:4px}
.seq{border-top:3px solid #d38d2d;margin-top:2.6rem;padding-top:.2rem}
.seq h2{border:0;margin:.6rem 0 0}
.meta{margin:.1rem 0;color:#57514b;font-weight:600}
.rendu{margin:.3rem 0 .6rem;background:#faf7f1;border-left:4px solid #d38d2d;padding:6px 12px}
.cols{display:grid;grid-template-columns:1fr;gap:4px 28px}
@media(min-width:820px){.cols{grid-template-columns:1fr 1fr}}
.ancres{display:flex;gap:8px;flex-wrap:wrap;margin:1rem 0}
.ancres a{border:1px solid #c2b59b;border-radius:14px;padding:2px 12px;font-size:.9rem;text-decoration:none}
.filtre{margin:1rem 0}.filtre label{font-weight:600;display:block}
.filtre input{width:100%;max-width:520px;font:inherit;padding:8px 12px;border:1px solid #c2b59b;border-radius:5px}
.nb{font-weight:400;color:#57514b;font-size:.9em}
footer{border-top:1px solid #e6dfd1;margin-top:48px;padding:20px 0 32px;text-align:center;font-size:.92rem;background:#faf7f1}
footer p{margin:.3rem 0}
@media(max-width:600px){.logos{gap:16px}.logos img{height:40px}.logos img[alt="Fondation Gates"]{height:24px}h1{font-size:1.55rem}.titre-officiel{font-size:1rem}nav[aria-label="Pages du site"] a{padding:5px 9px}}
@media print{nav,.saut,.filtre,.ancres{display:none}body{border:0}a{color:#000}.seq{break-inside:avoid-page}}
"""


# ------------------------------------------------------------------ contrôles
def controler():
    erreurs = []
    lies = set()
    for d in R.values():
        if not d["href"].startswith("http"):
            lies.add(d["href"])
            if pptx_de(d["href"]):
                lies.add(pptx_de(d["href"]))
            if not os.path.exists(os.path.join(RACINE, d["href"])):
                erreurs.append("lien cassé : " + d["href"])
        if d["cat"] not in dict(CATALOGUE):
            erreurs.append("catégorie inconnue : " + d["titre"])
    for dossier in ("docs", "diaporamas", "scripts"):
        for f in os.listdir(os.path.join(RACINE, dossier)):
            if f"{dossier}/{f}" not in lies:
                erreurs.append("fichier relié à aucune page : " + f"{dossier}/{f}")
    utilises = {d["cle"] for s in ECAMPUS + DAKAR for d in s["ressources"] + s["activites"] if "cle" in d}
    utilises |= {c for _, _, _, cles in APPRENDRE for c in cles}
    for c in R:
        if c not in utilises:
            erreurs.append("ressource absente du programme : " + c)
    return erreurs


def main():
    erreurs = controler()
    if erreurs:
        print("\n".join(erreurs))
        sys.exit(1)
    sorties = {"index.html": p_accueil(), "apprendre-r.html": p_apprendre(), "ecampus.html": p_ecampus(),
               "dakar.html": p_dakar(), "documents.html": p_documents(), "404.html": p_404(),
               "site.css": CSS}
    for nom, contenu in sorties.items():
        with open(os.path.join(RACINE, nom), "w", encoding="utf-8", newline="\n") as f:
            f.write(contenu)
    print(f"{len(R)} ressources ; pages écrites : {', '.join(sorties)}")


if __name__ == "__main__":
    main()
