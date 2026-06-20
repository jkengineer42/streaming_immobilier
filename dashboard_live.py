import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os
import time

plt.ion()

vertices_file = "output/vertices"
edges_file = "output/edges"

G = nx.DiGraph()

while True:

    try:

        vertex_files = [
            f for f in os.listdir(vertices_file)
            if f.startswith("part")
        ]

        edge_files = [
            f for f in os.listdir(edges_file)
            if f.startswith("part")
        ]

        if len(vertex_files) == 0 or len(edge_files) == 0:
            print("En attente des données...")
            time.sleep(5)
            continue

        vertex_csv = vertex_files[0]
        edge_csv = edge_files[0]

        vertices = pd.read_csv(
            os.path.join(vertices_file, vertex_csv)
        )

        edges = pd.read_csv(
            os.path.join(edges_file, edge_csv)
        )

        # Ajout progressif des sommets
        for _, row in vertices.iterrows():

            if row["id"] not in G:

                G.add_node(
                    row["id"],
                    node_type=row["type"]
                )

        # Ajout progressif des arêtes
        for _, row in edges.iterrows():

            if not G.has_edge(
                row["src"],
                row["dst"]
            ):

                G.add_edge(
                    row["src"],
                    row["dst"]
                )

        plt.clf()

        pos = nx.spring_layout(
            G,
            seed=42
        )

        nx.draw(
            G,
            pos,
            with_labels=True,
            node_size=500
        )

        plt.title(
            f"Graphe dynamique - {len(G.nodes())} noeuds / {len(G.edges())} relations"
        )

        plt.pause(5)

    except Exception as e:

        print(e)
        time.sleep(5)