import pickle
import networkx as nx
import logging
from datetime import datetime
from matplotlib import pyplot as plt

# Configurer le logger pour le réseau
logging.basicConfig(filename='network_log.txt', level=logging.INFO, format='%(asctime)s - %(message)s')

class Network:
    def __init__(self):
        self.computers = nx.Graph()

    def add_computer(self, computer):
        self.computers.add_node(computer)
        logging.info(f"Added computer: {computer}")

    def add_link(self, computer1, computer2, time):
        self.computers.add_edge(computer1, computer2, time=time)
        logging.info(f"Connected {computer1} to {computer2} with time {time}")

    def remove_link(self, computer1, computer2):
        try:
            self.computers.remove_edge(computer1, computer2)
            logging.info(f"Removed link between {computer1} and {computer2}")
        except nx.NetworkXError as e:
            logging.error(f"Error removing link: {e}")

    def remove_computer(self, computer):
        """Supprime un ordinateur et toutes ses connexions du réseau."""
        try:
            self.computers.remove_node(computer)
            logging.info(f"Removed computer: {computer}")
        except nx.NetworkXError as e:
            logging.error(f"Error removing computer: {e}")