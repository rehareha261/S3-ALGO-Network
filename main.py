from computer import Computer
from network import Network
from page import Page
from tool import valid_ip, import_servers_from_csv

def build_network_from_csv(csv_file_path):
    network = Network()
    
    # Import servers from CSV
    servers = import_servers_from_csv(csv_file_path)
    
    for server in servers:
        network.add_computer(server)
    
    return network

def build_network():
    network = Network()

    facebook = Page("facebook.com")
    youtube = Page("youtube.com")
    google = Page("google.com")

    c1 = Computer('10.168.292.133', 'South Africa', 'server')
    c1.page.extend([facebook, Page("google.co.za"), youtube])
    network.add_computer(c1)

    c2 = Computer('10.18.222.322', 'Reunion', 'server')
    c2.page.extend([Page("teletoo"), facebook, google])
    network.add_computer(c2)

    return network