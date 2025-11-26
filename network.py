import os
import logging
from datetime import datetime

class Network:
    def __init__(self):
        self.computers = []
        self.connections = {}
        self.setup_logging()

    def setup_logging(self):
        logging.basicConfig(level=logging.INFO, filename='network_log.txt',
                            filemode='a', format='%(asctime)s - %(message)s')
    
    def log_action(self, action):
        logging.info(action)

    def add_computer(self, computer):
        self.computers.append(computer)
        self.log_action(f"Added computer: {computer}")

    def remove_computer(self, computer):
        if computer in self.computers:
            self.computers.remove(computer)
            self.log_action(f"Removed computer: {computer}")

    def connect(self, comp1, comp2):
        if comp1 in self.computers and comp2 in self.computers:
            self.connections.setdefault(comp1, []).append(comp2)
            self.log_action(f"Connected {comp1} to {comp2}")

    def disconnect(self, comp1, comp2):
        if comp1 in self.connections and comp2 in self.connections[comp1]:
            self.connections[comp1].remove(comp2)
            self.log_action(f"Disconnected {comp1} from {comp2}")

    # ... add other network functionalities as needed ...