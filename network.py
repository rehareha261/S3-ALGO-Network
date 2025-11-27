import networkx as nx
import numpy as np
from computer import Computer

class Network:
    def __init__(self):
        self.graph = nx.Graph()

    def add_computer(self, computer: Computer):
        self.graph.add_node(computer)

    def add_connection(self, computer1: Computer, computer2: Computer, weight=1):
        self.graph.add_edge(computer1, computer2, weight=weight)

    def total_servers(self):
        return len([node for node in self.graph.nodes if isinstance(node, Computer) and node.computer_type == 'server'])

    def total_connections(self):
        return self.graph.number_of_edges()

    def most_connected_server(self):
        max_connections = -1
        most_connected = None
        for node in self.graph.nodes:
            if isinstance(node, Computer) and node.computer_type == 'server':
                degree = self.graph.degree(node)
                if degree > max_connections:
                    max_connections = degree
                    most_connected = node
        return most_connected.ip if most_connected else "No servers found"

    def average_travel_time(self):
        # For demonstration purposes, weight is used as travel time
        times = nx.get_edge_attributes(self.graph, 'weight').values()
        return np.mean(list(times)) if times else 0

    def display_network_statistics(self):
        print("Total Servers:", self.total_servers())
        print("Total Connections:", self.total_connections())
        print("Most Connected Server:", self.most_connected_server())
        print("Average Travel Time:", self.average_travel_time())