import networkx as nx
import matplotlib.pyplot as plt
import random
import math

# 1. Random Graph Generation (parameterized + reproducible)

def generate_points(n=15, area_size=100, seed=42):
    """Generate n random (x, y) coordinates within [0, area_size]²."""
    random.seed(seed)
    return {i: (random.uniform(0, area_size), random.uniform(0, area_size)) for i in range(n)}

def create_graph(points):
    """Create a fully connected graph (complete graph) with Euclidean distances."""
    G = nx.complete_graph(len(points))
    for i in G.nodes():
        for j in G.nodes():
            if i != j:
                xi, yi = points[i]
                xj, yj = points[j]
                G[i][j]['weight'] = math.dist((xi, yi), (xj, yj))
    return G

# 2. Nearest Neighbor Heuristic Implementation

def nearest_neighbor(G, start=0):
    """Return a TSP tour using the nearest neighbor heuristic."""
    unvisited = set(G.nodes())
    tour = [start]
    current = start
    unvisited.remove(start)

    while unvisited:
        # find the nearest unvisited node
        next_city = min(unvisited, key=lambda x: G[current][x]['weight'])
        tour.append(next_city)
        unvisited.remove(next_city)
        current = next_city

    tour.append(start)  # return to start
    return tour

def calculate_tour_length(G, tour):
    """Compute the total distance of a tour."""
    return sum(G[tour[i]][tour[i + 1]]['weight'] for i in range(len(tour) - 1))

# 3. Visualization

def plot_tour(G, points, tour):
    """Visualize the points and the TSP tour."""
    pos = points
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, node_color='lightblue', node_size=500, with_labels=True)

    # highlight the path
    path_edges = list(zip(tour, tour[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=2)

    # mark the start node in green
    nx.draw_networkx_nodes(G, pos, nodelist=[tour[0]], node_color='lime', node_size=600)

    plt.title("TSP using Nearest Neighbor Heuristic")
    plt.tight_layout()
    plt.show()

# 4. Main Execution

if __name__ == "__main__":
    # parameters
    N_POINTS = 15
    AREA_SIZE = 100
    SEED = 42

    # generate and solve
    points = generate_points(N_POINTS, AREA_SIZE, SEED)
    G = create_graph(points)
    tour = nearest_neighbor(G, start=0)
    total_distance = calculate_tour_length(G, tour)

    # print results
    print("Nearest Neighbor Tour:", tour)
    print(f"Total Tour Distance: {total_distance:.2f}")

    # visualize
    plot_tour(G, points, tour)
