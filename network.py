import pickle
import networkx as nx
from matplotlib import pyplot as plt
from datetime import datetime

class Network:
    def __init__(self):
        self.computers = nx.Graph()

    def add_computer(self, computer):
        self.computers.add_node(computer)
        self._log_action(f"Added computer {computer.ip}")

    def add_link(self, computer1, computer2, time):
        self.computers.add_edge(computer1, computer2, time=time)
        self._log_action(f"Added link between {computer1.ip} and {computer2.ip}")

    def remove_link(self, computer1, computer2):
        try:
            self.computers.remove_edge(computer1, computer2)
            self._log_action(f"Removed link between {computer1.ip} and {computer2.ip}")
        except nx.NetworkXError:
            pass

    def remove_server(self, computer):
        if computer in self.computers:
            self.computers.remove_node(computer)
            self._log_action(f"Removed server {computer.ip}")

    def _log_action(self, action):
        with open("network_log.txt", "a") as log_file:
            log_file.write(f"{datetime.now()}: {action}\n")

    def save_network(self, filename):
        with open(filename, 'wb') as f:
            pickle.dump(self.computers, f)
        self._log_action(f"Network saved to {filename}")

    def load_network(self, filename):
        with open(filename, 'rb') as f:
            self.computers = pickle.load(f)
        self._log_action(f"Network loaded from {filename}")

    def display_network(self):
        nx.draw(self.computers, with_labels=True)
        plt.show()