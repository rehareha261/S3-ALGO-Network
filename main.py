from computer import Computer
from network import Network
from page import Page
from tool import valid_ip

def build_network():
    network = Network()

    facebook = Page("facebook.com")
    youtube = Page("youtube.com")
    google = Page("google.com")

    c1 = Computer('10.168.2.133', 'Server A', 'server')
    c1.page.extend([facebook, Page("google.co.za"), youtube])
    network.add_computer(c1)

    c2 = Computer('10.18.2.322', 'Server B', 'server')
    c2.page.extend([Page("telecomservice.com")])
    network.add_computer(c2)

    # Add a few more connections
    network.add_connection(c1, c2)

    # Display network statistics
    network.display_network_statistics()

if __name__ == "__main__":
    build_network()