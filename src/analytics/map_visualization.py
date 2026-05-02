"""
Visualisation de cartes routières à partir de fichiers .graphml
"""

import networkx as nx
import geopandas as gpd
from shapely.geometry import Point, LineString
from shapely import wkt
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg')  # Pour Windows, force le backend

def visualize_graphml_simple(filepath, max_nodes=60000):
    """
    Visualisation simple d'un fichier GraphML (version corrigée)
    """
    print(f"📂 Chargement de {filepath}...")
    
    # Charge le graphe
    G = nx.read_graphml(filepath)
    
    print(f"✅ Graphe chargé:")
    print(f"   - Nœuds: {G.number_of_nodes():,}")
    print(f"   - Arêtes: {G.number_of_edges():,}")
    
    # Affiche les attributs disponibles
    if G.nodes:
        print(f"   - Attributs des nœuds: {list(G.nodes(data=True))[0][1].keys()}")
    if G.edges:
        print(f"   - Attributs des arêtes: {list(G.edges(data=True))[0][2].keys()}")
    
    # Visualisation basique - sans tight_layout qui pose problème
    fig, ax = plt.subplots(figsize=(14, 12))  # Crée une figure avec axes
    
    # Échantillonne si trop de nœuds
    if G.number_of_nodes() > max_nodes:
        print(f"⚠️ Graphe volumineux - affichage de {max_nodes} nœuds...")
        # Échantillonnage stratifié : prend les nœuds avec le plus de connexions
        degrees = dict(G.degree())
        top_nodes = sorted(degrees, key=degrees.get, reverse=True)[:max_nodes]
        G_sub = G.subgraph(top_nodes)
        
        # Dessine avec des paramètres adaptés
        pos = nx.spring_layout(G_sub, k=0.3, iterations=50, seed=42)
        nx.draw(G_sub, pos, 
                node_size=5, 
                node_color='blue', 
                edge_color='gray', 
                alpha=0.6,
                width=0.5,
                with_labels=False)
    else:
        pos = nx.spring_layout(G, k=0.5, iterations=50, seed=42)
        nx.draw(G, pos, 
                node_size=10, 
                node_color='blue', 
                edge_color='gray', 
                alpha=0.7,
                width=0.5,
                with_labels=False)
    
    ax.set_title(f"Réseau routier NYC - {G.number_of_nodes():,} nœuds, {G.number_of_edges():,} arêtes", 
                 fontsize=14, fontweight='bold')
    ax.axis('off')  # Cache les axes
    
    # Sauvegarde sans tight_layout
    plt.savefig('output/map_visualization.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    return G


def _extract_node_coords(G):
    coords = {}
    for node, attrs in G.nodes(data=True):
        lon = attrs.get('x') or attrs.get('lon') or attrs.get('longitude')
        lat = attrs.get('y') or attrs.get('lat') or attrs.get('latitude')
        if lon is None or lat is None:
            continue
        try:
            coords[node] = (float(lon), float(lat))
        except (TypeError, ValueError):
            continue
    return coords


def _edge_geometry(u, v, attrs, node_coords):
    raw_geom = attrs.get('geometry') or attrs.get('wkt') or attrs.get('the_geom')
    if isinstance(raw_geom, str):
        try:
            return wkt.loads(raw_geom)
        except Exception:
            pass
    if u in node_coords and v in node_coords:
        return LineString([node_coords[u], node_coords[v]])
    return None


def graph_to_geodataframes(G):
    node_coords = _extract_node_coords(G)
    if not node_coords:
        raise ValueError('Aucune coordonnée valide trouvée dans le GraphML pour construire une carte.')

    nodes = []
    for node, point in node_coords.items():
        attrs = G.nodes[node].copy()
        attrs.update({'node': node, 'geometry': Point(point)})
        nodes.append(attrs)

    edges = []
    for u, v, attrs in G.edges(data=True):
        geom = _edge_geometry(u, v, attrs, node_coords)
        if geom is None:
            continue
        edge_attrs = attrs.copy()
        edge_attrs.update({'u': u, 'v': v, 'geometry': geom})
        edges.append(edge_attrs)

    gdf_nodes = gpd.GeoDataFrame(nodes, geometry='geometry', crs='EPSG:4326')
    gdf_edges = gpd.GeoDataFrame(edges, geometry='geometry', crs='EPSG:4326')
    return gdf_nodes, gdf_edges


def visualize_graphml_geopandas(filepath, max_edges=160000, save_path='output/map_geopandas.png'):
    print(f'📂 Chargement de {filepath}...')
    G = nx.read_graphml(filepath)

    print(f'✅ Graphe chargé:')
    print(f'   - Nœuds: {G.number_of_nodes():,}')
    print(f'   - Arêtes: {G.number_of_edges():,}')

    gdf_nodes, gdf_edges = graph_to_geodataframes(G)
    print(f'   - Nœuds géospatiaux valides: {len(gdf_nodes):,}')
    print(f'   - Arêtes géométriques valides: {len(gdf_edges):,}')

    if len(gdf_edges) > max_edges:
        print(f'⚠️ Graphe volumineux - échantillonnage de {max_edges} arêtes pour l’affichage...')
        gdf_edges = gdf_edges.sample(n=max_edges, random_state=42)

    fig, ax = plt.subplots(figsize=(14, 12))
    gdf_edges.plot(ax=ax, linewidth=0.5, color='gray', alpha=0.7)
    gdf_nodes.plot(ax=ax, markersize=5, color='blue', alpha=0.6)

    bounds = gdf_nodes.total_bounds
    if len(bounds) == 4:
        minx, miny, maxx, maxy = bounds
        padx = (maxx - minx) * 0.03
        pady = (maxy - miny) * 0.03
        ax.set_xlim(minx - padx, maxx + padx)
        ax.set_ylim(miny - pady, maxy + pady)

    ax.set_title(
        f'Carte routière NYC (GeoPandas) - {len(gdf_nodes):,} nœuds, {len(gdf_edges):,} arêtes',
        fontsize=14,
        fontweight='bold'
    )
    ax.axis('off')

    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()

    return G, gdf_nodes, gdf_edges


# def analyze_graphml_streets(G):
#     """
#     Analyse les propriétés du graphe pour l'optimisation du trafic
#     """
#     print("\n" + "="*50)
#     print("📊 ANALYSE DU GRAPHE ROUTIER")
#     print("="*50)
    
#     # Connectivité
#     if nx.is_connected(G):
#         print("✅ Le graphe est connexe")
#         # Distance moyenne (si petits graphes)
#         if G.number_of_nodes() < 1000:
#             avg_shortest = nx.average_shortest_path_length(G)
#             print(f"📏 Distance moyenne entre nœuds: {avg_shortest:.2f}")
#     else:
#         print("⚠️ Le graphe n'est pas connexe - plusieurs composantes")
#         components = list(nx.connected_components(G))
#         print(f"   - {len(components)} composantes connexes")
#         print(f"   - Plus grande composante: {len(components[0])} nœuds")
    
#     # Degrés (intersections importantes)
#     degrees = dict(G.degree())
#     top_intersections = sorted(degrees.items(), key=lambda x: x[1], reverse=True)[:10]
    
#     print(f"\n🏙️ Top 10 intersections (plus de connexions):")
#     for i, (node, degree) in enumerate(top_intersections, 1):
#         print(f"   {i}. Nœud {node}: {degree} connexions")

def visualize_with_folium(G, sample_size=200):
    """
    Visualisation interactive avec Folium (carte web)
    Nécessite: pip install folium
    """
    import folium
    
    # Extrait les positions si disponibles
    # (Les attributs 'x', 'y', 'lat', 'lon' sont courants dans les GraphML)
    positions = {}
    for node, attrs in G.nodes(data=True):
        # Cherche les coordonnées (différents noms d'attributs possibles)
        lat = attrs.get('lat') or attrs.get('latitude') or attrs.get('y')
        lon = attrs.get('lon') or attrs.get('longitude') or attrs.get('x')
        
        if lat and lon:
            try:
                positions[node] = (float(lat), float(lon))
            except:
                pass
    
    if not positions:
        print("⚠️ Pas de coordonnées trouvées dans le GraphML")
        return
    
    # Centre la carte sur la moyenne des positions
    center_lat = sum(p[0] for p in positions.values()) / len(positions)
    center_lon = sum(p[1] for p in positions.values()) / len(positions)
    
    m = folium.Map(location=[center_lat, center_lon], zoom_start=12)
    
    # N'ajoute qu'un échantillon pour les performances
    import random
    sample_nodes = random.sample(list(positions.keys()), min(sample_size, len(positions)))
    
    for node in sample_nodes:
        folium.CircleMarker(
            positions[node],
            radius=2,
            color='blue',
            fill=True,
            popup=str(node)
        ).add_to(m)
    
    m.save('output/map_interactive.html')
    print("✅ Carte interactive sauvegardée: output/map_interactive.html")
    return m

if __name__ == "__main__":
    # Remplace par le chemin de ton fichier .graphml
    graphml_file = "data/maps/nyc_map.graphml"  # 👈 CHANGE ICI
    
    # Visualisation cartographique via GeoPandas + Shapely
    G, gdf_nodes, gdf_edges = visualize_graphml_geopandas(graphml_file)
    
    # Analyse
    # analyze_graphml_streets(G)
    
    # Visualisation interactive (optionnel)
    visualize_with_folium(G)