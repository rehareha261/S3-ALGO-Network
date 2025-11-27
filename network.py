import pickle
import logging
import networkx as nx
from matplotlib import pyplot as plt

# Configurer le logger
logging.basicConfig(filename='network_operations.log', level=logging.INFO, 
                    format='%(asctime)s - %(message)s')

class Network:
    def __init__(self):
        self.computers = nx.Graph()

    def add_computer(self, computer):
        self.computers.add_node(computer)
        logging.info(f"Computer {computer.name} (IP: {computer.ip}) added to network")

    def add_link(self, computer1, computer2, time):
        self.computers.add_edge(computer1, computer2, time=time)
        logging.info(f"Link added between {computer1.name} and {computer2.name}")

    def remove_link(self, computer1, computer2):
        try:
            self.computers.remove_edge(computer1, computer2)
            logging.info(f"Link removed between {computer1.name} and {computer2.name}")
        except nx.NetworkXError:
            logging.error(f"Failed to remove link between {computer1.name} and {computer2.name}")

    def remove_computer(self, computer):
        if computer in self.computers:
            self.computers.remove_node(computer)
            logging.info(f"Computer {computer.name} (IP: {computer.ip}) removed from network")
        else:
            logging.error(f"Attempted to remove nonexistent computer {computer.name} (IP: {computer.ip})")