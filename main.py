from llm import get_llm
from kg_extractor import extract_kg
from graph_builder import build_graph

if __name__ == "__main__":
    text = """
    Sundar Pichai is the CEO of Google. Google is headquartered in California.
    He previously worked at McKinsey & Company.
    """

    llm = get_llm()
    print("Extracting knowledge graph here:")
    data = extract_kg(text, llm)
    print("\nExtraction result:")
    print(data)

    print("\nNow building graph here:\n")
    G = build_graph(data)
    print("Nodes:")
    print(G.nodes())
    print("\nEdges:")
    print(G.edges(data=True))

