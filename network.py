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

    def draw_network(self):
        nx.draw(self.computers, with_labels=True)
        plt.show()

    def export_graph_as_image(self, filepath='network_graph.png', file_format='PNG'):
        """
        Exporte la visualisation du graphe actuel dans un fichier image.

        :param filepath: Chemin du fichier où sauvegarder l'image
        :param file_format: Format de l'image ('PNG', 'JPG', etc.)
        """
        nx.draw(self.computers, with_labels=True)
        plt.savefig(filepath, format=file_format)
        print(f"Graph exported successfully as {filepath}")