import pytest
import networkx as nx
from network import Network

class Computer:
    """Mock class for a computer node."""
    def __init__(self, ip):
        self.ip = ip

@pytest.fixture
def network():
    """Fixture to create a new Network instance for each test."""
    return Network()

def test_add_computer(network):
    """Test adding a computer to the network."""
    computer = Computer(ip="192.168.0.1")
    network.add_computer(computer)
    assert computer in network.computers.nodes, "Computer should be added to the network."

def test_add_link(network):
    """Test adding a link between two computers."""
    computer1 = Computer(ip="192.168.0.1")
    computer2 = Computer(ip="192.168.0.2")
    network.add_computer(computer1)
    network.add_computer(computer2)
    network.add_link(computer1, computer2, time=10)
    assert network.computers.has_edge(computer1, computer2), "Link should be added between the two computers."

def test_remove_link(network):
    """Test removing a link between two computers."""
    computer1 = Computer(ip="192.168.0.1")
    computer2 = Computer(ip="192.168.0.2")
    network.add_computer(computer1)
    network.add_computer(computer2)
    network.add_link(computer1, computer2, time=10)
    network.remove_link(computer1, computer2)
    assert not network.computers.has_edge(computer1, computer2), "Link should be removed between the two computers."

def test_remove_link_nonexistent(network, capsys):
    """Test removing a link that does not exist."""
    computer1 = Computer(ip="192.168.0.1")
    computer2 = Computer(ip="192.168.0.2")
    network.add_computer(computer1)
    network.add_computer(computer2)
    network.remove_link(computer1, computer2)
    captured = capsys.readouterr()
    assert "Link between 192.168.0.1 and 192.168.0.2 does not exist." in captured.out, "Should print a message about non-existent link."

def test_remove_server(network, capsys):
    """Test removing a server and its connections."""
    server = Computer(ip="192.168.0.1")
    client = Computer(ip="192.168.0.2")
    network.add_computer(server)
    network.add_computer(client)
    network.add_link(server, client, time=10)
    network.remove_server("192.168.0.1")
    assert server not in network.computers.nodes, "Server should be removed from the network."
    assert not network.computers.has_edge(server, client), "All connections of the server should be removed."
    captured = capsys.readouterr()
    assert "Server 192.168.0.1 and its connections have been removed." in captured.out, "Should print a message about server removal."

def test_remove_server_nonexistent(network, capsys):
    """Test removing a server that does not exist."""
    network.remove_server("192.168.0.1")
    captured = capsys.readouterr()
    assert "Server with IP 192.168.0.1 does not exist in the network." in captured.out, "Should print a message about non-existent server."