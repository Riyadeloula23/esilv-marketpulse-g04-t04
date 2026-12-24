# Guide de démonstration — MarketPulse

## Démonstration en 5 à 8 minutes

1. **Objectif, 30 secondes.** Comparer Apple au S&P 500 sur une même période.
   Une action en hausse peut tout de même sous-performer son indice.
2. **Terminal, 1 minute.** Lancer `python src/main.py`. Identifier la source,
   les dates communes, les deux rendements et la différence en points.
   Préciser qu'APPROVED_SAMPLE est un jeu pédagogique historique.
3. **Calculs, 1 minute.** Montrer `align_series`, le rendement de période
   et la normalisation en base 100 dans `analytics.py`.
4. **Dashboard, 1 à 2 minutes.** Lancer `python src/dashboard.py`.
   Montrer les trois indicateurs, le graphique, le survol, le zoom et les thèmes.
   Le changement de thème ne recharge aucune donnée.
5. **Source externe, 1 minute.** Si le réseau est disponible, sélectionner Yahoo
   puis **Load comparison**, ou lancer `python src/main.py --provider yahoo`.
   Expliquer la différence entre un téléchargement distant et un flux temps réel.
   En cas de panne, montrer l'erreur réelle.
6. **Validation et contributions, 1 minute.** Lancer les tests et montrer les
   vraies PR de chacun. Chaque membre doit expliquer sa contribution et pouvoir
   modifier une petite partie du programme.

## Questions à savoir traiter

| Question | Réponse attendue |
|---|---|
| Pourquoi les mêmes dates ? | Sinon les deux rendements ne portent pas sur la même fenêtre. |
| Pourquoi la base 100 ? | Les niveaux de prix initiaux d'une action et d'un indice sont différents. |
| Que signifie +4,33 points ? | Le rendement d'Apple dépasse celui de l'indice de 4,33 points de pourcentage. |
| Où est appelé Yahoo ? | Dans le fournisseur Yahoo, sélectionné par l'orchestrateur de `main.py`. |
| Que reçoit le dashboard ? | Le snapshot commun, sans refaire les calculs financiers. |
| Pourquoi garder un sample ? | Pour reproduire le fonctionnement sans accès Bloomberg ni dépendance réseau. |
| S'agit-il de Bloomberg LIVE ? | Non. Le mode visible est APPROVED_SAMPLE. |
| Les dividendes sont-ils inclus ? | Ce sont des rendements sur Close, pas des rendements totaux avec réinvestissement. |
| Qu'arrive-t-il si Yahoo échoue ? | Une erreur visible, sans remplacement silencieux par des données locales. |
| Pourquoi ces tests sont-ils hors ligne ? | Pour tester les comportements de façon reproductible malgré les pannes externes. |

## Modification simple à préparer

Changer un libellé de présentation, expliquer une formule, ou ajouter un test
pour une donnée invalide. Savoir montrer `git diff` et exécuter la validation.

## Avant de rendre

Suivre [le contrat officiel](04_CHECKPOINTS_AND_EVIDENCE.md) et
[la revue de livraison](RELEASE_REVIEW.md). Les captures de contributions
personnelles et les revues doivent correspondre à un travail réellement effectué.
