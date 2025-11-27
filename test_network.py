import pytest
import networkx as nx
from network import Network

@pytest.fixture
def network():
    """Fixture to create a Network instance for testing."""
    return Network()

def test_add_computer(network):
    """Test adding a computer to the network."""
    network.add_computer("Computer1")
    assert "Computer1" in network.computers.nodes, "Computer1 should be added to the network."

def test_add_link(network):
    """Test adding a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    assert network.computers.has_edge("Computer1", "Computer2"), "Link between Computer1 and Computer2 should exist."

def test_remove_link(network):
    """Test removing a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    network.remove_link("Computer1", "Computer2")
    assert not network.computers.has_edge("Computer1", "Computer2"), "Link between Computer1 and Computer2 should be removed."

def test_remove_link_nonexistent(network):
    """Test removing a non-existent link raises an error."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    with pytest.raises(nx.NetworkXError):
        network.remove_link("Computer1", "Computer2")

def test_remove_computer(network):
    """Test removing a computer and its connections from the network."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    network.remove_computer("Computer1")
    assert "Computer1" not in network.computers.nodes, "Computer1 should be removed from the network."
    assert not network.computers.has_edge("Computer1", "Computer2"), "All links of Computer1 should be removed."

def test_remove_computer_nonexistent(network):
    """Test removing a non-existent computer raises an error."""
    with pytest.raises(nx.NetworkXError):
        network.remove_computer("Computer1")