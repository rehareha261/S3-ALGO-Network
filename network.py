import pickle
from datetime import datetime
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
            print(f"No link exists between {computer1} and {computer2}")

    def get_network_statistics(self):
        total_servers = self.computers.number_of_nodes()
        total_connections = self.computers.number_of_edges()
        
        # Find the server with maximum connections
        server_most_connected = max(self.computers.degree, key=lambda x: x[1], default=(None, 0))[0]

        # Calculate average trip time (assuming 'time' as weight of each edge)
        if total_connections > 0:
            average_trip_time = sum(nx.get_edge_attributes(self.computers, 'time').values()) / total_connections
        else:
            average_trip_time = 0

        statistics = {
            "Total Servers": total_servers,
            "Total Connections": total_connections,
            "Server Most Connected": server_most_connected.name if server_most_connected else None,
            "Average Trip Time": average_trip_time
        }

        return statistics

    def log_action(self, action_description):
        """Logs an action with timestamp into a log file"""
        with open("network_actions.log", "a") as log_file:
            log_message = f"{datetime.now().isoformat()} - {action_description}\n"
            log_file.write(log_message)
            print(f"Logged action: {log_message.strip()}")