import heapq

import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()
G.add_edge('A', 'B', weight=7)
G.add_edge('A', 'C', weight=6)
G.add_edge('B', 'C', weight=5)
G.add_edge('B', 'D', weight=3)
G.add_edge('C', 'D', weight=4)
G.add_edge('C', 'E', weight=2)

pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=700)
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
plt.title("Graph Visualization")

def dijkstra(graph, start):
    # Initialize distances and priority queue
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    priority_queue = [(0, start)]
    
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        
        # If the distance is greater than the recorded distance, skip
        if current_distance > distances[current_node]:
            continue
        
        for neighbor, weight in graph[current_node].items():
            print(current_distance, current_node, neighbor, weight)  # Debugging output
            distance = current_distance + weight["weight"]
            
            # If a shorter path is found
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return distances



    
if __name__ == "__main__":
    # Run Dijkstra's algorithm
    distances = dijkstra(G, 'E')
    print("Shortest distances from node E:")
    for node, distance in distances.items():
        print(f"{node}: {distance}")
        
    plt.show()