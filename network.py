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
            print(f"Link between {computer1} and {computer2} does not exist.")
    
    def remove_server(self, server_ip):
        """ 
        Remove a server and all its associated connections from the network.
        """
        # Find the server with the specified IP
        server_node = None
        for node in self.computers.nodes:
            if node.ip == server_ip:
                server_node = node
                break

        if server_node:
            # Remove the server and its associated edges
            self.computers.remove_node(server_node)
            print(f"Server {server_ip} and its connections have been removed.")
        else:
            print(f"Server with IP {server_ip} does not exist in the network.")