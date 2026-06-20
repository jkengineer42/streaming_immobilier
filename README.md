# Projet de simulation et visualisation de graphe en streaming

## Présentation du projet

Ce projet simule un flux d'événements inspiré d'une plateforme de petites annonces. Des utilisateurs interagissent avec des produits proposés par des vendeurs. Les événements générés sont ensuite traités avec Spark Structured Streaming afin de construire un graphe représentant les relations entre les utilisateurs, les produits et les vendeurs.

Le projet produit ensuite plusieurs fichiers de sortie, notamment les sommets du graphe, les relations entre ces sommets, les degrés des nœuds et des statistiques par fenêtre temporelle. Ces données peuvent être visualisées avec un dashboard Python basé sur NetworkX et Matplotlib.

## Objectif

L'objectif principal est de montrer comment transformer des événements générés en continu en un graphe exploitable et visualisable.

Le projet permet notamment de :

- générer automatiquement des événements au format JSON ;
- lire ces événements en streaming avec Spark ;
- créer des sommets représentant les utilisateurs, les produits et les vendeurs ;
- créer des relations entre ces entités ;
- calculer des informations sur le graphe, comme les degrés des nœuds ;
- exporter les résultats dans des fichiers CSV ;
- afficher le graphe dans une interface visuelle simple.

## Structure du projet

```text
.
├── generator.py
├── graph_streaming.py
├── dashboard.py
├── dashboard_live.py
├── events/
└── output/
    ├── vertices/
    ├── edges/
    ├── degrees/
    └── windows/
```

## Description des fichiers

### `generator.py`

Ce fichier génère en continu des événements au format JSON. Chaque événement contient plusieurs informations :

- un timestamp ;
- un identifiant utilisateur ;
- une ville utilisateur ;
- un identifiant produit ;
- une catégorie de produit ;
- un identifiant vendeur ;
- un type d'action ;
- un prix.

Les événements sont écrits dans le dossier `events/`, à raison d'un événement toutes les secondes.

### `graph_streaming.py`

Ce fichier est le cœur du traitement en streaming. Il utilise Spark Structured Streaming pour lire les fichiers JSON générés dans le dossier `events/`.

Il définit d'abord le schéma des événements, puis transforme les données reçues afin de créer un graphe avec GraphFrames.

Les sommets du graphe sont composés de trois types d'entités :

- `USER` pour les utilisateurs ;
- `PRODUCT` pour les produits ;
- `SELLER` pour les vendeurs.

Les relations du graphe sont créées de deux manières :

- une relation entre un utilisateur et un produit, selon l'action réalisée ;
- une relation `PROPOSE` entre un vendeur et un produit.

Le fichier calcule aussi les degrés des nœuds et des statistiques d'actions par fenêtres de 30 secondes.

Les résultats sont exportés dans le dossier `output/` :

- `output/vertices` pour les sommets ;
- `output/edges` pour les relations ;
- `output/degrees` pour les degrés ;
- `output/windows` pour les statistiques temporelles.

### `dashboard.py`

Ce fichier permet d'afficher le graphe à partir des fichiers CSV générés par `graph_streaming.py`.

Il lit les données présentes dans :

- `output/vertices` ;
- `output/edges`.

Ensuite, il construit un graphe orienté avec NetworkX et l'affiche avec Matplotlib. Le graphique est actualisé toutes les 5 secondes.

Si les données ne sont pas encore disponibles, le programme affiche un message d'attente et continue de vérifier régulièrement.

### `dashboard_live.py`

Ce fichier est une version plus dynamique du dashboard. Contrairement à `dashboard.py`, il conserve le graphe en mémoire et ajoute progressivement les nouveaux sommets et les nouvelles relations.

Il affiche également un titre indiquant le nombre actuel de nœuds et de relations dans le graphe.

## Fonctionnement général

Le fonctionnement du projet se fait en trois grandes étapes.

### 1. Génération des événements

Le fichier `generator.py` crée des événements simulés et les enregistre dans le dossier `events/`.

Exemple d'événement généré :

```json
{
  "timestamp": "2026-06-20T12:00:00.000000",
  "user_id": "usr_12",
  "user_city": "Paris",
  "product_id": "prod_8",
  "product_cat": "Informatique",
  "seller_id": "sel_9",
  "action_type": "ACHAT",
  "price": 350.75
}
```

### 2. Traitement Spark et création du graphe

Le fichier `graph_streaming.py` lit les événements, les transforme en sommets et en arêtes, puis construit un GraphFrame.

Les utilisateurs, les produits et les vendeurs deviennent des nœuds du graphe. Les actions entre utilisateurs et produits deviennent des relations.

### 3. Visualisation du graphe

Les fichiers `dashboard.py` ou `dashboard_live.py` permettent d'afficher le graphe généré. Les nœuds représentent les entités, tandis que les liens représentent les interactions.

Le rendu final est une fenêtre graphique qui montre les connexions entre utilisateurs, produits et vendeurs.

## Installation des dépendances

Le projet utilise plusieurs bibliothèques Python :

```bash
pip install pandas networkx matplotlib pyspark
```

Le fichier `graph_streaming.py` utilise également GraphFrames. GraphFrames doit être installé et configuré avec Spark pour que l'import suivant fonctionne :

```python
from graphframes import GraphFrame
```

## Préparation des dossiers

Avant de lancer le projet, il faut créer les dossiers nécessaires :

```bash
mkdir -p events output/vertices output/edges output/degrees output/windows
```

## Lancement du projet

Il faut lancer les scripts dans des terminaux séparés.

### 1. Lancer le générateur d'événements

```bash
python generator.py
```

Ce script commence à créer des fichiers JSON dans le dossier `events/`.

### 2. Lancer le traitement en streaming

```bash
python graph_streaming.py
```

Ce script lit les événements, construit le graphe et exporte les résultats dans le dossier `output/`.

### 3. Lancer le dashboard

Pour lancer le dashboard simple :

```bash
python dashboard.py
```

Ou pour lancer la version dynamique :

```bash
python dashboard_live.py
```

## Résultat attendu

Le projet permet d'obtenir une visualisation graphique des relations entre les différentes entités.

Dans le graphe :

- les utilisateurs sont reliés aux produits selon leurs actions ;
- les vendeurs sont reliés aux produits qu'ils proposent ;
- les produits servent de points de connexion entre utilisateurs et vendeurs.

Le dashboard permet donc de comprendre visuellement les interactions générées par la simulation.

## Données exportées

Le traitement Spark exporte plusieurs types de résultats.

### Sommets

Dossier :

```text
output/vertices
```

Colonnes principales :

- `id` ;
- `type`.

### Relations

Dossier :

```text
output/edges
```

Colonnes principales :

- `src` ;
- `dst` ;
- `relationship`.

### Degrés

Dossier :

```text
output/degrees
```

Ce dossier contient le degré des nœuds du graphe.

### Statistiques temporelles

Dossier :

```text
output/windows
```

Ce dossier contient le nombre d'actions par type d'action sur des fenêtres de 30 secondes.

## Exemple d'interprétation

Si un utilisateur `usr_10` réalise une action `ACHAT` sur le produit `prod_5`, alors le graphe contient une relation entre `usr_10` et `prod_5`.

Si le vendeur `sel_6` propose ce même produit, alors une autre relation est créée entre `sel_6` et `prod_5` avec le type `PROPOSE`.

Cela permet de représenter les interactions commerciales sous forme de réseau.

## Limites actuelles

Le projet est une simulation. Les événements ne proviennent pas d'une vraie plateforme, mais sont générés aléatoirement.

Le dashboard lit les fichiers CSV exportés par Spark. Il dépend donc de la bonne création des fichiers dans le dossier `output/`.

Le fichier `dashboard.py` recharge le graphe à partir des fichiers disponibles, tandis que `dashboard_live.py` conserve les éléments déjà ajoutés en mémoire.

## Conclusion

Ce projet montre comment créer un pipeline simple de données en streaming : génération d'événements, traitement avec Spark, construction d'un graphe avec GraphFrames et visualisation avec NetworkX et Matplotlib.

Il permet de mieux comprendre comment des données d'interaction peuvent être transformées en réseau visuel afin d'analyser les liens entre utilisateurs, produits et vendeurs.
