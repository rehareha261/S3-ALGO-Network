import pytest
import os
import networkx as nx
from unittest.mock import patch, MagicMock
from network import Network

# Mock class to simulate a Computer object
class MockComputer:
    def __init__(self, ip, name):
        self.ip = ip
        self.name = name

@pytest.fixture
def network():
    """Fixture to provide a fresh Network instance for each test."""
    return Network()

def test_add_computer(network):
    """Test adding a computer to the network."""
    computer = MockComputer(ip="192.168.1.1", name="Computer1")
    network.add_computer(computer)
    assert "192.168.1.1" in network.graph.nodes, "Computer should be added to the network graph"
    assert network.graph.nodes["192.168.1.1"]["name"] == "Computer1", "Computer name should be correctly set"

def test_add_connection(network):
    """Test adding a connection between two computers."""
    computer1 = MockComputer(ip="192.168.1.1", name="Computer1")
    computer2 = MockComputer(ip="192.168.1.2", name="Computer2")
    network.add_computer(computer1)
    network.add_computer(computer2)
    network.add_connection("192.168.1.1", "192.168.1.2")
    assert network.graph.has_edge("192.168.1.1", "192.168.1.2"), "Connection should be added between the two computers"

def test_export_graph_image(network, tmpdir):
    """Test exporting the network graph to an image file."""
    filename = tmpdir.join("network_graph")
    with patch("matplotlib.pyplot.savefig") as mock_savefig:
        network.export_graph_image(str(filename), format='png')
        mock_savefig.assert_called_once_with(f"{filename}.png", format='png')

def test_export_graph_image_invalid_format(network, tmpdir):
    """Test exporting the network graph with an invalid format."""
    filename = tmpdir.join("network_graph")
    with pytest.raises(ValueError):
        network.export_graph_image(str(filename), format='bmp')

def test_add_computer_duplicate_ip(network):
    """Test adding a computer with a duplicate IP address."""
    computer1 = MockComputer(ip="192.168.1.1", name="Computer1")
    computer2 = MockComputer(ip="192.168.1.1", name="Computer2")
    network.add_computer(computer1)
    network.add_computer(computer2)
    assert len(network.graph.nodes) == 1, "Duplicate IP should not increase the number of nodes"
    assert network.graph.nodes["192.168.1.1"]["name"] == "Computer2", "The name should be updated to the latest added"

def test_add_connection_nonexistent_node(network):
    """Test adding a connection with a non-existent node."""
    with pytest.raises(nx.NetworkXError):
        network.add_connection("192.168.1.1", "192.168.1.2")