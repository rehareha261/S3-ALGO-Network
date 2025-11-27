import pickle
import networkx as nx
from matplotlib import pyplot as plt

class Network:
    def __init__(self):
        self.computers = nx.Graph()
    
    def add_computer(self, computer):
        self.computers.add_node(computer)

    def add_link(self, computer1, computer2, time):
        self.computers.add_edge(computer1, computer2, time=time)

    def remove_link(self, computer1, computer2):
        try:
            self.computers.remove_edge(computer1, computer2)
        except nx.NetworkXError as e:
            print(f"Cannot remove link: {e}")

    def calculate_hops(self, start_computer, end_computer):
        try:
            shortest_path = nx.shortest_path(self.computers, source=start_computer, target=end_computer)
            num_hops = len(shortest_path) - 1  # Number of hops is edges, which is path length minus one
            return num_hops
        except nx.NetworkXNoPath:
            print("No path exists between the two computers.")
            return None