import pickle
import logging
from datetime import datetime
import networkx as nx
from matplotlib import pyplot as plt

class Network:
    def __init__(self):
        self.computers = nx.Graph()
        self.logger = logging.getLogger('NetworkLogger')
        self.setup_logger()

    def setup_logger(self):
        handler = logging.FileHandler('network_changes.log')
        formatter = logging.Formatter('%(asctime)s - %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
        self.logger.setLevel(logging.INFO)

    def log_action(self, action_description):
        self.logger.info(action_description)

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
            self.log_action(f"Failed to remove link between {computer1} and {computer2}: {e}")

    def remove_computer(self, computer):
        try:
            self.computers.remove_node(computer)
            self.log_action(f"Removed computer: {computer}")
        except nx.NetworkXError as e:
            self.log_action(f"Failed to remove computer {computer}: {e}")

    def get_network_statistics(self):
        num_computers = len(self.computers.nodes)
        num_connections = len(self.computers.edges)
        most_connected_server = self.get_most_connected_server()
        avg_travel_time = self.get_average_travel_time()

        return {
            'Total Servers': num_computers,
            'Total Connections': num_connections,
            'Most Connected Server': most_connected_server,
            'Average Travel Time': avg_travel_time
        }

    def get_most_connected_server(self):
        if not self.computers:
            return None
        max_connections = 0
        most_connected = None
        for node in self.computers.nodes:
            connections = len(self.computers[node])
            if connections > max_connections:
                max_connections = connections
                most_connected = node
        return most_connected

    def get_average_travel_time(self):
        total_time = 0
        edge_count = 0
        for _, _, data in self.computers.edges(data=True):
            total_time += data.get('time', 0)
            edge_count += 1
        return total_time / edge_count if edge_count else 0