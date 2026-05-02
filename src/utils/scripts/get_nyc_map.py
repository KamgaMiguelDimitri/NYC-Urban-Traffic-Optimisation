import osmnx as ox
import os

# Configuration
ox.settings.timeout = 900
ox.settings.use_cache = True

output_dir = "data/map"
os.makedirs(output_dir, exist_ok=True)

try:
    print("Téléchargement de la carte (cela peut prendre quelques minutes)...")
    G = ox.graph_from_place("New York City, New York, USA", network_type="drive")
    
    # Sauvegarde pour ne plus avoir à télécharger
    ox.save_graphml(G, filepath=os.path.join(output_dir, "nyc_map.graphml"))
    print("Carte sauvegardée dans raw/nyc_map.graphml")
    
except Exception as e:
    print(f"Erreur lors du téléchargement : {e}")
