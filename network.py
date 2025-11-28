import pickle
import networkx as nx
from matplotlib import pyplot as plt
from computer import Computer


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
            print(f"Error: Link between {computer1} and {computer2} does not exist.")

    def query_dns(self, source_computer, domain):
        print(f"Starting DNS query from {source_computer} for {domain}")
        for computer in nx.node_connected_component(self.computers, source_computer):
            if computer.computer_type == 'server':
                return computer.resolve(domain)
        return None