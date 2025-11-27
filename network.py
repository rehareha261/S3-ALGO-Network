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
        except nx.NetworkXError:
            print("Link does not exist between these computers.")

    def calculate_hops(self, computer1, computer2):
        """
        Calcule le nombre de sauts (hops) entre deux serveurs du réseau.
        :param computer1: premier serveur
        :param computer2: second serveur
        :return: nombre de sauts ou None s'il n'y a pas de chemin
        """
        try:
            # Calculate the shortest path in terms of hops
            path = nx.shortest_path(self.computers, source=computer1, target=computer2)
            # Subtracting two to exclude the source and target from the hop count
            return len(path) - 2
        except nx.NetworkXNoPath:
            print("No path exists between the specified computers.")
            return None