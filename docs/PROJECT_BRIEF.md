# Cahier des charges · MarketPulse G04 / T04

## Question étudiée

Sur une même période, Tesla et Berkshire Hathaway ont-elles fait mieux que
le S&P 500 et à quel niveau de risque ? La vue « Growth vs Value » étudie
deux entreprises représentatives choisies par le groupe. Elle ne permet pas
de généraliser le résultat à deux styles d'investissement entiers.

Le parcours commun du cours reste la comparaison Apple / S&P 500 sur un
mois de données quotidiennes. L'étude à trois séries est une extension.

## Données et traitement

| Vue | Instruments | Source | Périodes |
|---|---|---|---|
| Apple · Sample | AAPL, SP500 | APPROVED_SAMPLE | 1 mois |
| Apple · Yahoo | AAPL, ^GSPC | Yahoo Finance | 1, 3 ou 6 mois, 1 ou 5 ans |
| Growth vs Value · Yahoo | TSLA, BRK-B, ^GSPC | Yahoo Finance | 1, 3 ou 6 mois, 1 ou 5 ans |

Les fournisseurs normalisent les champs `date, ticker, open, high, low, close,
volume`. Le symbole Yahoo `^GSPC` devient `SP500`. Chaque instrument conserve
ses prix de clôture sans réinvestissement des dividendes. Les séries sont
triées et limitées à l'intersection des dates, sans remplissage artificiel.

## Critères de recette

| Vérification | Résultat attendu |
|---|---|
| Lancer le mode pédagogique sans réseau | 21 séances, Apple +6,48 %, S&P 500 +2,15 %, écart +4,33 points |
| Charger les trois actifs sur un an | Trois courbes, mêmes dates de début et de fin, base 100 au premier cours commun |
| Comparer les risques | Volatilité annualisée et perte maximale depuis un sommet pour chaque actif |
| Explorer les variations | Cumul, rendement journalier et drawdown avec survol, zoom et légende interactive |
| Changer de thème ou de graphique | Aucune nouvelle demande à Yahoo |
| Perdre une des trois séries | Message d'erreur visible et retrait des résultats périmés |
| Contrôler une modification | Ruff, vérification des dépendances et tests hors ligne dans GitHub Actions |

## Organisation proposée

| Responsable | Périmètre à vérifier |
|---|---|
| Riyad | Dashboard Dash et Plotly, sélection des périodes, contrôles Ruff et GitHub Actions |
| Armand | Données, alignement, indicateurs, validation des calculs financiers |
| Jaafar | Documentation, lancement Linux, installation et cas de données manquantes |
| Groupe | Revue des changements, démonstration et validation des justificatifs individuels |

Cette répartition sert à la coordination. Les contributions réalisées sont
traçables dans [TEAM.md](../TEAM.md), les commits et les pull requests.
Voir le [guide de soutenance](DEMO_GUIDE.md) et
[l'état des justificatifs](../evidence/STATUS.md).
