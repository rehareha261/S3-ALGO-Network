from computer import Computer, filter_servers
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
    c2.page.extend([Page("teletoos.re"), youtube])
    network.add_computer(c2)

    return network

def main_menu():
    while True:
        print("\n--- Menu Principal ---")
        print("1. Afficher tous les serveurs")
        print("2. Filtrer les serveurs")
        print("3. Quitter")
        choice = input("Sélectionnez une option: ")

        if choice == '1':
            display_all_servers()
        elif choice == '2':
            filter_and_display_servers()
        elif choice == '3':
            break
        else:
            print("Option invalide. Veuillez réessayer.")

def display_all_servers():
    for computer in network.computers.nodes:
        print(computer)

def filter_and_display_servers():
    continent = input("Continent (ou laissez vide): ")
    min_load = input("Charge minimale (ou laissez vide): ")
    max_pages = input("Nombre maximal de pages (ou laissez vide): ")

    min_load = int(min_load) if min_load else None
    max_pages = int(max_pages) if max_pages else None

    filtered_servers = filter_servers(list(network.computers), continent, min_load, max_pages)
    for server in filtered_servers:
        print(server)

if __name__ == "__main__":
    network = build_network()
    main_menu()