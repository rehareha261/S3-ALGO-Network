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
    c2.page.extend([Page("teletoo"), youtube])
    network.add_computer(c2)

    # Simulating connections with varying latencies
    network.connect(c1.ip, c2.ip, 50)  # Normal latency
    network.connect(c2.ip, c1.ip, 120)  # Slow connection

if __name__ == "__main__":
    build_network()