# Soutenance de MarketPulse · G04 / T04

## Lancement

Depuis la racine du dépôt avec l'environnement Python activé, lancer le dashboard
puis ouvrir le port 8050. Pour l'installation, voir le [guide](REPRODUCIBILITY.md).

```bash
python src/dashboard.py
```

Pour démarrer directement sur Tesla et Berkshire avec un an d'historique Yahoo,
utiliser la commande suivante à la place.

```bash
python src/dashboard.py --provider yahoo --view growth-value --period 1y
```

## Passage de Riyad · 90 secondes

**0–20 s.** « On commence par le cas commun du cours. Apple a progressé de 6,48 %
contre 2,15 % pour le S&P 500 sur l'échantillon pédagogique. L'écart de 4,33
points correspond à la différence des deux performances. Les deux courbes
partent de 100 pour rendre leurs trajectoires comparables. »

**20–45 s.** Choisir **Growth vs Value · Yahoo**, **1Y**, puis **Load comparison**.
« On compare maintenant Tesla, Berkshire Hathaway et le même indice. Chaque
courbe utilise les mêmes séances, du premier au dernier cours commun.
Si Berkshire n'a pas de cours un jour donné, on retire cette date pour les
trois valeurs. » Lire les dates chargées et les écarts des deux actions.
Ces deux entreprises illustrent des styles différents sans représenter à elles
seules toutes les actions de croissance et de valeur.

**45–70 s.** Cliquer sur **Drawdown**, puis sur **Daily return**. « Le drawdown
mesure la perte depuis le dernier sommet. Si le cours passe de 120 à 90,
il a perdu 25 %. La volatilité mesure la dispersion des rendements. Une action
qui finit en hausse peut donc avoir subi une forte baisse en chemin. »

**70–90 s.** « Le bouton de chargement appelle la fonction commune de
`main.py`. Dash conserve le résultat dans `dcc.Store`. Changer le thème ou
le graphique réutilise ces données. GitHub Actions contrôle le format avec
Ruff puis relance les tests sur une machine Linux. » Montrer la
[PR nº 11](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/11)
et l'onglet Checks.

## Vérifications avant l'oral

```bash
python src/main.py --provider yahoo --view growth-value --period 1y
python -m ruff check .
python -m ruff format --check .
bash scripts/run_tests.sh
python scripts/check_evidence.py --student Riyadeloula23
```

En cas d'indisponibilité de Yahoo, revenir à **Apple · Sample** puis cliquer
sur **Load comparison**. La [capture Yahoo datée](validation/growth-value.png)
illustre une exécution antérieure. Le mode APPROVED_SAMPLE n'est pas un accès
Bloomberg en direct.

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
| Pourquoi multiplier par √252 ? | On annualise l'écart-type des rendements journaliers en supposant environ 252 séances et des rendements non corrélés. |
| Que se passe-t-il avec seulement deux cours ? | Un rendement est disponible. L'écart-type d'échantillon est indéfini, le dashboard affiche N/A. |

## Modification simple à préparer

Changer un libellé de présentation, expliquer une formule, ou ajouter un test
pour une donnée invalide. Savoir montrer `git diff` et exécuter la validation.

## Avant de rendre

Suivre [le contrat officiel](04_CHECKPOINTS_AND_EVIDENCE.md) et
[la revue de livraison](RELEASE_REVIEW.md). Les captures de contributions
personnelles et les revues doivent correspondre à un travail réellement effectué.
