import networkx as nx
import matplotlib.pyplot as plt


class Network:
    def __init__(self):
        self.graph = nx.Graph()

    def add_computer(self, computer):
        self.graph.add_node(computer.ip, name=computer.name)

    def add_connection(self, ip1, ip2):
        self.graph.add_edge(ip1, ip2)

    def export_graph_image(self, filename, format='png'):
        """
        Export the network graph to an image file.
        
        :param filename: The name of the file to save the image as.
        :param format: The format of the image file ('png' or 'jpg').
        """
        plt.figure(figsize=(10, 8))
        pos = nx.spring_layout(self.graph)
        nx.draw(self.graph, pos, with_labels=True, node_size=700, node_color="skyblue", font_size=10, font_weight="bold")
        plt.title("Network Graph")
        plt.savefig(f"{filename}.{format}", format=format)
        plt.close()