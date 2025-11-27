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
            print(f"Error removing link: {e}")

    def detect_isolated_servers(self):
        """Detect servers that are not connected to any other node in the network."""
        isolated_servers = [node for node, degree in dict(self.computers.degree()).items() if degree == 0]
        return isolated_servers

    def print_isolated_servers(self):
        """Print the list of isolated servers."""
        isolated_servers = self.detect_isolated_servers()
        if isolated_servers:
            print("Isolated servers detected:")
            for server in isolated_servers:
                print(f" - {server}")
        else:
            print("No isolated servers detected.")