import pickle
import logging
from datetime import datetime
import networkx as nx
from matplotlib import pyplot as plt

# Configure the logger
logging.basicConfig(
    filename='network_changes.log',
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
)

class Network:
    def __init__(self):
        self.computers = nx.Graph()

    def log_action(self, action):
        """Logs an action with a timestamp to a file."""
        logging.info(action)

    def add_computer(self, computer):
        self.computers.add_node(computer)
        self.log_action(f"Added computer: {computer}")

    def add_link(self, computer1, computer2, time):
        self.computers.add_edge(computer1, computer2, time=time)
        self.log_action(f"Added link between {computer1} and {computer2} with time {time}")

    def remove_link(self, computer1, computer2):
        try:
            self.computers.remove_edge(computer1, computer2)
            self.log_action(f"Removed link between {computer1} and {computer2}")
        except nx.NetworkXError as e:
            self.log_action(f"Failed to remove link: {e}")
            raise

    # Method that logs a test message to confirm everything is working as expected
    def test_logging(self):
        self.log_action("Test logging message")