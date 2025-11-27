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
    assert "Computer1" in network.computers, "Computer1 should be added to the network."

def test_add_link(network):
    """Test adding a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    assert network.computers.has_edge("Computer1", "Computer2"), "Link should be added between Computer1 and Computer2."

def test_remove_link(network):
    """Test removing a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    network.remove_link("Computer1", "Computer2")
    assert not network.computers.has_edge("Computer1", "Computer2"), "Link should be removed between Computer1 and Computer2."

def test_remove_nonexistent_link(network, capsys):
    """Test removing a link that does not exist."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.remove_link("Computer1", "Computer2")
    captured = capsys.readouterr()
    assert "Cannot remove link" in captured.out, "Should print an error message when trying to remove a nonexistent link."

def test_calculate_hops(network):
    """Test calculating the number of hops between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_computer("Computer3")
    network.add_link("Computer1", "Computer2", time=10)
    network.add_link("Computer2", "Computer3", time=10)
    hops = network.calculate_hops("Computer1", "Computer3")
    assert hops == 2, "There should be 2 hops between Computer1 and Computer3."

def test_calculate_hops_no_path(network, capsys):
    """Test calculating hops when no path exists between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    hops = network.calculate_hops("Computer1", "Computer2")
    captured = capsys.readouterr()
    assert hops is None, "Hops should be None when no path exists."
    assert "No path exists between the two computers." in captured.out, "Should print a message when no path exists."

def test_add_link_with_existing_link(network):
    """Test adding a link where a link already exists."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    network.add_link("Computer1", "Computer2", time=5)  # Attempt to add another link
    assert network.computers["Computer1"]["Computer2"]["time"] == 5, "Link time should be updated to the new value."

def test_calculate_hops_with_cycle(network):
    """Test calculating hops in a network with a cycle."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_computer("Computer3")
    network.add_computer("Computer4")
    network.add_link("Computer1", "Computer2", time=10)
    network.add_link("Computer2", "Computer3", time=10)
    network.add_link("Computer3", "Computer4", time=10)
    network.add_link("Computer4", "Computer1", time=10)  # Creates a cycle
    hops = network.calculate_hops("Computer1", "Computer3")
    assert hops == 2, "There should be 2 hops between Computer1 and Computer3 in a cycle."