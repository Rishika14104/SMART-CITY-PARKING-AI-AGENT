import networkx as nx

def create_city_graph():
    G = nx.Graph()
    
    roads = [
        ("A", "B", 5),
        ("B", "C", 7),
        ("A", "D", 9),
        ("D", "C", 3),
        ("C", "E", 4),
        ("D", "E", 6)
    ]
    
    for road in roads:
        G.add_edge(road[0], road[1], weight=road[2])
    
    return G

def find_best_route(source, destination):
    G = create_city_graph()
    path = nx.shortest_path(G, source, destination, weight='weight')
    distance = nx.shortest_path_length(G, source, destination, weight='weight')
    return path, distance
