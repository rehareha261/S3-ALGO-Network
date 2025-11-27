from computer import Computer
from network import Network
from page import Page
from tool import valid_ip


def build_network():
    network = Network()

    facebook = Page("facebook.com")
    youtube = Page("youtube.com")
    google = Page("google.com")

    c1 = Computer('10.168.292.133', 'South Africa', 'server')
    c1.page.extend([facebook, Page("google.co.za"), youtube])
    network.add_computer(c1)

    c2 = Computer('10.18.222.322', 'Reunion', 'server')
    c2.page.extend([Page("teletoo")])
    network.add_computer(c2)

    network.add_connection('10.168.292.133', '10.18.222.322')

    # Export the network graph to an image
    network.export_graph_image("network_visualization", format='png')


if __name__ == "__main__":
    build_network()