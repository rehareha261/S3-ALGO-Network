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

    def remove_computer(self, computer):
        try:
            self.computers.remove_node(computer)
        except nx.NetworkXError as e:
            print(f"Error removing computer: {e}")

    def resolve_domain_in_network(self, domain_name):
        for computer in self.computers.nodes:
            if hasattr(computer, 'resolve_domain'):
                ip = computer.resolve_domain(domain_name)
                if ip:
                    print(f"Domain {domain_name} resolved to {ip} using {computer.name}")
                    return ip
        print(f"Failed to resolve domain {domain_name} in the network.")
        return None

    def visualize_network(self):
        nx.draw(self.computers, with_labels=True)
        plt.show()