import networkx as nx

def build_graph(data):
    G = nx.DiGraph()

    for e in data.get("entities", []):
        G.add_node(e)

    for r in data.get("relationships", []):
        G.add_edge(
            r["source"],
            r["target"],
            relation=r["relation"]
        )

    return G
