from computer import Computer
from network import Network
from page import Page
from tool import valid_ip

def build_network():
    network = Network()

    # Example pages
    facebook = Page("facebook.com")
    youtube = Page("youtube.com")
    google = Page("google.com")

    # Example computers with basic setup
    c1 = Computer('10.168.292.133', 'South Africa', 'server')
    c1.page.extend([facebook, Page("google.co.za"), youtube])
    network.add_computer(c1)

    c2 = Computer('10.18.222.322', 'Reunion', 'server')
    c2.page.extend([Page("telecom.re"), Page("run.re"), youtube])
    network.add_computer(c2)

    # Adding a link with simulated latency
    load_c1 = 0.5  # 50% load
    distance_c1_c2 = 3400  # in km
    latency = network.simulate_latency(load_c1, distance_c1_c2)
    network.add_link(c1, c2, latency)

    # Measure the real-time latency
    current_latency = network.measure_latency(c1, c2)
    print(f"Current latency between {c1} and {c2}: {current_latency} ms")

    return network

network = build_network()