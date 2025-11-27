import pytest
import networkx as nx
from network import Network

class MockComputer:
    def __init__(self, name, ip):
        self.name = name
        self.ip = ip

@pytest.fixture
def network():
    return Network()

@pytest.fixture
def computer_a():
    return MockComputer("ComputerA", "192.168.1.1")

@pytest.fixture
def computer_b():
    return MockComputer("ComputerB", "192.168.1.2")

def test_add_computer(network, computer_a):
    """Test adding a computer to the network."""
    network.add_computer(computer_a)
    assert computer_a in network.computers, "ComputerA should be in the network"

def test_add_link(network, computer_a, computer_b):
    """Test adding a link between two computers."""
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    network.add_link(computer_a, computer_b, time=10)
    assert network.computers.has_edge(computer_a, computer_b), "Link should exist between ComputerA and ComputerB"

def test_remove_link(network, computer_a, computer_b):
    """Test removing a link between two computers."""
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    network.add_link(computer_a, computer_b, time=10)
    network.remove_link(computer_a, computer_b)
    assert not network.computers.has_edge(computer_a, computer_b), "Link should be removed between ComputerA and ComputerB"

def test_remove_link_nonexistent(network, computer_a, computer_b):
    """Test removing a nonexistent link."""
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    with pytest.raises(nx.NetworkXError):
        network.remove_link(computer_a, computer_b)

def test_remove_computer(network, computer_a):
    """Test removing a computer from the network."""
    network.add_computer(computer_a)
    network.remove_computer(computer_a)
    assert computer_a not in network.computers, "ComputerA should be removed from the network"

def test_remove_nonexistent_computer(network, computer_a):
    """Test removing a nonexistent computer."""
    with pytest.raises(KeyError):
        network.remove_computer(computer_a)