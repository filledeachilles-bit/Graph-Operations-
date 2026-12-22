class Graph:

    def __init__(self):
        self.nodes = set()
        self.edges = {}

    def add_nodes(self, node):
        self.nodes.add(node)

    def add_edge(self, node1, node2 , weight = 1):
        if node1 not in self.nodes:
            self.nodes.add(node1)
        if node2 not in self.nodes :
            self.nodes.add(node2)
            
        if node1 not in self.edges:
            self.edges[node1] = set()
        self.edges[node1].add((node2, weight))
        
        if node2 not in self.edges:
            self.edges[node2] = set()
        self.edges[node2].add((node1, weight))

    def get_nodes(self):
        return self.nodes
        
    def get_edges(self):
        return self.edges 
        
    def __repr__(self):
        return str(self.nodes) + " -> " + str(self.edges) 
        
graph = Graph()

graph.add_nodes("Nath")
graph.add_nodes("Anjel")
graph.add_nodes("Mondal")
graph.add_nodes("Adwitiya")
graph.add_nodes("Picchi")

graph.add_edge("Nath", "Anjel")
graph.add_edge("Nath", "Mondal")
graph.add_edge("Nath", "Adwitiya")
graph.add_edge("Nath", "Picchi")
graph.add_edge("Anjel", "Mondal")
graph.add_edge("Anjel", "Adwitiya")
graph.add_edge("Anjel", "Picchi")
graph.add_edge("Mondal", "Adwitiya")
graph.add_edge("Mondal", "Picchi")
graph.add_edge("Adwitiya", "Picchi")

print("PANCHFORON") # My Friend group
print(graph)
        

