import pytest
from network import Network
from main import import_servers_from_csv

def test_import_servers_from_csv(tmpdir):
    # Crée un fichier temporaire CSV à utiliser pour les tests
    csv_file = tmpdir.join("servers.csv")
    csv_file.write("192.168.1.1,USA,server\ninvalid_ip,USA,server\n192.168.1.2,Canada,server\n")

    network = Network()
    import_servers_from_csv(str(csv_file), network)

    # Valider qu'on a bien importé deux serveurs valides
    assert len(network.computers.nodes) == 2