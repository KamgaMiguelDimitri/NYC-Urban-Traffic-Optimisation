# NYC-Traffic-Flow-Optimization

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![PySpark](https://img.shields.io/badge/PySpark-4.1.1-orange)](https://spark.apache.org/)
[![GeoPandas](https://img.shields.io/badge/GeoPandas-1.1.3-green)](https://geopandas.org/)
[![License](https://img.shields.io/badge/License-Unlicensed-lightgrey)](#)

## 1. Pitch

NYC-Traffic-Flow-Optimization améliore l’analyse des flux routiers new-yorkais pour réduire les temps de trajet et mieux piloter la mobilité urbaine. Le projet combine des sources de données NYC Open Data, des enquêtes de collisions, des mesures météo et un réseau routier GraphML pour produire des visualisations géospatiales et des pipelines Spark performants.

## 2. Architecture des Données

### Sources
- `data/raw/Automated_Traffic_Volume_Counts_20260430.csv` : compteurs de trafic.
- `data/raw/Motor_Vehicle_Collisions_-_Crashes_20260430.csv` : collisions et sécurité.
- `data/raw/nyc_weather_data_2022_2023.csv` : conditions météo.
- `data/raw/permitted_events.csv` : événements pouvant impacter le trafic.
- `data/maps/nyc_map.graphml` : réseau routier NYC.

### Volume
- Jeu de données de production estimé à plus de 50 Go.
- Plus de 100 millions de lignes à travers les sources historisées et les capteurs.

### Pipeline
1. Ingestion : import des CSV, GraphML et sources NYC Open Data.
2. Nettoyage : normalisation, filtrage et conversion des formats.
3. Traitement : calcul des flux et jointures multi-sources avec Spark / PySpark.
4. Stockage : sortie en formats optimisés (Parquet, GeoDataFrame, CSV nettoyé).
5. Visualisation : cartes GeoPandas, graphiques de performance et sorties cartographiques.

## 3. Stack Technique

- Traitement : Python 3.11, PySpark 4.1.1, NetworkX 3.6.1.
- Géospatial : GeoPandas 1.1.3, Shapely 2.1.2, pyproj 3.7.2.
- Stockage : Parquet optimisé, CSV source, GeoDataFrames.
- Environnement : Virtualenv dans `spark/`, activation via `spark\Scripts\Activate.ps1`.
- Dépendances : listées dans `requirements.txt`.

## 4. Installation et Quick Start

```bash
# Activer l'environnement virtuel
cd "c:\Users\user\Desktop\projet_dev_complexe\nyc-urban-traffic-optimisation"
.\spark\Scripts\Activate.ps1

# Installer les dépendances
pip install -r requirements.txt
```

### Configuration des données
- Placez les fichiers sources dans `data/raw/`.
- Vérifiez que le réseau routier est présent dans `data/maps/nyc_map.graphml`.
- Si nécessaire, lancez les scripts de téléchargement présents à la racine pour obtenir les données manquantes.

### Lancement rapide
```bash
python src/analytics/map_visualization.py
```

## 5. Analyses et Résultats

- Visualisations géospatiales : génération de cartes routières NYC via GeoPandas et Shapely.
- Résultats produits : `output/map_geopandas.png`, `output/map_visualization.png`, `output/map_interactive.html`.
- Performance : pipeline conçu pour traiter de larges volumes en Spark, avec un focus sur la scalabilité et l'optimisation mémoire.

> Insight clé : l’analyse multi-source permet de relier trafic, météo et événements pour mieux comprendre les variations de débit en temps réel.

## 6. Structure du Projet

```text
nyc-urban-traffic-optimisation/
├── data/
│   ├── maps/nyc_map.graphml
│   ├── processed/
│   └── raw/
│       ├── Automated_Traffic_Volume_Counts_20260430.csv
│       ├── Motor_Vehicle_Collisions_-_Crashes_20260430.csv
│       ├── nyc_weather_data_2022_2023.csv
│       └── permitted_events.csv
├── notebooks/
├── output/
├── src/
│   ├── analytics/
│   │   ├── map_visualization.py
│   │   ├── traffic_analysis.py
│   │   └── weather_integration.py
│   ├── data_loading.py
│   ├── data_processing.py
│   └── streaming/
├── requirements.txt
└── readme.md
```

## 7. Gestion des données volumineuses

Les jeux de données bruts ne sont pas inclus dans le dépôt en raison des limites de taille GitHub. Les données sont gérées via des scripts de téléchargement et doivent être placées dans `data/raw/` avant exécution.

---


