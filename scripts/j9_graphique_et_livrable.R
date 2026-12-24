# =============================================================================
# E-Campus · Cours préparatoire 3 · J9 – Graphique et livrable du jalon 3 [EXERCICE]
# Durée : 1 h 30 à 2 h (+ webinaire 3, « clinique de finalisation »)
#   Parties 1 à 5 (guidées) : 25 min · partie 6, pré-analyse d'un indice (script
#   fourni) : 20 min · « À vous » (votre script du jalon 3) : 45 min
#   · défi de groupe, étape 3 : 15 à 30 min selon votre rôle
# -----------------------------------------------------------------------------
# LIVRABLE (évaluation formative) : ce script, adapté à VOTRE question de politique,
# commenté et exécutable de bout en bout, qui produit :
#   1. un indicateur calculé avec et sans pondération ;
#   2. un tableau désagrégé selon une caractéristique des élèves ou des écoles ;
#   3. un graphique accompagné d'une courte interprétation.
# La partie 6 (pré-analyse d'un indice de contexte ou de moyens) est recommandée si
# votre question porte sur le milieu familial ou sur les moyens de l'école.
# Déposez-le sur la plateforme avant la fin du J9.
# Consigne : remplacez chaque ___ puis exécutez ligne par ligne (Ctrl + Entrée).
# La partie « À vous » se fait sans modèle ; une proposition de corrigé est publiée le lendemain.
# =============================================================================

source("R/pasec_fonctions.R", encoding = "UTF-8")
source("R/pasec_comparaisons.R", encoding = "UTF-8")   # pasec_comparer()
source("R/pasec_contexte.R", encoding = "UTF-8")       # indices : partie 6
library(dplyr)
library(ggplot2)
base <- pasec_base_analytique()

# --- Ma question --------------------------------------------------------------
# Exemple : « Dans mon pays, les élèves des écoles avec cantine sont-ils plus nombreux
# au-dessus du seuil en lecture ? » Variable d'intérêt : cantine (qde_101).
# Remplacez le pays, la variable et les libellés par les vôtres.
mon_pays    <- "Pays A"                    # jeu simulé : Pays A, Pays B ou Pays C
if (pasec_donnees_reelles()) mon_pays <- "SENEGAL"   # vraies données : votre pays, écrit comme dans PAYS
DONNEES <- if (pasec_donnees_reelles()) "PASEC2024" else "données simulées"
ma_variable <- "___"   # la variable de VOTRE question
libelles    <- c("0" = "___", "1" = "___")   # le libellé de chaque code
domaine     <- "LECT"                      # ou "MATHS"

base_pays <- base |> dplyr::filter(PAYS == mon_pays, !is.na(.data[[ma_variable]]))
plan <- pasec_design(base_pays)            # poids final + 100 répliques JK2
# Élèves écartés faute de réponse à ma variable (à citer dans les précautions) :
sum(base$PAYS == mon_pays & is.na(base[[ma_variable]]))

# --- 1. Indicateur avec et sans pondération ----------------------------------
seuil <- PASEC$seuil[[domaine]]            # règle PASEC : strictement au-dessus
non_pondere <- base_pays |> dplyr::summarise(pct_seuil = 100 * mean(.data[[paste0(domaine, "_PV1")]] > seuil))
pondere     <- pasec_seuil(plan, domaine)
c(non_pondere = round(non_pondere$pct_seuil, 1), pondere = round(pondere$estimation, 1))
# Commentaire attendu : d'où vient l'écart entre les deux ? (J8, partie 1)

# --- 2. Tableau désagrégé -----------------------------------------------------
tableau <- pasec_seuil(plan, domaine, par = ma_variable) |>
  dplyr::mutate(groupe = unname(libelles[terme]),
         dplyr::across(c(estimation, ic_bas, ic_haut), \(x) round(x, 1))) |>
  dplyr::select(groupe, estimation, ic_bas, ic_haut)
tableau

# --- 3. L'écart et son incertitude -------------------------------------------
# Deux groupes d'un même pays : pasec_comparer() calcule l'erreur-type de la
# différence réplique par réplique (échantillons dépendants).
ecart <- pasec_comparer(plan, domaine, par = ma_variable, type = "___")   # score moyen ou % au seuil ?
ecart

# --- 4. Graphique -------------------------------------------------------------
fr <- function(x, chiffres = 1) formatC(x, format = "f", digits = chiffres, decimal.mark = ",")  # 38,5
# Le titre énonce le message ; il est écrit à partir du résultat, jamais à l'avance.
plus_haut <- tableau$groupe[which.max(tableau$estimation)]
titre <- if (any(ecart$significatif)) {
  paste0("Plus d'élèves au-dessus du seuil : ", tolower(plus_haut))
} else {
  "Pas d'écart établi entre les groupes"
}
g <- ggplot2::ggplot(tableau, ggplot2::aes(x = groupe, y = estimation)) +
  ggplot2::geom_col(width = .6, fill = "grey40") +
  ggplot2::geom_errorbar(ggplot2::aes(ymin = ___, ymax = ___), width = .15) +
  ggplot2::geom_text(ggplot2::aes(label = paste0(fr(estimation), " %"), y = ic_haut + 3)) +
  ggplot2::scale_y_continuous(limits = c(0, 100)) +
  ggplot2::labs(title = titre,
       subtitle = paste0(mon_pays, " · % d'élèves au-dessus du seuil en ",
                         if (domaine == "LECT") "lecture" else "mathématiques",
                         " · pondéré, intervalle de confiance à 95 %"),
       x = NULL, y = "% d'élèves",
       caption = if (pasec_donnees_reelles()) "Source : PASEC2024, CONFEMEN. Calculs de l'atelier." else
                  "Source : données simulées de l'atelier (à remplacer par PASEC2024).") +
  ggplot2::theme_minimal()
g
dir.create("sorties", showWarnings = FALSE)
ggplot2::___("sorties/j9_graphique.png", g, width = 16, height = 10, units = "cm", dpi = 200)

# --- 5. Interprétation (3 à 5 lignes) ----------------------------------------
# Une première phrase écrite par le code à partir des résultats, à reprendre avec vos mots.
e <- ecart[1, ]
cat(sprintf(
  "Dans %s (%s), %s %% des élèves « %s » sont au-dessus du seuil (IC à 95 %% : %s à %s), contre %s %% des élèves « %s » (%s à %s). %s\n",
  mon_pays, DONNEES,
  fr(tableau$estimation[2]), tolower(tableau$groupe[2]), fr(tableau$ic_bas[2]), fr(tableau$ic_haut[2]),
  fr(tableau$estimation[1]), tolower(tableau$groupe[1]), fr(tableau$ic_bas[1]), fr(tableau$ic_haut[1]),
  if (e$significatif) {
    sprintf("L'écart (%s points de pourcentage) est statistiquement significatif au seuil de 5 %% ; il décrit une association, pas un effet.",
            fr(abs(e$difference)))
  } else {
    sprintf("L'écart (%s points de pourcentage, p = %s) n'est pas statistiquement significatif : les données ne permettent pas d'établir une différence.",
            fr(abs(e$difference)), fr(e$p_valeur, 2))
  }))
# Si votre variable a plus de deux modalités, adaptez cette phrase (lignes du tableau).
# À ajouter avec vos mots : ce que l'écart ne dit pas (autres différences entre les
# écoles, comme le milieu ou le niveau de vie : A22, A23 à Dakar) et la précaution
# principale (élèves scolarisés ; part d'élèves écartés faute de réponse).

# --- 6. Pré-analyse d'un indice de contexte ou de moyens (script fourni) -----
# Les indices officiels du fichier PASEC2024 résument plusieurs questions : SES
# (niveau de vie du ménage, indice de CONTEXTE), ind_ressour_scolaires,
# ind_infra_scolaire, ind_equip_classe (MOYENS de l'école ou de la classe).
# Exécutez cette partie telle quelle, puis répondez aux questions en commentaire.

# 6a. Décrire les indices : niveau où ils varient, moyenne, part de manquants
indices <- c("SES", "ind_ressour_scolaires", "ind_infra_scolaire", "ind_equip_classe")
pasec_decrire_indices(base_pays, indices) |>
  dplyr::mutate(dplyr::across(dplyr::where(is.numeric), \(x) round(x, 1)))
# Un indice « École ou classe » a la même valeur pour tous les élèves d'une école :
# l'échantillon compte alors une soixantaine d'écoles par pays, pas 1 200 élèves.

# 6b. Indice de contexte : % au-dessus du seuil par quintile national de SES
# (méthode PASEC : 5 versions bruitées de l'indice, une par valeur plausible).
quintiles <- pasec_par_quantile_ses(base_pays, domaine, var = "___", n = ___,
                                    type = "seuil", par = NULL) |>
  dplyr::mutate(dplyr::across(c(estimation, ic_bas, ic_haut), \(x) round(x, 1)))
quintiles
g_ses <- quintiles |>
  dplyr::filter(terme != "Q5 - Q1") |>
  ggplot2::ggplot(ggplot2::aes(x = terme, y = estimation)) +
  ggplot2::geom_col(width = .6, fill = "grey40") +
  ggplot2::geom_errorbar(ggplot2::aes(ymin = ic_bas, ymax = ic_haut), width = .15) +
  ggplot2::labs(title = "% d'élèves au-dessus du seuil selon le niveau de vie des familles",
                subtitle = paste0(mon_pays, " · quintiles nationaux de l'indice SES · IC à 95 %"),
                x = NULL, y = "% d'élèves",
                caption = if (pasec_donnees_reelles()) "Source : PASEC2024, CONFEMEN. Calculs de l'atelier." else
                  "Source : données simulées de l'atelier (à remplacer par PASEC2024).") +
  ggplot2::theme_minimal()
g_ses

# 6c. Indice de moyens : écart de score associé à un écart-type de l'indice des
# ressources de l'école, brut puis à niveau de vie égal (même échantillon).
base_pays$ressources_std <- pasec_standardiser(base_pays$ind_ressour_scolaires, base_pays$rwgt0)
plan_ind <- pasec_design(base_pays)
moyens <- pasec_ecart_brut_controle(plan_ind, domaine, "ressources_std", controles = "___")   # à niveau de vie égal
moyens
# Lecture : « un écart-type de ressources en plus est associé à [estimation_brut]
# points de score ; à niveau de vie égal, à [estimation_controle] points ». Indice
# d'école : peu d'écoles, et ce n'est pas l'effet des ressources.

# Questions (réponses en commentaire, 2 lignes) :
#  - L'écart Q5 - Q1 est-il significatif ? Que suggère-t-il pour votre question ?
#  - L'écart lié aux ressources se réduit-il à niveau de vie égal ? Pourquoi est-ce
#    une association et non un effet ?

# =============================================================================
# À VOUS (45 min environ) : votre script du jalon 3
# -----------------------------------------------------------------------------
# a. Enregistrez ce fichier sous J3_PAYS_NOM.R (Fichier > Enregistrer sous).
# b. En tête : votre nom, votre pays, votre question en une phrase, la date.
# c. Remplacez mon_pays, ma_variable, libelles et domaine par les vôtres. Si votre
#    variable n'est pas dans la base analytique, recodez-la comme au J6 (codes 6 et
#    9, filtre) dans une section 0, et justifiez vos choix en commentaire.
# d. Partie 6 : gardez l'indice le plus utile à votre question (SES pour le contexte
#    familial ; un indice ind_* pour les moyens de l'école) et répondez aux questions.
# e. Réécrivez l'interprétation (partie 5) en 3 à 5 lignes, avec vos mots.
# f. Session > Restart R, puis exécutez tout le script (Ctrl + Maj + Entrée) : il doit
#    tourner sans erreur. Déposez-le avant la fin de la journée.
# =============================================================================

# Votre code :




# --- À retenir ----------------------------------------------------------------
# * Ce script est la première analyse de votre note (jalon 3) : il sera repris à Dakar.
# * Un graphique = un message, avec son incertitude et sa source ; le titre vient du résultat.
# * Un indice d'école se lit avec prudence : peu d'écoles, et une association, pas un effet.
