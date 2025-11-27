import random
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
            print("Link does not exist!")

    def simulate_latency(self, server_load, distance):
        base_latency = 10  # Base latency in ms
        load_factor = server_load * 5  # Increase latency based on server load
        distance_factor = distance * 0.1  # Increase latency based on distance (km)
        simulated_latency = base_latency + load_factor + distance_factor
        simulated_latency += random.uniform(-5, 5)  # Add some randomness
        return max(0, simulated_latency)

    def measure_latency(self, computer1, computer2):
        try:
            latency = nx.shortest_path_length(self.computers, source=computer1, target=computer2, weight='time')
            return latency
        except nx.NetworkXNoPath:
            return None