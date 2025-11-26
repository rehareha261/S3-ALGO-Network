import csv
from computer import Computer
from network import Network
from page import Page
from tool import valid_ip

def build_network():
    network = Network()

    # Ajout d'une fonctionnalité d'import de serveurs depuis un fichier CSV
    file_path = "servers.csv"  # Chemin du fichier CSV
    import_servers_from_csv(file_path, network)

    # Code existant pour la création du réseau ...

    return network

def import_servers_from_csv(file_path, network):
    """Importe des serveurs depuis un fichier CSV et les ajoute au réseau."""
    try:
        with open(file_path, newline='') as csvfile:
            csvreader = csv.reader(csvfile)
            for row in csvreader:
                try:
                    ip, location, typ = row
                    if valid_ip(ip):  # On utilise la fonction valid_ip pour vérifier les adresses IP valides
                        computer = Computer(ip, location, typ)
                        network.add_computer(computer)
                except ValueError:
                    print(f"Erreur de format dans la ligne CSV : {row}")
    except FileNotFoundError:
        print(f"Le fichier {file_path} n'a pas été trouvé.")