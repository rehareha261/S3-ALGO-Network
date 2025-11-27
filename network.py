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
        self.check_latency(computer1, computer2, time)

    def remove_link(self, computer1, computer2):
        try:
            self.computers.remove_edge(computer1, computer2)
        except nx.NetworkXError:
            print(f"No link exists between {computer1} and {computer2}")

    def check_latency(self, computer1, computer2, time):
        """Check the latency and notify if it's above the thresholds."""
        if time > 200:
            color = "red"
        elif time > 100:
            color = "orange"
        else:
            color = "green"
        
        self.notify_latency(computer1, computer2, time, color)

    def notify_latency(self, computer1, computer2, time, color):
        """Notify about the latency with the appropriate color."""
        print(f"Latency between {computer1} and {computer2}: {time}ms - {color.upper()} level")

# Example usage
if __name__ == "__main__":
    c1 = "Computer1"
    c2 = "Computer2"
    network = Network()
    network.add_computer(c1)
    network.add_computer(c2)
    network.add_link(c1, c2, time=150)