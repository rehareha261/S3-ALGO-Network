from network import Network
from computer import Computer

def main():
    network = Network()
    
    # Créer quelques ordinateurs/serveurs
    computer_a = Computer(ip="192.168.1.1", name="Computer A", computer_type="server")
    computer_b = Computer(ip="192.168.1.2", name="Computer B", computer_type="server")
    computer_c = Computer(ip="192.168.1.3", name="Computer C", computer_type="server")

    # Ajouter les ordinateurs au réseau
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    network.add_computer(computer_c)

    # Ajouter des liens entre les ordinateurs
    network.add_link(computer_a, computer_b, time=10)
    network.add_link(computer_b, computer_c, time=15)

    # Calculer le nombre de sauts entre A et C
    hops = network.calculate_hops(computer_a, computer_c)
    if hops is not None:
        print(f"Nombre de sauts entre {computer_a.name} et {computer_c.name}: {hops}")

if __name__ == "__main__":
    main()