from network import Network
from computer import Computer

def main():
    network = Network()

    # Ajout d'exemples de serveurs
    server1 = Computer(ip="192.168.1.1", name="Server1", computer_type="server")
    server2 = Computer(ip="192.168.1.2", name="Server2", computer_type="server")
    network.add_computer(server1)
    network.add_computer(server2)
    network.add_link(server1, server2, time=10)

    # Suppression d'un serveur
    network.remove_computer(server1)

if __name__ == "__main__":
    main()