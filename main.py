from computer import Computer
from network import Network
from page import Page


def build_network():
    network = Network()

    facebook = Page("facebook.com")
    youtube = Page("youtube.com")

    c1 = Computer('10.168.292.133', 'South Africa', 'server')
    network.add_computer(c1)

    c2 = Computer('10.18.222.322', 'Reunion', 'server')
    network.add_computer(c2)

    network.connect(c1, c2)
    network.disconnect(c1, c2)
    network.remove_computer(c1)


if __name__ == "__main__":
    build_network()