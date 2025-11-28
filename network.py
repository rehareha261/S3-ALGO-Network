import pickle
import networkx as nx
from matplotlib import pyplot as plt
from datetime import datetime

class Network:
    def __init__(self):
        self.computers = nx.Graph()
        self.dns_cache = {}

    def add_computer(self, computer):
        self.computers.add_node(computer)
        self.log_action(f"Added computer: {computer}")

    def add_link(self, computer1, computer2, time):
        self.computers.add_edge(computer1, computer2, time=time)
        self.log_action(f"Added link between {computer1} and {computer2}")

    def remove_link(self, computer1, computer2):
        try:
            self.computers.remove_edge(computer1, computer2)
            self.log_action(f"Removed link between {computer1} and {computer2}")
        except nx.NetworkXError as e:
            print(f"Error removing link: {e}")

    def add_dns_entry(self, domain, ip_address):
        self.dns_cache[domain] = ip_address
        self.log_action(f"Added DNS entry: {domain} -> {ip_address}")

    def get_dns_entry(self, domain):
        return self.dns_cache.get(domain, None)

    def log_action(self, action):
        with open("network_log.txt", "a") as log_file:
            log_file.write(f"{datetime.now()} - {action}\n")