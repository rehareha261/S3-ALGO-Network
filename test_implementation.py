import pytest
import os
import networkx as nx
from implementation import Network

@pytest.fixture
def network():
    """Fixture to create a Network instance for testing."""
    return Network()

def test_add_computer(network):
    """Test adding a computer to the network."""
    network.add_computer("Computer1")
    assert "Computer1" in network.computers.nodes, "Computer1 should be in the network nodes"

def test_add_link(network):
    """Test adding a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=5)
    assert network.computers.has_edge("Computer1", "Computer2"), "Link should exist between Computer1 and Computer2"
    assert network.computers["Computer1"]["Computer2"]["time"] == 5, "Link time should be 5"

def test_remove_link(network):
    """Test removing a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=5)
    network.remove_link("Computer1", "Computer2")
    assert not network.computers.has_edge("Computer1", "Computer2"), "Link should be removed between Computer1 and Computer2"

def test_remove_nonexistent_link(network):
    """Test removing a link that does not exist."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    with pytest.raises(nx.NetworkXError):
        network.remove_link("Computer1", "Computer2")

def test_logging(network):
    """Test the logging functionality."""
    log_file = 'network_changes.log'
    if os.path.exists(log_file):
        os.remove(log_file)
    
    network.test_logging()
    
    assert os.path.exists(log_file), "Log file should be created"
    with open(log_file, 'r') as f:
        logs = f.read()
    assert "Test logging message" in logs, "Log file should contain the test logging message"

def test_log_action(network):
    """Test the log action method."""
    log_file = 'network_changes.log'
    if os.path.exists(log_file):
        os.remove(log_file)
    
    network.log_action("Custom log action")
    
    assert os.path.exists(log_file), "Log file should be created"
    with open(log_file, 'r') as f:
        logs = f.read()
    assert "Custom log action" in logs, "Log file should contain the custom log action"