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
    c2.page.extend([Page("teletoon.fr"), Page("lemonde.fr")])
    network.add_computer(c2)

    c3 = Computer('10.25.678.55', 'Japan', 'server')
    c3.page.extend([youtube, google])
    network.add_computer(c3)

    network.add_link(c1, c2, time=10)
    network.add_link(c1, c3, time=20)
    network.add_link(c2, c3, time=30)

    # Get and print network statistics
    stats = network.get_network_statistics()
    for key, value in stats.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    build_network()