import pytest
from network import Network

@pytest.fixture
def network():
    """Fixture to create a new Network instance for each test."""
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
    assert network.computers.has_edge("Computer1", "Computer2"), "Link should exist between Computer1 and Computer2."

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
    assert "Error removing link" in captured.out, "Should print an error message when removing a nonexistent link."

def test_detect_isolated_servers(network):
    """Test detection of isolated servers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    isolated_servers = network.detect_isolated_servers()
    assert "Computer1" in isolated_servers and "Computer2" in isolated_servers, "Both computers should be isolated."

def test_print_isolated_servers(network, capsys):
    """Test printing of isolated servers."""
    network.add_computer("Computer1")
    network.print_isolated_servers()
    captured = capsys.readouterr()
    assert "Isolated servers detected:" in captured.out, "Should print isolated servers message."
    assert " - Computer1" in captured.out, "Should list Computer1 as isolated."

def test_no_isolated_servers(network, capsys):
    """Test scenario with no isolated servers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    network.print_isolated_servers()
    captured = capsys.readouterr()
    assert "No isolated servers detected." in captured.out, "Should print no isolated servers message."